# Campus Events Directory

## Project Overview
This project is a Django-based Campus Events Directory web application. It allows visitors to browse approved campus events, view event details, browse events by category, and submit new events through a public form. Submitted events are moderated by the admin before appearing publicly.

## Features
- View approved events
- View event details
- Browse event categories
- View events under a selected category
- Submit new events through a public form
- Admin approval workflow for submitted events
- Custom 404 and 500 error pages
- CSRF protection and safe object retrieval

## Technologies Used
- Python
- Django
- SQLite
- HTML
- Bootstrap

## Project Setup

### 1. Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate

### 2.  Install Django
pip install django

### 3. Run migrations
python manage.py makemigrations
python manage.pymigrate

### 4. Create superuser
python manage.py createsuperuser

### 5. Runt he server
pyhton manage.py runserver

URLs
* / - Event list
* /submit/ - Submit event
* /categories/ - Category list
* /events/<id>/ - Event detail
* /categories/<id>/ - Events by category
* /admin/ - Admin panel

Moderation Workflow
1. A user submits an event through the website.
2. The event is saved with is_approved=False.
3. The event does not appear on public pages.
4. The admin reviews the event in Django admin.
5. Once approved, the event becomes visible publicly.

Notes
* Categories are managed only through Django admin.
* Custom 404 and 500 pages are included.
* Form submissions use CSRF protection.
