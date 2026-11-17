# Trekking Management Application — Backend

Flask REST API with JWT authentication, Celery background tasks, and Redis caching.

## Tech Stack
- Flask + Flask-JWT-Extended
- SQLAlchemy (SQLite)
- Celery + Redis (task queue and cache)
- Flask-Mail (email notifications)

## Project Structure

```
backend/
├── app.py                   # Flask app factory, Celery setup, blueprint registration
├── models.py                # SQLAlchemy models: User, Trekker, Staff, Trek, Booking
├── cache.py                 # Redis client (db=1)
├── tasks.py                 # Celery tasks: reminders, monthly report, CSV exports
├── celery_app.py            # Celery factory with Flask app context
├── celery_beat_schedule.py  # Beat schedule config
├── seed.py                  # Creates DB and seeds admin account — run once
├── seed_demo.py             # Seeds demo data: 8 staff, 20 trekkers, 15 treks
├── requirements.txt
├── .env.example
├── routes/
│   ├── auth.py              # /api/auth — register, login
│   ├── admin.py             # /api/admin — full management + reports
│   ├── staff.py             # /api/staff — assigned trek operations
│   └── trekker.py           # /api/trekker — booking, history, CSV export
└── utils/
    └── decorators.py        # admin_required, staff_required, trekker_required
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # set SECRET_KEY
python seed.py
python app.py
```

## Background Jobs

```bash
redis-server
celery -A app.celery worker --loglevel=info
celery -A app.celery beat   --loglevel=info
```