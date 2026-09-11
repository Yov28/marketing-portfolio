"""Recompress oversized images inside a PDF.

Canva-style collage exports store every cutout as a full-resolution lossless
image plus a matching 8-bit alpha mask, which is why a 14-page deck can weigh
94 MB. This rewrites those streams as JPEG at screen resolution.

Usage:  python compress_pdf.py IN.pdf OUT.pdf [--max-dim 1800] [--quality 82]
"""
import argparse
import io
import sys

import pikepdf
from PIL import Image


def collect_smask_ids(pdf):
    """objgen of every stream used as a soft mask — these carry alpha, not colour."""
    ids = set()
    for obj in pdf.objects:
        if not isinstance(obj, pikepdf.Stream):
            continue
        for key in ("/SMask", "/Mask"):
            try:
                ref = obj.get(key)
            except Exception:
                continue
            if isinstance(ref, pikepdf.Stream):
                ids.add(ref.objgen)
    return ids


def recompress(obj, is_mask, max_dim, quality):
    """Return (saved_bytes, note) after rewriting obj in place, or (0, reason)."""
    raw_before = len(obj.read_raw_bytes())
    if raw_before < 24_000:
        return 0, "small"

    try:
        pil = pikepdf.PdfImage(obj).as_pil_image()
    except Exception as exc:
        return 0, f"decode failed: {type(exc).__name__}"

    w, h = pil.size
    scale = min(1.0, max_dim / max(w, h))
    if scale < 1.0:
        pil = pil.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)

    buf = io.BytesIO()
    if is_mask:
        # Alpha masks have hard cutout edges; JPEG artefacts there show as
        # fringing, so keep a higher quality than the colour planes.
        pil = pil.convert("L")
        pil.save(buf, format="JPEG", quality=min(95, quality + 8), optimize=True)
        colorspace = pikepdf.Name("/DeviceGray")
    else:
        if pil.mode not in ("RGB", "L"):
            pil = pil.convert("RGB")
        pil.save(buf, format="JPEG", quality=quality, optimize=True, progressive=False)
        colorspace = pikepdf.Name("/DeviceGray" if pil.mode == "L" else "/DeviceRGB")

    data = buf.getvalue()
    if len(data) >= raw_before:
        return 0, "no gain"

    obj.write(data, filter=pikepdf.Name("/DCTDecode"))
    obj["/Width"], obj["/Height"] = pil.size
    obj["/ColorSpace"] = colorspace
    obj["/BitsPerComponent"] = 8
    for stale in ("/DecodeParms", "/Decode"):
        if stale in obj:
            del obj[stale]
    return raw_before - len(data), "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--max-dim", type=int, default=1800)
    ap.add_argument("--quality", type=int, default=82)
    args = ap.parse_args()

    pdf = pikepdf.open(args.src)
    masks = collect_smask_ids(pdf)

    saved = touched = skipped = 0
    for obj in pdf.objects:
        if not isinstance(obj, pikepdf.Stream):
            continue
        if obj.get("/Subtype") != pikepdf.Name("/Image"):
            continue
        gained, note = recompress(obj, obj.objgen in masks, args.max_dim, args.quality)
        if note == "ok":
            touched += 1
            saved += gained
        else:
            skipped += 1
            if "failed" in note:
                print(f"  ! {note}", file=sys.stderr)

    pdf.save(args.dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
    print(f"recompressed {touched} images ({skipped} left alone), {saved/1e6:.1f} MB of stream data saved")


if __name__ == "__main__":
    main()
