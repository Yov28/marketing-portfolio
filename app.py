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
        "slug": "llm-dissertation",
        "type": "Dissertation",
        "title": (
            "Towards Urban Resilience and Sustainability: Integrating Climate "
            "Adaptation and Disaster Risk Reduction in International Law"
        ),
        "subtitle": "LLM dissertation — Edinburgh Law School, University of Edinburgh",
        "description": (
            "My LLM dissertation in Global Environment and Climate Change Law, examining how "
            "international law could better integrate climate change adaptation and disaster risk "
            "reduction to strengthen urban resilience. It assesses the Paris Agreement, the Sendai "
            "Framework and the Sustainable Development Goals through case studies of the USA, "
            "Pakistan, Italy and Mozambique, arguing that legal gaps and weak obligations undermine "
            "national and municipal implementation, and that inclusive governance embedded in "
            "international law could make rapidly growing cities more resilient and sustainable."
        ),
        "pdf_filename": "LLM Dissertation.pdf",
        "tags": ["Climate Law", "Urban Resilience", "Disaster Risk Reduction"],
        "stats": [],
    },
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
    {
        "slug": "blue-hornets-sponsorship",
        "type": "Sponsorship Design",
        "title": "Braintree Blue Hornets Hockey Club — Sponsor Wanted",
        "subtitle": "A sponsorship recruitment poster for the club's Men's Team 2",
        "description": (
            "Designed a sponsorship recruitment poster for Braintree Blue Hornets Hockey Club, "
            "setting out the package on offer to prospective sponsors — logo placement on away "
            "shirts across the season and post-match team photography shared to the club's social "
            "channels. Built around the club's purple and yellow identity to keep the appeal "
            "instantly recognisable to the local community."
        ),
        "pdf_filename": "Blue Hornets Sponsorship Poster.pdf",
        "tags": ["Sponsorship", "Poster Design", "Hockey"],
        "stats": [],
    },
]

PERSONAL_STUDIES = [
    {
        "slug": "philippines-guide",
        "type": "Travel Guide",
        "title": "A Guide to the Philippines",
        "subtitle": "A personal travel guide to the islands",
        "description": (
            "A self-initiated travel guide to the Philippines, combining practical trip planning "
            "with collage-led design. The guide brings together destinations, culture and travel "
            "advice into a single illustrated publication."
        ),
        "pdf_filename": "Philippines guide 1.pdf",
        "tags": ["Travel", "Editorial Design", "Personal Project"],
        "stats": [],
    },
    {
        "slug": "uzumaki-campaign",
        "type": "Campaign Concept",
        "title": "Uzumaki Campaign Idea",
        "subtitle": "A speculative brand campaign for an anime-inspired food brand",
        "description": (
            "A self-directed campaign concept built around bringing anime food to life. The work "
            "identifies an opportunity for greater visual cohesion across Uzumaki's content and "
            "sets out a full creative direction — typography, a colour palette drawn from the "
            "narutomaki fish cake and Naruto's orange, a tone of voice aimed squarely at anime "
            "fans, plus Instagram, TikTok and email concepts."
        ),
        "pdf_filename": "Uzumaki Campaign- Georgia Thomas.pdf",
        "tags": ["Campaign Concept", "Brand Identity", "April 2026"],
        "stats": [],
    },
]

_CASE_STUDY_MAP = {cs["slug"]: cs for cs in CASE_STUDIES}
_ACADEMIC_STUDY_MAP = {cs["slug"]: cs for cs in ACADEMIC_STUDIES}
_SPORTS_MARKETING_MAP = {cs["slug"]: cs for cs in SPORTS_MARKETING_STUDIES}
_PERSONAL_MAP = {cs["slug"]: cs for cs in PERSONAL_STUDIES}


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

@app.route('/personal')
def personal():
    return render_template('personal.html', personal_studies=PERSONAL_STUDIES)

@app.route('/personal/<slug>')
def personal_study(slug):
    cs = _PERSONAL_MAP.get(slug)
    if not cs:
        abort(404)
    pdf_path = os.path.join(app.static_folder, 'pdfs', cs['pdf_filename'])
    pdf_exists = os.path.isfile(pdf_path)
    return render_template(
        'case_study.html', cs=cs, pdf_exists=pdf_exists,
        back_label='Personal', back_url='/personal'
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
