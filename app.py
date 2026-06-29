from flask import Flask, render_template, request, jsonify, abort
import os

app = Flask(__name__)

# ── CASE STUDY REGISTRY ───────────────────────────────────────────────────────
# Add one entry per PDF. The 'slug' becomes the URL path segment.
# Place PDFs in: static/pdfs/<filename>

CASE_STUDIES = [
    {
        "slug": "dees-newsletter-14",
        "type": "Newsletter",
        "title": "DEES Newsletter Issue 14",
        "subtitle": "A departmental newsletter aimed at students and staff",
        "description": (
            "As part of my Marketing Officer role at the University of Exeter, "
            "I wrote and designed newsletters providing students and staff with regular "
            "updates on departmental news, events and career information."
        ),
        "pdf_filename": "newsletter.pdf",
        "tags": ["Newsletter", "Email Marketing", "17th November 2023"],
        "stats": [],
    },
    {
        "slug": "cornwall-guide",
        "type": "Guide",
        "title": "Welcome to the University of Exeter: A Guide to Studying in Cornwall",
        "subtitle": "A practical and personalised guide for new and returning students",
        "description": (
            "As part of my internship as an Onboarding Project Assistant, I created "
            "a detailed and engaging guide to help students settle into university life. "
            "The guide covers all aspects of student life including information on how to "
            "access important support services. The guide received positive feedback and led "
            "directly to a Marketing Officer role offer."
        ),
        "pdf_filename": "guide.pdf",
        "tags": ["Guide", "Content Marketing", "July 2023"],
        "stats": [],
    },
]

ACADEMIC_STUDIES = [
    {
        "slug": "sdg-11-presentation",
        "type": "Presentation",
        "title": "SDG 11: Sustainable Cities and Communities",
        "subtitle": "An academic presentation on UN Sustainable Development Goal 11",
        "description": (
            "A detailed academic presentation examining SDG 11 — Sustainable Cities and "
            "Communities — exploring the challenges and strategies for making cities inclusive, "
            "safe, resilient, and sustainable."
        ),
        "pdf_filename": "SDG 11 Presentation.pdf",
        "tags": ["Sustainability", "SDG 11", "Urban Development"],
        "stats": [],
    },
    {
        "slug": "clientearth-v-shell",
        "type": "Presentation",
        "title": "ClientEarth v Shell",
        "subtitle": "An analysis of the landmark climate litigation case",
        "description": (
            "An academic presentation analysing the ClientEarth v Shell case, examining the "
            "legal arguments, implications for corporate climate accountability, and the broader "
            "significance for environmental litigation."
        ),
        "pdf_filename": "ClientEarth V Shell Presentation.pdf",
        "tags": ["Environmental Law", "Climate Litigation", "Corporate Accountability"],
        "stats": [],
    },
    {
        "slug": "naples-city-of-risk",
        "type": "Case Study",
        "title": "Naples: City of Risk",
        "subtitle": "Examining urban vulnerability and risk in Naples",
        "description": (
            "An academic case study exploring the multiple natural and man-made risks facing "
            "Naples, including volcanic activity, seismic hazards, and urban vulnerability, "
            "and the city's capacity to manage and mitigate these threats."
        ),
        "pdf_filename": "Naples - City of Risk.pdf",
        "tags": ["Urban Risk", "Disaster Management", "Geography"],
        "stats": [],
    },
]

SPORTS_MARKETING_STUDIES = [
    {
        "slug": "braintree-badminton-finals",
        "type": "Event Marketing",
        "title": "Braintree Badminton League Finals Night",
        "subtitle": "Programme design and event promotion for the league finals",
        "description": (
            "Designed and produced the official programme for the Braintree Badminton League "
            "Finals Night, combining event branding, player profiles, and match schedules into "
            "a polished printed publication."
        ),
        "pdf_filename": "Braintree Badminton League Finals Night Programme.pdf",
        "tags": ["Event Marketing", "Print Design", "Sports"],
        "stats": [],
    },
    {
        "slug": "semi-finals-poster",
        "type": "Promotional Design",
        "title": "Semi Finals & Restricted Finals Poster",
        "subtitle": "Promotional poster for the semi finals and restricted finals",
        "description": (
            "Created a promotional poster for the semi finals and restricted finals event, "
            "designed to drive attendance and build excitement around the competition."
        ),
        "pdf_filename": "Semi finals and restricted finals poster.pdf",
        "tags": ["Poster Design", "Event Promotion", "Sports"],
        "stats": [],
    },
]

_CASE_STUDY_MAP = {cs["slug"]: cs for cs in CASE_STUDIES}
_ACADEMIC_STUDY_MAP = {cs["slug"]: cs for cs in ACADEMIC_STUDIES}
_SPORTS_MARKETING_MAP = {cs["slug"]: cs for cs in SPORTS_MARKETING_STUDIES}


# ── ROUTES ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('work.html', case_studies=CASE_STUDIES)

@app.route('/academic')
def academic():
    return render_template('academic.html', academic_studies=ACADEMIC_STUDIES)

@app.route('/academic/<slug>')
def academic_study(slug):
    cs = _ACADEMIC_STUDY_MAP.get(slug)
    if not cs:
        abort(404)
    pdf_path = os.path.join(app.static_folder, 'pdfs', cs['pdf_filename'])
    pdf_exists = os.path.isfile(pdf_path)
    return render_template(
        'case_study.html', cs=cs, pdf_exists=pdf_exists,
        back_label='Academic', back_url='/academic'
    )

@app.route('/work')
def work():
    return render_template('work.html', case_studies=CASE_STUDIES)

@app.route('/work/<slug>')
def case_study(slug):
    cs = _CASE_STUDY_MAP.get(slug)
    if not cs:
        abort(404)
    pdf_path = os.path.join(app.static_folder, 'pdfs', cs['pdf_filename'])
    pdf_exists = os.path.isfile(pdf_path)
    return render_template(
        'case_study.html', cs=cs, pdf_exists=pdf_exists,
        back_label='Work', back_url='/work'
    )

@app.route('/sports_marketing')
def sports_marketing():
    return render_template('sports_marketing.html', sports_marketing_studies=SPORTS_MARKETING_STUDIES)

@app.route('/sports_marketing/<slug>')
def sports_marketing_study(slug):
    cs = _SPORTS_MARKETING_MAP.get(slug)
    if not cs:
        abort(404)
    pdf_path = os.path.join(app.static_folder, 'pdfs', cs['pdf_filename'])
    pdf_exists = os.path.isfile(pdf_path)
    return render_template(
        'case_study.html', cs=cs, pdf_exists=pdf_exists,
        back_label='Sports Marketing', back_url='/sports_marketing'
    )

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
    print(f"New message from {name} ({email}): {message}")
    return jsonify({'status': 'success', 'message': 'Message received!'})


if __name__ == '__main__':
    app.run(debug=True)
