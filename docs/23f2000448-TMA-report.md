**App Dev Project Report**

*Trekking Management Application*

# **1\. Student Details**

Name: Tanuj Nain

Roll Number: 23f2000448

Email: 23f2000448@ds.study.iitm.ac.in

**About Me:**

I am a student enrolled in the IIT Madras BS in Data Science and Applications program. I have an interest in full-stack web development and enjoy building practical applications that combine robust backend systems with intuitive user interfaces.

# **2\. Project Details**

**Project Title: Trekking Management Application**

**Problem Statement:**

To design and build a full-stack web application that enables administrators, trek staff, and trekkers to manage trekking activities efficiently through role-based access control. The system must handle trek creation, staff assignment, slot management, booking lifecycle, overbooking prevention, and automated email reporting.

**Approach:**

The application follows a decoupled architecture: a Flask REST API backend connected to an SQLite database via SQLAlchemy, and a Vue 3 Single Page Application frontend. JWT tokens handle authentication with role-based route guards on both the API (Flask decorators) and the client (Vue Router guards). Redis caches frequently accessed open trek listings with a 5-minute TTL, invalidated on booking, cancellation, or trek status/slot updates. Celery handles background tasks including daily trek reminders, monthly admin reports, and user-triggered CSV exports delivered by email.

# **3\. AI / LLM Declaration**

I used Claude by Anthropic as an AI assistant during this project. The usage included:

* Guidance on project architecture and design decisions

* Learning Vue 3 syntax and understanding framework conventions (watchers, reactivity patterns)

* Writing the README.md documentation file

* Writing the seed\_demo.py file (demo data seeding script)

* Debugging and implementing fixes for specific issues, including cascade delete on trek removal, JWT identity type mismatch causing 403 errors, trek duration auto-calculation, staff participants page, and on-demand CSV export endpoints

The extent of AI / LLM usage is approximately 20-25%. The core application, including database design, models, authentication flow, all major route logic, frontend components, Celery tasks, and Redis caching, was implemented independently. AI assistance was used selectively to resolve specific bugs, learn unfamiliar syntax, and speed up implementation of well-understood features.

All code received from AI assistance was reviewed, understood, and integrated manually.

# **4\. Technologies and Frameworks Used**

| Technology / Library | Purpose |
| :---- | :---- |
| **Python 3.12.3** | Runtime environment for the backend application |
| **Flask 3.1.3** | Core backend web framework (REST API) |
| **Flask-SQLAlchemy 3.0.3** | ORM for database interactions with SQLite |
| **Flask-JWT-Extended 4.7.4** | JWT-based authentication and session tokens |
| **Flask-Security-Too 5.4.1** | Security utilities and password hashing |
| **Flask-Mail 0.9.1** | Email sending for reminders and reports |
| **Flask-Cors 4.0.0** | Cross-Origin Resource Sharing for frontend-backend communication |
| **Werkzeug 3.1.8** | WSGI utilities and password hashing helpers |
| **python-dotenv 1.0.1** | Loading environment variables from .env file |
| **Celery 5.3.6** | Distributed task queue for background jobs |
| **Redis 7.4.0** | Message broker for Celery and in-memory caching (5-min TTL) |
| **SQLite** | Lightweight relational database for persistent storage |
| **Vue 3.5.42** | Progressive JavaScript framework for the SPA frontend |
| **Vue Router 5.3.1** | Client-side routing with per-role navigation guards |
| **Pinia 4.0.3** | State management for auth token, role, and user identity |
| **Vite 8.2.2** | Frontend build tool and development server |
| **Node.js 22+** | JavaScript runtime for the frontend toolchain |

# **5\. Database Schema / ER Diagram**

**Tables:**

## **users**

| Column | Type / Constraints |
| :---- | :---- |
| **id** | INTEGER, Primary Key, Auto-increment |
| **name** | VARCHAR(120), NOT NULL |
| **email** | VARCHAR(120), NOT NULL, UNIQUE |
| **password\_hash** | VARCHAR(256), NOT NULL |
| **role** | ENUM (admin, staff, trekker), NOT NULL |
| **status** | ENUM (active, blacklisted), NOT NULL, Default: active |
| **created\_at** | TIMESTAMP, NOT NULL, Default: UTC now |

## **trekkers**

| Column | Type / Constraints |
| :---- | :---- |
| **id** | INTEGER, Primary Key, Auto-increment |
| **user\_id** | INTEGER, Foreign Key (users.id), NOT NULL, UNIQUE |
| **contact** | VARCHAR(15), Nullable |

## **staff**

