# Trekking Management Application – V2

A full-stack web application for managing trekking activities — trek creation, staff assignment, slot management, bookings, and automated reporting — with role-based access for three user types.

**Stack:** Flask · Vue 3 · SQLite · Redis · Celery · Bootstrap 5

---

## Roles

| Role | Access |
|---|---|
| **Admin** | Pre-created; manages treks, staff, users, bookings, reports |
| **Trek Staff** | Created by Admin; manages only assigned treks |
| **Trekker** | Self-registers; searches, books, and tracks treks |

---

## Features

- JWT-based authentication with role-based route guards
- Admin dashboard with stats, trek/staff/user management, blacklisting
- Staff dashboard restricted to assigned treks; can update slots, status, mark complete
- Trekker dashboard with search/filter, booking, cancel, and history export
- Overbooking and duplicate booking prevention
- Redis caching for trek listings (5-min TTL, invalidated on booking/cancel)
- Celery async jobs: daily reminders, monthly admin report, CSV export via email

---

## Project Structure

```
├── backend/
│   ├── app.py                   # Flask app factory + Celery setup
│   ├── models.py                # SQLAlchemy models (User, Trek, Booking, Staff, Trekker)
│   ├── seed.py                  # Creates the Admin user
│   ├── tasks.py                 # Celery tasks (reminders, report, CSV export)
│   ├── cache.py                 # Redis cache client
│   ├── celery_app.py            # Celery factory with Flask app context
│   ├── celery_beat_schedule.py  # Scheduled job config
│   ├── requirements.txt
│   ├── .env.example
│   ├── routes/
│   │   ├── auth.py              # /api/auth — register, login
│   │   ├── admin.py             # /api/admin — full management
│   │   ├── staff.py             # /api/staff — assigned trek ops
│   │   └── trekker.py          # /api/trekker — booking, history, export
│   ├── services/
│   └── utils/
│       └── decorators.py        # Role-based access decorators
└── frontend/
    └── src/
        ├── views/               # Admin, Staff, Trekker views
        ├── components/          # Role-specific UI components
        ├── stores/              # Pinia auth store
        └── router/              # Vue Router with role guards
```

---

## Setup

### Prerequisites
- Python 3.12+
- Node.js 22+
- Redis

### Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env      # set SECRET_KEY to any random string
python seed.py            # creates admin user (run once)
python app.py             # starts Flask on http://localhost:5000
```

### Background Jobs (separate terminals)

```bash
redis-server                                        # start Redis first
celery -A app.celery worker --loglevel=info         # task worker
celery -A app.celery beat   --loglevel=info         # scheduled jobs
```

> Daily reminders run at 08:00 IST. Monthly report sends on the 1st of each month.  
> Email uses a local SMTP server on port 1025 (e.g. [MailHog](https://github.com/mailhog/MailHog)) by default.

### Frontend

```bash
cd frontend
npm install
npm run dev               # starts Vue on http://localhost:5173
```

---

## Admin Credentials

| Field | Value |
|---|---|
| Email | `admin@tma.com` |
| Password | `admin@123` |

---

## Environment Variables

See `backend/.env.example`:

```
SECRET_KEY=your-secret-key-here
FLASK_DEBUG=true
```