# Krystian Puch — Portfolio & Resume Web Application

[![Flask CI](https://github.com/Krystian137/Resume/actions/workflows/ci.yml/badge.svg)](https://github.com/Krystian137/Resume/actions/workflows/ci.yml)

Bilingual (**English / Polish**) personal portfolio & interactive resume built with **Python, Flask, Flask-Babel, and Bootstrap 5**. Showcases work experience, education (Computer Science Engineer + Data Analytics / Business Intelligence), certifications (**Google Data Analytics Professional Certificate**), technical skills, and flagship Data & Web Engineering projects.

## Highlights

- **Bilingual i18n (`Flask-Babel`)** — seamless English / Polish language switcher persisted in session.
- **Featured Projects Showcase** — dedicated walkthrough pages for **SteamChestPrices**, **MyFilmSay**, **Trener CKZ**, and technical practice projects.
- **Responsive Design** — Bootstrap 5 layout with AOS scroll animations and Devicon / FontAwesome icons.
- **Automated CI (`pytest`)** — verifies all routes and language switching on every push.

## Local Setup

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1   # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

## Running Tests

```bash
pytest -v
```