| Column | Type / Constraints |
| :---- | :---- |
| **id** | INTEGER, Primary Key, Auto-increment |
| **user\_id** | INTEGER, Foreign Key (users.id), NOT NULL, UNIQUE |
| **contact** | VARCHAR(15), Nullable |
| **experience** | VARCHAR(100), Nullable |
| **specialization** | VARCHAR(100), Nullable |

## **treks**

| Column | Type / Constraints |
| :---- | :---- |
| **id** | INTEGER, Primary Key, Auto-increment |
| **name** | VARCHAR(120), NOT NULL |
| **location** | VARCHAR(120), NOT NULL |
| **difficulty** | ENUM (easy, moderate, hard), NOT NULL |
| **duration** | INTEGER, NOT NULL (days) |
| **slots** | INTEGER, NOT NULL |
| **staff\_id** | INTEGER, Foreign Key (staff.id), Nullable |
| **status** | ENUM (pending, open, closed, completed), NOT NULL |
| **start\_date** | DATE, NOT NULL |
| **end\_date** | DATE, NOT NULL |
| **created\_at** | TIMESTAMP, NOT NULL, Default: UTC now |

## **bookings**

| Column | Type / Constraints |
| :---- | :---- |
| **id** | INTEGER, Primary Key, Auto-increment |
| **user\_id** | INTEGER, Foreign Key (users.id), NOT NULL |
| **trek\_id** | INTEGER, Foreign Key (treks.id), NOT NULL |
| **booking\_date** | TIMESTAMP, NOT NULL, Default: UTC now |
| **status** | ENUM (booked, cancelled, completed), NOT NULL |

**Relationships:**

* One-to-One: users \-\> trekkers (a user may have one trekker profile)

* One-to-One: users \-\> staff (a user may have one staff profile)

* One-to-Many: users \-\> bookings (a user can have multiple bookings)

* One-to-Many: staff \-\> treks (a staff member can be assigned multiple treks)

* One-to-Many: treks \-\> bookings (a trek can have multiple bookings)

* Unique constraint: (user\_id, trek\_id) on bookings prevents duplicate bookings

**ER Diagram:**

![][image1]

# **6\. API Resource Endpoints**

All protected endpoints require an Authorization: Bearer \<token\> header with a valid JWT token. Role-based access is enforced by Flask decorators (admin\_required, staff\_required, trekker\_required).

| Endpoint | Method | Description |
| :---- | :---- | :---- |
| **/api/auth/register** | POST | Register a new trekker account |
| **/api/auth/login** | POST | Authenticate any role; returns a JWT token |
| **/api/admin/dashboard** | GET | Retrieve admin dashboard statistics (cached) |
| **/api/admin/treks** | GET | List all treks with filters |
| **/api/admin/treks/\<id\>** | GET | Get details of a specific trek |
| **/api/admin/treks** | POST | Create a new trek |
| **/api/admin/treks/\<id\>** | PUT | Update trek details |
| **/api/admin/treks/\<id\>** | DELETE | Delete a trek |
| **/api/admin/staff** | GET | List all staff members |
| **/api/admin/staff/dropdown** | GET | Staff list for dropdown selection |
| **/api/admin/staff/\<id\>** | GET | Get a specific staff member |
| **/api/admin/staff** | POST | Create a new staff account |
| **/api/admin/staff/\<id\>** | PUT | Update staff details |
| **/api/admin/staff/\<id\>** | DELETE | Remove a staff account |
| **/api/admin/staff/\<id\>/status** | PATCH | Toggle staff active/blacklisted status |
| **/api/admin/trekkers** | GET | List all registered trekkers |
| **/api/admin/trekkers/\<id\>/status** | PATCH | Toggle trekker active/blacklisted status |
| **/api/admin/bookings** | GET | List all bookings across all treks |
| **/api/admin/reports** | GET | Trek and booking analytics report |
| **/api/admin/trekking-history** | GET | Completed trekking history |
| **/api/admin/export/bookings** | GET | Download all bookings as CSV file |
| **/api/admin/export/bookings/email** | POST | Email all bookings CSV to admin (async via Celery) |
| **/api/admin/export/history** | GET | Download full trekking history as CSV file |
| **/api/admin/export/history/email** | POST | Email trekking history CSV to admin (async via Celery) |
| **/api/admin/export/report** | GET | Download admin report as CSV file |
| **/api/admin/export/report/email** | POST | Email admin report CSV (async via Celery) |
| **/api/admin/reports/monthly** | GET | Retrieve the monthly analytics report |
| **/api/admin/reports/monthly/email** | POST | Email a monthly report to admin (async via Celery) |
| **/api/staff/dashboard** | GET | Staff dashboard (assigned treks only) |
| **/api/staff/treks/\<id\>** | GET | Get details of an assigned trek |
| **/api/staff/treks/\<id\>** | PUT | Update trek status or slot count |
| **/api/staff/treks/\<id\>/complete** | PUT | Mark a trek as completed |
| **/api/staff/profile** | GET | Get staff profile |
| **/api/staff/profile** | PUT | Update staff profile |
| **/api/staff/participants** | GET | List all participants across all assigned treks |
| **/api/trekker/profile** | GET | Get trekker profile |
| **/api/trekker/profile** | PUT | Update trekker profile |
| **/api/trekker/treks** | GET | Browse open treks with search and filter |
| **/api/trekker/treks/\<id\>/book** | POST | Book a trek slot |
| **/api/trekker/bookings** | GET | List personal bookings |
| **/api/trekker/bookings/\<id\>/cancel** | PUT | Cancel a booking |
| **/api/trekker/export-history** | POST | Trigger CSV export via email (Celery async) |
| **/api/trekker/export/download** | GET | Download personal booking history as CSV file |
| **/api/trekker/history** | GET | View personal trekking history |

