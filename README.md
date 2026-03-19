# Marketing Portfolio — Flask Website

## Project Structure

```
portfolio/
├── app.py                  # Flask app & routes
├── requirements.txt
└── templates/
    ├── base.html           # Shared nav, footer, styles
    ├── index.html          # Home page
    ├── about.html          # About page
    ├── work.html           # Portfolio / case studies
    ├── services.html       # Services & pricing
    └── contact.html        # Contact form
```

## Quick Start

```bash
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Customising

### Your Name / Branding
Search and replace `Your Name` in all templates.

### Colours
Edit CSS variables in `base.html`:
```css
:root {
  --ink:    #1a1410;   /* near-black for text */
  --cream:  #f5f0e8;   /* background */
  --warm:   #e8ddd0;   /* borders & subtle fills */
  --accent: #c8552a;   /* terracotta highlight — change this for a new palette */
  --muted:  #8a7d72;   /* secondary text */
}
```

### Photos
- Headshot: `templates/about.html` → replace the placeholder div with `<img src="/static/img/headshot.jpg">`
- Work images: `templates/work.html` → replace placeholder divs with `<img>` tags
- Put image files in `static/img/`

### Contact Form Email
In `app.py`, find `send_message()` and add email-sending logic, e.g. using `smtplib` or the SendGrid SDK.

### Navigation Logo
Edit `.nav-logo` text in `base.html`.

### Social Links
Edit footer links in `base.html` and left panel of `contact.html`.

## Deployment
For production, use Gunicorn:
```bash
pip install gunicorn
gunicorn app:app
```
Or deploy to Render, Railway, Fly.io, or a VPS.
