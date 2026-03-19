from flask import Flask, render_template, request, jsonify, abort
import os

app = Flask(__name__)

# ── CASE STUDY REGISTRY ──────────────────────────────────────────────────────
# Add one entry per PDF. The 'slug' becomes the URL: /work/<slug>
# Place PDFs in:  static/pdfs/<filename>

CASE_STUDIES = [
    {
        "slug": "DEES Newsletter Issue 14",
        "type": "Newsletter",
        "title": "DEES Newsletter Issue 14",
        "subtitle": "A departmental newsletter aimed at students and staff",
        "description": (
            "As part of my Marketing Officer role at the University of Exeter,"
            "I wrote and designed newsletters providing students and staff with regular"
            "updates on departmental news, events and career information."
        ),
        "pdf_filename": "newsletter.pdf",   # file inside static/pdfs/
        "tags": ["Newsletter", "Email Marketing", "17th November 2023"],
        "stats": [
            {"number": "12k+", "label": "Subscribers"},
            {"number": "38%",  "label": "Open Rate"},
            {"number": "9.2%", "label": "CTR"},
        ],
    },
    {
        "slug": "Welcome to the University of Exeter: A Guide to Studying in Cornwall",
        "type": "Guide",
        "title": "Welcome to the University of Exeter: A Guide to Studying in Cornwall",
        "subtitle": "A practical and personalised guide for new and returning students",
        "description": (
            "As part of my internship as an Onboarding Project Assistant, I created "
            "a detailed and engaging guide to help students settle into university life. "
            "The guide covers all aspects of student life including information on how to "
            "access important support services. The guide received positive feedback and led d"
            "irectly to a Marketing Officer role offer."
        ),
        "pdf_filename": "guide.pdf",
        "tags": ["Guide", "Content Marketing", "July 2023"],
        "stats": [
            {"number": "24",   "label": "Pages"},
            {"number": "850+", "label": "Downloads"},
            {"number": "4.8★", "label": "Reader Rating"},
        ],
    },
    # ── Add more entries here following the same pattern ──
]

# Build a lookup dict for fast access by slug
_CASE_STUDY_MAP = {cs["slug"]: cs for cs in CASE_STUDIES}


# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('work.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/work')
def work():
    return render_template('work.html', case_studies=CASE_STUDIES)

@app.route('/work/<slug>')
def case_study(slug):
    cs = _CASE_STUDY_MAP.get(slug)
    if not cs:
        abort(404)
    # Check whether the PDF file actually exists on disk
    pdf_path = os.path.join(app.static_folder, 'pdfs', cs['pdf_filename'])
    pdf_exists = os.path.isfile(pdf_path)
    return render_template('case_study.html', cs=cs, pdf_exists=pdf_exists)

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/send-message', methods=['POST'])
def send_message():
    data = request.get_json()
    name    = data.get('name', '')
    email   = data.get('email', '')
    message = data.get('message', '')
    # TODO: Add email sending logic here (e.g. smtplib or SendGrid)
    print(f"New message from {name} ({email}): {message}")
    return jsonify({'status': 'success', 'message': 'Message received!'})


if __name__ == '__main__':
    app.run(debug=True)
