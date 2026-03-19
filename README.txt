# static/pdfs/

Drop your PDF files here. The filenames must match what you set in the
CASE_STUDIES list in app.py.

Example:
  static/pdfs/winter-2024-newsletter.pdf
  static/pdfs/content-marketing-guide.pdf

Flask will serve them automatically at:
  /static/pdfs/<filename>

The PDF viewer and thumbnail on each case study page will load the file
via PDF.js directly from this URL — no extra configuration needed.
