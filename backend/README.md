# Trekking Management Application — Backend

Flask REST API with JWT authentication, Celery background tasks, and Redis caching.

## Tech Stack
- Flask + Flask-JWT-Extended
- SQLAlchemy (SQLite)
- Celery + Redis (task queue and cache)
- Flask-Mail (email notifications)

## Project Structure
backend/
├── routes/         # Blueprints: admin, staff, trekker, auth
├── utils/          # Decorators (role-based access)
├── models.py       # SQLAlchemy models
├── tasks.py        # Celery background tasks
├── app.py          # App factory and config
└── seed.py         # Database seeding

## Setup
pip install -r requirements.txt
cp .env.example .env   # fill in your values
python seed.py
flask run