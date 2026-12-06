# Ayushi Kasundra — Python & Django Developer Portfolio

A responsive, database-driven personal portfolio website built with **Python**, **Django**, **SQLite**, **HTML**, **CSS**, and **JavaScript**.

## Project Structure

```text
django_portfolio/
├── manage.py
├── requirements.txt
├── db.sqlite3
├── portfolio_site/              # Django project settings & root URLs
├── portfolio/                   # Portfolio application
│   ├── admin.py                 # Django Admin configuration
│   ├── models.py                # Skill, Experience, Education, Project, Certification
│   ├── urls.py                  # App URL routing
│   ├── views.py                 # Views for home, printable resume, and PDF download
│   ├── tests.py                 # Unit and view tests
│   ├── management/commands/
│   │   └── seed_portfolio.py    # Seeds resume & verified GitHub data into SQLite
│   └── templates/portfolio/
│       ├── base.html
│       ├── home.html
│       └── resume.html
└── static/portfolio/
    ├── css/styles.css
    ├── js/main.js
    ├── images/
    │   ├── favicon.svg
    │   └── abc.jpeg
    └── files/
        └── Ayushi_Kasundra_Resume.pdf
```

## Run Locally (Windows PowerShell)

```powershell
cd "F:\Ayushi Portfolio\django_portfolio"
.\venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py seed_portfolio
python manage.py runserver
```

Then open:
- Portfolio Website: `http://127.0.0.1:8000/`
- Printable Resume View: `http://127.0.0.1:8000/resume/`
- Django Admin Panel: `http://127.0.0.1:8000/admin/`

## Optional: Create Admin Superuser

```powershell
python manage.py createsuperuser
```

## Profile Photo

Your profile photo is located at `static/portfolio/images/abc.jpeg` and rendered in `portfolio/templates/portfolio/home.html` via `{% static 'portfolio/images/abc.jpeg' %}`.
