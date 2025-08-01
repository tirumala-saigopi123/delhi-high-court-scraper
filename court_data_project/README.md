# Delhi High Court Case Scraper 🏛

This Django web app allows you to scrape case details from the Delhi High Court website using case number, type, and year. It uses Selenium automation and stores results in a database.

## Features
- Simple Django form to enter case details
- CAPTCHA handled manually in browser
- Scrapes party name, filing date, next hearing, and PDF
- Saves all results to database
- Admin panel to view saved records
- Bootstrap UI for a clean frontend

## How to Run
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run server
python manage.py runserver