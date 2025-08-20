
# Flask Portfolio

An attractive, mobile-friendly portfolio website built with Flask and Tailwind (via CDN).

## Quick Start

```bash
# 1) Create & activate a virtualenv (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Run
python app.py
```
Open http://localhost:5000

## Customize
- Edit `data/config.json` to update your name, bio, links, projects, certifications, and achievements.
- Put your **certificates** (PDF or image) inside `static/certificates/` and reference them in `config.json` (e.g. `"file": "certificates/my_cert.pdf"`).
- Put project images in `static/images/` and reference them in `config.json`.
- To serve your resume for download, place it anywhere in the project and set `"resume_file"` in `config.json` (e.g. `"resume_file": "static/Your_Resume.pdf"`).

## Contact Form
Submissions are saved to `data/messages.csv`. To receive emails, integrate a mail provider (Flask-Mail, SMTP, etc.).

## Deploy
- Render, Railway, or a simple VPS works great. Make sure to set `SECRET_KEY` env var in production.
