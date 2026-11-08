# Trekking Management Application

A full-stack web application for managing trekking activities — trek creation, staff assignment, slot management, bookings, and automated reporting with role-based access for three user types.

**Stack:** Flask · Vue 3 · SQLite · Redis · Celery · Bootstrap 5

---

## Entity Relationship Diagram

![ERD](docs/erd.svg)

---

## Roles

| Role | Access |
|---|---|
| **Admin** | Pre-created; manages treks, staff, users, bookings, and reports |
| **Trek Staff** | Created by Admin; manages only assigned treks |
| **Trekker** | Self-registers; searches, books, and tracks treks |

---

## Features

### Admin
- Dashboard with live stats (treks, bookings, staff, trekkers)
- Create, edit, and delete treks; assign staff; control trek status
- Create and manage staff accounts; blacklist or reactivate users
- View and manage all bookings; export full booking list as CSV via email
- Reports page with booking stats and most popular treks
- Full trekking history with filtering; export as CSV via email

### Staff
- Dashboard showing only assigned treks
- View trek details and participant list
- Update available slots, trek status (Open → Closed → Completed)
- Edit own profile

### Trekker
- Browse and search/filter available treks by name, location, difficulty, date
- Book and cancel treks; view booking history
- Export full trekking history as CSV via email
- Edit own profile

### System
- JWT-based authentication with per-role route guards (Flask decorators + Vue Router)
- Overbooking and duplicate booking prevention enforced at the backend
- Redis caching for trek listings (5-minute TTL); cache invalidated on booking or cancellation
- Celery async jobs: daily trek reminders, monthly admin report, and user-triggered CSV exports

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

## Data Models

| Model | Key Fields |
|---|---|
| `User` | `name`, `email`, `password_hash`, `role` (admin/staff/trekker), `status` (active/blacklisted) |
| `Trekker` | Extends `User`; stores `contact` |
| `Staff` | Extends `User`; stores `contact`, `experience`, `specialization` |
| `Trek` | `name`, `location`, `difficulty` (easy/moderate/hard), `duration`, `slots`, `start_date`, `end_date`, `status`, `staff_id` |
| `Booking` | `user_id`, `trek_id`, `booking_date`, `status` (booked/cancelled/completed), `payment_status` (pending/paid/refunded) |

---

## Project Structure

```
├── backend/
│   ├── app.py                   # Flask app factory, config, blueprint registration
│   ├── models.py                # SQLAlchemy models: User, Trekker, Staff, Trek, Booking
│   ├── seed.py                  # Creates DB and seeds the admin account — run once
│   ├── seed_demo.py             # Seeds 8 staff, 20 trekkers, 15 treks, ~60 bookings
│   ├── tasks.py                 # Celery tasks: daily reminders, monthly report, CSV exports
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
│       └── decorators.py        # Role-based access decorators: admin_required, staff_required, trekker_required
├── frontend/
│   └── src/
│       ├── views/
│       │   ├── auth/            # LoginView, RegisterView
│       │   ├── admin/           # Dashboard, ManageTreks, TrekForm, ManageStaff, StaffForm,
│       │   │                    # ManageTrekkers, ManageBookings, Reports, TrekkingHistory
│       │   ├── staff/           # DashboardView, TrekDetailView, ParticipantsView, ProfileView
│       │   └── trekker/         # DashboardView, ProfileView
│       ├── components/
│       │   ├── AppLayout.vue    # Shared layout wrapper
│       │   ├── admin/           # Trek, Staff, Trekker, Booking, TrekkingHistory table components
│       │   │   └── reports/     # BookingStats, TrekStats, PopularTreks chart components
│       │   ├── staff/           # AssignedTreksTable, ParticipantsTable, TrekInfoCard, TrekUpdateForm
│       │   └── trekker/         # AvailableTreksTable, BookingsTable
│       ├── stores/
│       │   └── auth.js          # Pinia store: token, role, user identity
│       ├── services/
│       │   └── api.js           # Axios instance with base URL and auth header injection
│       ├── router/
│       │   └── index.js         # Vue Router with per-role navigation guards
│       └── utils/
│           └── debounce.js      # Debounce helper for search inputs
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
python seed.py                # creates DB and admin account — run once on a fresh DB
python seed_demo.py           # seeds demo staff, trekkers, treks, bookings — run after seed.py
python app.py                 # starts Flask on http://localhost:5000
```

### Background Jobs (each in a separate terminal)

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

| Role | Email | Password |
|---|---|---|
| Admin | `admin@tma.com` | `admin@123` |
| Staff | `arjun.mehta@tma.com` | `staff@123` |
| Trekker | `aarav.gupta@gmail.com` | `trekker@123` |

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

All protected routes require `Authorization: Bearer <token>` in the request header.

| Prefix | Description |
|---|---|
| `POST /api/auth/register` | Register a new trekker account |
| `POST /api/auth/login` | Login for any role; returns JWT |
| `GET/POST/PUT/DELETE /api/admin/...` | Admin-only: treks, staff, trekkers, bookings |
| `GET/PUT /api/staff/...` | Staff-only: assigned treks, participants, status updates |
| `GET/POST/DELETE /api/trekker/...` | Trekker-only: browse treks, book, cancel, history, export |

---

## Background Jobs

| Job | Trigger | What it does |
|---|---|---|
| Daily Reminders | Celery Beat — 08:00 IST every day | Emails trekkers whose trek starts within 3 days |
| Monthly Report | Celery Beat — 09:00 IST on the 1st | Emails admin an HTML report with trek and booking stats |
| Trekker CSV Export | User-triggered from trekker dashboard | Emails the trekker their full booking history as CSV |
| Admin Bookings Export | User-triggered from admin dashboard | Emails admin all bookings as CSV |
| Admin History Export | User-triggered from admin dashboard | Emails admin full trekking history as CSV |

---

## Frontend Scripts

```bash
npm run dev       # development server (Vite)
npm run build     # production build
npm run preview   # preview production build locally
npm run lint      # run oxlint + eslint with auto-fix
npm run format    # run prettier on src/
```