*Note: A YAML API definition file (api.yaml) is included separately in the submission ZIP.*

# **7\. Architecture and Features**

**Architecture Overview:**

* app.py: Flask application factory, configuration, blueprint registration, and Celery setup.

* models.py: SQLAlchemy ORM models (User, Trekker, Staff, Trek, Booking).

* routes/auth.py: /api/auth \- register (trekker only) and login.

* routes/admin.py: /api/admin \- management endpoints for treks, staff, trekkers, bookings, reports, and CSV exports.

* routes/staff.py: /api/staff \- assigned trek operations, profile management, and participant listing.

* routes/trekker.py: /api/trekker \- booking, search, history, CSV download, and email export.

* utils/decorators.py: Role-based access decorators.

* tasks.py: Celery tasks for daily reminders, monthly reports, and CSV exports (trekker and admin).

* cache.py: Redis cache client (db=1, 5-minute TTL for open trek listings).

* celery\_beat\_schedule.py: Scheduled jobs \- reminders at 08:00 IST, monthly report on the 1st at 09:00 IST.

* seed.py: Creates database and seeds admin account (run once).

* seed\_demo.py: Seeds 10 staff, 50 trekkers, 28 treks, and approximately 280 bookings for demo purposes.

**Frontend Structure:**

* src/views/auth/: LoginView and RegisterView

* src/views/admin/: Dashboard, ManageTreks, TrekForm, ManageStaff, StaffForm, ManageTrekkers, ManageBookings, Reports, TrekkingHistory

* src/views/staff/: DashboardView, TrekDetailView, ParticipantsView, ProfileView

* src/views/trekker/: DashboardView, ProfileView

* src/stores/auth.js: Pinia store for JWT token, user role, and identity

* src/router/index.js: Vue Router with per-role navigation guards

**Trek Status Flow:**

*PENDING \-\> OPEN \-\> CLOSED \-\> COMPLETED*

* PENDING: Set by admin on trek creation; not bookable

* OPEN: Set by staff; trekkers can book available slots

* CLOSED: Set by staff; no new bookings accepted

* COMPLETED: Set by staff; trek finished

**Implemented Features:**

* JWT-based authentication with role-based access control.

* Admin dashboard with statistics, trek and staff management, blacklisting, and booking oversight.

* Staff dashboard restricted to assigned treks; supports slot updates, status changes, and trek completion.

* Staff participants page listing all participants across assigned treks; staff can remove a participant.

* Trekker dashboard with search and filter, booking, cancellation, history viewing, and CSV download.

* Overbooking, duplicate booking, and date-conflict prevention (overlapping trek dates) enforced at the backend.

* Trek duration auto-calculated from start and end dates; mismatch is rejected on the backend.

* Redis caching for open trek listings with 5-minute TTL; cache invalidated on booking, cancellation, or trek status/slot updates.

* Celery async background jobs: daily trek reminders, monthly admin reports, and admin/trekker CSV exports by email or direct download.

* Responsive Vue 3 SPA with per-role sidebar navigation.

**Additional Features:**

* On-demand CSV export for admin — bookings, trekking history, and reports as direct downloads or email attachments

* On-demand CSV export for trekkers — booking history as direct download or email attachment

* Monthly analytics report available on demand and emailed to admin on the 1st of each month

* Daily trek reminders sent to trekkers whose trek starts within 3 days

# **8\. Video Presentation**

**Drive Link:**

https\://drive.google.com/drive/folders/1QIdxmAdfca2fivxYQkPUmLx1jBzXkrqq

*(Accessible to all with "View" permission.)*

[image1]: <data:image/png;base64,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>