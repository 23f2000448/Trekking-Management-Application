# Trekking Management Application – V2

A full-stack web application for managing trekking activities — trek creation, staff assignment, slot management, bookings, and automated reporting with role-based access for three user types.

**Stack:** Flask · Vue 3 · SQLite · Redis · Celery · Bootstrap 5

---

## Entity Relationship Diagram

![ERD](docs/erd.svg)

---

## Roles

| Role | Access |
|---|---|
| **Admin** | Pre-created; manages treks, staff, users, bookings, reports |
| **Trek Staff** | Created by Admin; manages only assigned treks |
| **Trekker** | Self-registers; searches, books, and tracks treks |

---

## Features

- JWT-based authentication with role-based route guards (Vue Router + Flask decorators)
- Admin dashboard with stats, trek/staff/user management, and blacklisting
- Staff dashboard restricted to assigned treks; can update slots, status, and mark complete
- Trekker dashboard with search/filter, booking, cancellation, history, and CSV export
- Overbooking and duplicate booking prevention enforced on the backend
- Redis caching for trek listings with 5-minute TTL; cache invalidated on booking or cancellation
- Celery async jobs: daily trek reminders, monthly admin report, and user-triggered CSV export via email

---

## Trek Status Flow

```
PENDING → APPROVED → OPEN → CLOSED → COMPLETED
```

| Status | Who sets it | Trekkers can book |
|---|---|---|
| PENDING | Admin (on creation) | No |
| APPROVED | Admin | No |
| OPEN | Staff | Yes |
| CLOSED | Staff | No |
| COMPLETED | Staff | No |

---

## Project Structure

```
├── backend/
│   ├── app.py                   # Flask app factory and Celery setup
│   ├── models.py                # SQLAlchemy models: User, Trekker, Staff, Trek, Booking
│   ├── seed.py                  # Creates db and seeds admin account
│   ├── seed_demo.py             # Seeds 8 staff, 20 trekkers, 15 treks, ~60 bookings into existing db
│   ├── tasks.py                 # Celery tasks: daily reminders, monthly report, CSV export
│   ├── cache.py                 # Redis cache client (db=1)
│   ├── celery_app.py            # Celery factory with Flask app context
│   ├── celery_beat_schedule.py  # Beat schedule: reminders at 08:00 IST, report on 1st of month
│   ├── requirements.txt
│   ├── .env.example
│   ├── routes/
│   │   ├── auth.py              # /api/auth — register (trekker only), login
│   │   ├── admin.py             # /api/admin — full management endpoints
│   │   ├── staff.py             # /api/staff — assigned trek operations
│   │   └── trekker.py           # /api/trekker — booking, history, CSV export trigger
│   └── utils/
│       └── decorators.py        # Role-based access decorators (admin_required, staff_required, trekker_required)
├── frontend/
│   └── src/
│       ├── views/
│       │   ├── auth/            # LoginView, RegisterView
│       │   ├── admin/           # Dashboard, ManageTreks, ManageStaff, ManageTrekkers, ManageBookings, Reports, TrekkingHistory
│       │   ├── staff/           # DashboardView, TrekDetailView, ProfileView
│       │   └── trekker/         # DashboardView, ProfileView
│       ├── components/
│       │   ├── AppLayout.vue    # Shared layout wrapper
│       │   ├── admin/           # Trek, Staff, Trekker, Booking table components
│       │   ├── staff/           # Assigned treks table, participant list components
│       │   └── trekker/         # Available treks, bookings, history components
│       ├── stores/
│       │   └── auth.js          # Pinia store: token, role, user identity
│       └── router/
│           └── index.js         # Vue Router with per-role navigation guards
└── docs/
    ├── erd.svg
    └── erd.png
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
cp .env.example .env          # set SECRET_KEY to any random string
python seed.py                # creates db and admin account — run once on a fresh db
python seed_demo.py           # seeds demo staff, trekkers, treks, bookings — run after seed.py
python app.py                 # starts Flask on http://localhost:5000
```

### Background Jobs (in separate terminals)

```bash
redis-server                                         # start Redis first
celery -A app.celery worker --loglevel=info          # task worker
celery -A app.celery beat   --loglevel=info          # scheduled jobs
```

> Daily reminders run at **08:00 IST** and are sent to trekkers whose trek starts within 3 days.  
> Monthly activity report is sent to the admin on the **1st of every month at 09:00 IST**.  
> Email uses a local SMTP server on port 1025 — [MailHog](https://github.com/mailhog/MailHog) works well for local testing.

### Frontend

```bash
cd frontend
npm install
npm run dev                   # starts Vue on http://localhost:5173
```

---

## Default Credentials

Admin is created by `seed.py`. Staff and trekkers are created by `seed_demo.py`.

| Role    | Email                       | Password      |
|---------|-----------------------------|---------------|
| Admin   | `admin@tma.com`             | `admin@123`   |
| Staff   | `arjun.mehta@tma.com`       | `staff@123`   |
| Trekker | `aarav.gupta@gmail.com`     | `trekker@123` |

All 8 staff accounts use `staff@123`. All 20 trekker accounts use `trekker@123`.  
Full list of seeded emails is in `seed_demo.py`.

---

## Environment Variables

See `backend/.env.example`:

```
SECRET_KEY=your-secret-key-here
FLASK_DEBUG=true
```

---

## API Overview

| Prefix | Description |
|---|---|
| `POST /api/auth/register` | Register a new trekker account |
| `POST /api/auth/login` | Login for any role; returns JWT |
| `GET/POST/PUT/DELETE /api/admin/...` | Admin-only: treks, staff, trekkers, bookings |
| `GET/PUT /api/staff/...` | Staff-only: assigned treks, participants, status updates |
| `GET/POST/DELETE /api/trekker/...` | Trekker-only: browse treks, book, cancel, history, export |

All protected routes require `Authorization: Bearer <token>` in the request header.

---

## Background Jobs

| Job | Trigger | What it does |
|---|---|---|
| Daily Reminders | Celery Beat — 08:00 IST every day | Emails trekkers whose trek starts within 3 days |
| Monthly Report | Celery Beat — 09:00 IST on the 1st | Emails admin an HTML report with trek and booking stats |
| CSV Export | User-triggered from dashboard | Emails the trekker their full booking history as a CSV attachment |