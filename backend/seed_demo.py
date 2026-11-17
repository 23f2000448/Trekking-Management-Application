"""
Demo seed script for Trekking Management Application
Run from the backend/ directory: python seed_demo.py

Prerequisites: run seed.py first

What this creates:
  - 10 Staff  (all with complete profiles, valid 10-digit contacts)
  - 30 Trekkers (all with complete profiles, valid 10-digit contacts)
  - 28 Treks spread across every month of 2026 (Jan–Dec)
  - ~129 Bookings with realistic booking dates per trek
"""

from app import app
from models import (
    db,
    User, Trekker, Staff, Trek, Booking,
    UserRole, UserStatus,
    TrekDifficulty, TrekStatus,
    BookingStatus
)
from werkzeug.security import generate_password_hash
from datetime import date, datetime, timedelta, timezone


# ── helpers ───────────────────────────────────────────────────────────────────

def make_password(raw):
    return generate_password_hash(raw)

def d(s):
    return date.fromisoformat(s)

def booking_dt(start_date, days_before):
    """Return a UTC-aware datetime N days before the trek's start date."""
    dt = datetime.combine(start_date, datetime.min.time()) - timedelta(days=days_before)
    return dt.replace(tzinfo=timezone.utc)


# ── data definitions ──────────────────────────────────────────────────────────

STAFF_DATA = [
    dict(name="Arjun Mehta",    email="arjun.mehta@tma.com",    contact="9811000001", experience="5-10 years",  specialization="High Altitude Treks"),
    dict(name="Priya Sharma",   email="priya.sharma@tma.com",   contact="9811000002", experience="5-10 years",  specialization="Forest & Nature Treks"),
    dict(name="Rahul Singh",    email="rahul.singh@tma.com",    contact="9811000003", experience="3-5 years",   specialization="Desert & Plateau Treks"),
    dict(name="Neha Verma",     email="neha.verma@tma.com",     contact="9811000004", experience="5-10 years",  specialization="River & Valley Treks"),
    dict(name="Vikram Joshi",   email="vikram.joshi@tma.com",   contact="9811000005", experience="10+ years",   specialization="Technical Treks"),
    dict(name="Ananya Kapoor",  email="ananya.kapoor@tma.com",  contact="9811000006", experience="3-5 years",   specialization="Beginner & Easy Treks"),
    dict(name="Rohan Patel",    email="rohan.patel@tma.com",    contact="9811000007", experience="5-10 years",  specialization="Camping & Navigation"),
    dict(name="Simran Kaur",    email="simran.kaur@tma.com",    contact="9811000008", experience="3-5 years",   specialization="Winter Treks"),
    dict(name="Tanvi Reddy",    email="tanvi.reddy@tma.com",    contact="9811000009", experience="3-5 years",   specialization="East India Treks"),
    dict(name="Mohit Rawat",    email="mohit.rawat@tma.com",    contact="9811000010", experience="10+ years",   specialization="Glacier & Snow Treks"),
]

TREKKER_DATA = [
    dict(name="Aarav Gupta",         email="aarav.gupta@gmail.com",         contact="9900000001"),
    dict(name="Ishita Malhotra",     email="ishita.malhotra@gmail.com",     contact="9900000002"),
    dict(name="Kabir Khanna",        email="kabir.khanna@gmail.com",        contact="9900000003"),
    dict(name="Meera Shah",          email="meera.shah@gmail.com",          contact="9900000004"),
    dict(name="Vivaan Kapoor",       email="vivaan.kapoor@gmail.com",       contact="9900000005"),
    dict(name="Anika Bansal",        email="anika.bansal@gmail.com",        contact="9900000006"),
    dict(name="Aryan Sethi",         email="aryan.sethi@gmail.com",         contact="9900000007"),
    dict(name="Riya Arora",          email="riya.arora@gmail.com",          contact="9900000008"),
    dict(name="Dev Malhotra",        email="dev.malhotra@gmail.com",        contact="9900000009"),
    dict(name="Tanya Jain",          email="tanya.jain@gmail.com",          contact="9900000010"),
    dict(name="Karan Chawla",        email="karan.chawla@gmail.com",        contact="9900000011"),
    dict(name="Sanya Mehta",         email="sanya.mehta@gmail.com",         contact="9900000012"),
    dict(name="Yash Agarwal",        email="yash.agarwal@gmail.com",        contact="9900000013"),
    dict(name="Diya Sharma",         email="diya.sharma@gmail.com",         contact="9900000014"),
    dict(name="Aman Verma",          email="aman.verma@gmail.com",          contact="9900000015"),
    dict(name="Nisha Kapoor",        email="nisha.kapoor@gmail.com",        contact="9900000016"),
    dict(name="Aditi Rao",           email="aditi.rao@gmail.com",           contact="9900000017"),
    dict(name="Manav Joshi",         email="manav.joshi@gmail.com",         contact="9900000018"),
    dict(name="Pooja Nair",          email="pooja.nair@gmail.com",          contact="9900000019"),
    dict(name="Harsh Patel",         email="harsh.patel@gmail.com",         contact="9900000020"),
    dict(name="Ritik Pandey",        email="ritik.pandey@gmail.com",        contact="9900000021"),
    dict(name="Sneha Thakur",        email="sneha.thakur@gmail.com",        contact="9900000022"),
    dict(name="Varun Mishra",        email="varun.mishra@gmail.com",        contact="9900000023"),
    dict(name="Prachi Dubey",        email="prachi.dubey@gmail.com",        contact="9900000024"),
    dict(name="Nikhil Saxena",       email="nikhil.saxena@gmail.com",       contact="9900000025"),
    dict(name="Swati Tiwari",        email="swati.tiwari@gmail.com",        contact="9900000026"),
    dict(name="Rohit Yadav",         email="rohit.yadav@gmail.com",         contact="9900000027"),
    dict(name="Anjali Srivastava",   email="anjali.srivastava@gmail.com",   contact="9900000028"),
    dict(name="Deepak Chaudhary",    email="deepak.chaudhary@gmail.com",    contact="9900000029"),
    dict(name="Kavya Nair",          email="kavya.nair@gmail.com",          contact="9900000030"),
]

TREK_DATA = [
    # ── COMPLETED — January 2026 ──────────────────────────────────────────────
    dict(name="Chopta Chandrashila",   location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=3,  slots=20, staff_idx=0, status=TrekStatus.COMPLETED, start_date=d("2026-01-10"), end_date=d("2026-01-13")),
    dict(name="Kuari Pass Trek",        location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=18, staff_idx=1, status=TrekStatus.COMPLETED, start_date=d("2026-01-22"), end_date=d("2026-01-27")),
    # ── COMPLETED — February 2026 ─────────────────────────────────────────────
    dict(name="Deoriatal Trek",         location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=2, status=TrekStatus.COMPLETED, start_date=d("2026-02-05"), end_date=d("2026-02-07")),
    dict(name="Pindari Glacier Trek",   location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=3, status=TrekStatus.COMPLETED, start_date=d("2026-02-15"), end_date=d("2026-02-22")),
    # ── COMPLETED — March 2026 ────────────────────────────────────────────────
    dict(name="Kedarkantha Trek",       location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=25, staff_idx=4, status=TrekStatus.COMPLETED, start_date=d("2026-03-10"), end_date=d("2026-03-15")),
    dict(name="Sandakphu Trek",         location="West Bengal",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=5, status=TrekStatus.COMPLETED, start_date=d("2026-03-20"), end_date=d("2026-03-27")),
    # ── COMPLETED — April 2026 ────────────────────────────────────────────────
    dict(name="Bhrigu Lake Trek",       location="Himachal Pradesh",  difficulty=TrekDifficulty.MODERATE, duration=4,  slots=20, staff_idx=6, status=TrekStatus.COMPLETED, start_date=d("2026-04-07"), end_date=d("2026-04-11")),
    dict(name="Hampta Pass Trek",       location="Himachal Pradesh",  difficulty=TrekDifficulty.MODERATE, duration=5,  slots=20, staff_idx=7, status=TrekStatus.COMPLETED, start_date=d("2026-04-18"), end_date=d("2026-04-23")),
    # ── COMPLETED — May 2026 ──────────────────────────────────────────────────
    dict(name="Triund Trek",            location="McLeod Ganj",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=8, status=TrekStatus.COMPLETED, start_date=d("2026-05-05"), end_date=d("2026-05-07")),
    dict(name="Rupin Pass Trek",        location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=8,  slots=15, staff_idx=9, status=TrekStatus.COMPLETED, start_date=d("2026-05-15"), end_date=d("2026-05-23")),
    # ── COMPLETED — June 2026 ─────────────────────────────────────────────────
    dict(name="Kheerganga Trek",        location="Parvati Valley",    difficulty=TrekDifficulty.MODERATE, duration=3,  slots=20, staff_idx=0, status=TrekStatus.COMPLETED, start_date=d("2026-06-08"), end_date=d("2026-06-11")),
    dict(name="Nag Tibba Trek",         location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=1, status=TrekStatus.COMPLETED, start_date=d("2026-06-21"), end_date=d("2026-06-23")),
    # ── COMPLETED — July 2026 ─────────────────────────────────────────────────
    dict(name="Beas Kund Trek",         location="Manali",            difficulty=TrekDifficulty.MODERATE, duration=4,  slots=18, staff_idx=2, status=TrekStatus.COMPLETED, start_date=d("2026-07-10"), end_date=d("2026-07-14")),
    dict(name="Valley of Flowers Trek", location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=6,  slots=20, staff_idx=3, status=TrekStatus.COMPLETED, start_date=d("2026-07-22"), end_date=d("2026-07-28")),
    # ── COMPLETED — August 2026 ───────────────────────────────────────────────
    dict(name="Tarsar Marsar Trek",     location="Kashmir",           difficulty=TrekDifficulty.MODERATE, duration=7,  slots=18, staff_idx=4, status=TrekStatus.COMPLETED, start_date=d("2026-08-05"), end_date=d("2026-08-12")),
    dict(name="Kasol Kheerganga",       location="Himachal Pradesh",  difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=5, status=TrekStatus.COMPLETED, start_date=d("2026-08-20"), end_date=d("2026-08-22")),
    # ── COMPLETED — September 2026 ────────────────────────────────────────────
    dict(name="Prashar Lake Trek",      location="Himachal Pradesh",  difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=6, status=TrekStatus.COMPLETED, start_date=d("2026-09-08"), end_date=d("2026-09-10")),
    dict(name="Roopkund Trek",          location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=8,  slots=15, staff_idx=7, status=TrekStatus.COMPLETED, start_date=d("2026-09-18"), end_date=d("2026-09-26")),
    # ── COMPLETED — October 2026 ──────────────────────────────────────────────
    dict(name="Dayara Bugyal Trek",     location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=4,  slots=30, staff_idx=8, status=TrekStatus.COMPLETED, start_date=d("2026-10-08"), end_date=d("2026-10-12")),
    dict(name="Har Ki Dun Trek",        location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=6,  slots=20, staff_idx=9, status=TrekStatus.COMPLETED, start_date=d("2026-10-20"), end_date=d("2026-10-26")),
    # ── CLOSED — November 2026 (past, booking closed) ─────────────────────────
    dict(name="Kedarkantha Autumn",     location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=25, staff_idx=0, status=TrekStatus.CLOSED,    start_date=d("2026-11-01"), end_date=d("2026-11-06")),
    dict(name="Nag Tibba Autumn",       location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=20, staff_idx=1, status=TrekStatus.CLOSED,    start_date=d("2026-11-08"), end_date=d("2026-11-10")),
    # ── OPEN — November 2026 (upcoming) ───────────────────────────────────────
    dict(name="Brahmatal Trek",         location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=6,  slots=20, staff_idx=2, status=TrekStatus.OPEN,      start_date=d("2026-11-22"), end_date=d("2026-11-28")),
    dict(name="Sandakphu Winter Trek",  location="West Bengal",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=3, status=TrekStatus.OPEN,      start_date=d("2026-11-28"), end_date=d("2026-12-05")),
    # ── OPEN — December 2026 ──────────────────────────────────────────────────
    dict(name="Chopta Winter Trek",     location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=3,  slots=20, staff_idx=4, status=TrekStatus.OPEN,      start_date=d("2026-12-05"), end_date=d("2026-12-08")),
    dict(name="Goechala Trek",          location="Sikkim",            difficulty=TrekDifficulty.HARD,     duration=11, slots=12, staff_idx=5, status=TrekStatus.OPEN,      start_date=d("2026-12-12"), end_date=d("2026-12-23")),
    # ── PENDING — December 2026 ───────────────────────────────────────────────
    dict(name="Dzongri Trek",           location="Sikkim",            difficulty=TrekDifficulty.MODERATE, duration=6,  slots=18, staff_idx=None, status=TrekStatus.PENDING, start_date=d("2026-12-20"), end_date=d("2026-12-26")),
    dict(name="Pin Parvati Trek",       location="Himachal Pradesh",  difficulty=TrekDifficulty.HARD,     duration=10, slots=12, staff_idx=6,  status=TrekStatus.PENDING,  start_date=d("2026-12-25"), end_date=d("2027-01-04")),
]

# BOOKING_DATA: (trekker_idx, trek_idx, status, days_before_trek_start)
# booking_date is computed as trek.start_date - timedelta(days=days_before)
BOOKING_DATA = [
    # Trek 0 — Chopta Chandrashila (COMPLETED, Jan 10)
    ( 0,  0, BookingStatus.COMPLETED, 28),
    ( 1,  0, BookingStatus.COMPLETED, 21),
    ( 2,  0, BookingStatus.CANCELLED, 15),
    ( 3,  0, BookingStatus.COMPLETED, 20),
    ( 4,  0, BookingStatus.COMPLETED, 14),
    # Trek 1 — Kuari Pass (COMPLETED, Jan 22)
    ( 5,  1, BookingStatus.COMPLETED, 25),
    ( 6,  1, BookingStatus.COMPLETED, 20),
    ( 7,  1, BookingStatus.CANCELLED, 18),
    ( 8,  1, BookingStatus.COMPLETED, 16),
    ( 9,  1, BookingStatus.COMPLETED, 14),
    # Trek 2 — Deoriatal (COMPLETED, Feb 5)
    (10,  2, BookingStatus.COMPLETED, 30),
    (11,  2, BookingStatus.COMPLETED, 22),
    (12,  2, BookingStatus.CANCELLED, 20),
    (13,  2, BookingStatus.COMPLETED, 17),
    (14,  2, BookingStatus.COMPLETED, 14),
    # Trek 3 — Pindari Glacier (COMPLETED, Feb 15)
    ( 0,  3, BookingStatus.COMPLETED, 28),
    ( 2,  3, BookingStatus.COMPLETED, 25),
    ( 4,  3, BookingStatus.CANCELLED, 20),
    ( 6,  3, BookingStatus.COMPLETED, 18),
    ( 8,  3, BookingStatus.COMPLETED, 15),
    # Trek 4 — Kedarkantha Spring (COMPLETED, Mar 10)
    (15,  4, BookingStatus.COMPLETED, 30),
    (16,  4, BookingStatus.COMPLETED, 24),
    (17,  4, BookingStatus.CANCELLED, 19),
    (18,  4, BookingStatus.COMPLETED, 16),
    (19,  4, BookingStatus.COMPLETED, 14),
    # Trek 5 — Sandakphu Spring (COMPLETED, Mar 20)
    ( 1,  5, BookingStatus.COMPLETED, 28),
    ( 3,  5, BookingStatus.COMPLETED, 22),
    ( 5,  5, BookingStatus.CANCELLED, 18),
    ( 7,  5, BookingStatus.COMPLETED, 15),
    ( 9,  5, BookingStatus.COMPLETED, 14),
    # Trek 6 — Bhrigu Lake (COMPLETED, Apr 7)
    (20,  6, BookingStatus.COMPLETED, 25),
    (21,  6, BookingStatus.COMPLETED, 20),
    (22,  6, BookingStatus.CANCELLED, 18),
    (23,  6, BookingStatus.COMPLETED, 16),
    (24,  6, BookingStatus.COMPLETED, 14),
    # Trek 7 — Hampta Pass Spring (COMPLETED, Apr 18)
    (10,  7, BookingStatus.COMPLETED, 28),
    (12,  7, BookingStatus.COMPLETED, 22),
    (14,  7, BookingStatus.CANCELLED, 17),
    (16,  7, BookingStatus.COMPLETED, 15),
    (18,  7, BookingStatus.COMPLETED, 14),
    # Trek 8 — Triund Spring (COMPLETED, May 5)
    (25,  8, BookingStatus.COMPLETED, 21),
    (26,  8, BookingStatus.COMPLETED, 18),
    (27,  8, BookingStatus.CANCELLED, 15),
    (28,  8, BookingStatus.COMPLETED, 12),
    (29,  8, BookingStatus.COMPLETED, 10),
    # Trek 9 — Rupin Pass (COMPLETED, May 15)
    ( 0,  9, BookingStatus.COMPLETED, 30),
    ( 5,  9, BookingStatus.COMPLETED, 25),
    (10,  9, BookingStatus.CANCELLED, 20),
    (15,  9, BookingStatus.COMPLETED, 17),
    (20,  9, BookingStatus.COMPLETED, 14),
    # Trek 10 — Kheerganga (COMPLETED, Jun 8)
    ( 1, 10, BookingStatus.COMPLETED, 28),
    ( 6, 10, BookingStatus.COMPLETED, 22),
    (11, 10, BookingStatus.CANCELLED, 18),
    (16, 10, BookingStatus.COMPLETED, 15),
    (21, 10, BookingStatus.COMPLETED, 14),
    # Trek 11 — Nag Tibba Summer (COMPLETED, Jun 21)
    ( 2, 11, BookingStatus.COMPLETED, 20),
    ( 7, 11, BookingStatus.COMPLETED, 17),
    (12, 11, BookingStatus.CANCELLED, 14),
    (17, 11, BookingStatus.COMPLETED, 12),
    (22, 11, BookingStatus.COMPLETED, 10),
    # Trek 12 — Beas Kund (COMPLETED, Jul 10)
    ( 3, 12, BookingStatus.COMPLETED, 28),
    ( 8, 12, BookingStatus.COMPLETED, 22),
    (13, 12, BookingStatus.CANCELLED, 18),
    (18, 12, BookingStatus.COMPLETED, 15),
    (23, 12, BookingStatus.COMPLETED, 14),
    # Trek 13 — Valley of Flowers (COMPLETED, Jul 22)
    ( 4, 13, BookingStatus.COMPLETED, 30),
    ( 9, 13, BookingStatus.COMPLETED, 24),
    (14, 13, BookingStatus.CANCELLED, 20),
    (19, 13, BookingStatus.COMPLETED, 16),
    (24, 13, BookingStatus.COMPLETED, 14),
    # Trek 14 — Tarsar Marsar (COMPLETED, Aug 5)
    (25, 14, BookingStatus.COMPLETED, 28),
    (27, 14, BookingStatus.COMPLETED, 22),
    (29, 14, BookingStatus.CANCELLED, 18),
    ( 0, 14, BookingStatus.COMPLETED, 15),
    ( 2, 14, BookingStatus.COMPLETED, 14),
    # Trek 15 — Kasol Kheerganga (COMPLETED, Aug 20)
    ( 4, 15, BookingStatus.COMPLETED, 20),
    ( 8, 15, BookingStatus.COMPLETED, 17),
    (12, 15, BookingStatus.CANCELLED, 14),
    (16, 15, BookingStatus.COMPLETED, 12),
    (20, 15, BookingStatus.COMPLETED, 10),
    # Trek 16 — Prashar Lake Sep (COMPLETED, Sep 8)
    ( 5, 16, BookingStatus.COMPLETED, 25),
    (10, 16, BookingStatus.COMPLETED, 20),
    (15, 16, BookingStatus.CANCELLED, 17),
    (20, 16, BookingStatus.COMPLETED, 15),
    (25, 16, BookingStatus.COMPLETED, 14),
    # Trek 17 — Roopkund Sep (COMPLETED, Sep 18)
    ( 1, 17, BookingStatus.COMPLETED, 30),
    ( 7, 17, BookingStatus.COMPLETED, 25),
    (13, 17, BookingStatus.CANCELLED, 20),
    (19, 17, BookingStatus.COMPLETED, 17),
    (26, 17, BookingStatus.COMPLETED, 14),
    # Trek 18 — Dayara Bugyal Oct (COMPLETED, Oct 8)
    ( 3, 18, BookingStatus.COMPLETED, 25),
    ( 9, 18, BookingStatus.COMPLETED, 20),
    (15, 18, BookingStatus.CANCELLED, 16),
    (21, 18, BookingStatus.COMPLETED, 14),
    (27, 18, BookingStatus.COMPLETED, 12),
    # Trek 19 — Har Ki Dun Oct (COMPLETED, Oct 20)
    ( 5, 19, BookingStatus.COMPLETED, 28),
    (11, 19, BookingStatus.COMPLETED, 22),
    (17, 19, BookingStatus.CANCELLED, 18),
    (23, 19, BookingStatus.COMPLETED, 15),
    (28, 19, BookingStatus.COMPLETED, 14),
    # Trek 20 — Kedarkantha Autumn (CLOSED, Nov 1)
    ( 2, 20, BookingStatus.BOOKED, 30),
    ( 8, 20, BookingStatus.BOOKED, 25),
    (14, 20, BookingStatus.CANCELLED, 20),
    (20, 20, BookingStatus.BOOKED, 18),
    (26, 20, BookingStatus.BOOKED, 15),
    # Trek 21 — Nag Tibba Autumn (CLOSED, Nov 8)
    ( 4, 21, BookingStatus.BOOKED, 28),
    (10, 21, BookingStatus.BOOKED, 22),
    (16, 21, BookingStatus.CANCELLED, 18),
    (22, 21, BookingStatus.BOOKED, 15),
    (28, 21, BookingStatus.BOOKED, 12),
    # Trek 22 — Brahmatal (OPEN, Nov 22)
    ( 6, 22, BookingStatus.BOOKED, 10),
    (12, 22, BookingStatus.BOOKED,  8),
    (18, 22, BookingStatus.CANCELLED, 7),
    (24, 22, BookingStatus.BOOKED,  6),
    # Trek 23 — Sandakphu Winter (OPEN, Nov 28)
    ( 0, 23, BookingStatus.BOOKED, 16),
    ( 7, 23, BookingStatus.BOOKED, 14),
    (14, 23, BookingStatus.CANCELLED, 12),
    (21, 23, BookingStatus.BOOKED, 11),
    # Trek 24 — Chopta Winter (OPEN, Dec 5)
    ( 3, 24, BookingStatus.BOOKED, 22),
    ( 9, 24, BookingStatus.BOOKED, 20),
    (16, 24, BookingStatus.CANCELLED, 18),
    (22, 24, BookingStatus.BOOKED, 16),
    # Trek 25 — Goechala (OPEN, Dec 12)
    ( 1, 25, BookingStatus.BOOKED, 28),
    ( 8, 25, BookingStatus.CANCELLED, 25),
    (15, 25, BookingStatus.BOOKED, 22),
    # Trek 26 — Dzongri (PENDING, Dec 20)
    ( 5, 26, BookingStatus.BOOKED, 35),
    (11, 26, BookingStatus.BOOKED, 32),
    # Trek 27 — Pin Parvati (PENDING, Dec 25)
    ( 2, 27, BookingStatus.BOOKED, 40),
    (13, 27, BookingStatus.BOOKED, 38),
]


# ── seed function ─────────────────────────────────────────────────────────────

def seed():
    with app.app_context():

        if Staff.query.count() > 0:
            print("Demo data already exists.")
            return

        print("Seeding...")

        # Staff
        staff_users = []
        for s in STAFF_DATA:
            u = User(
                name=s["name"],
                email=s["email"],
                password_hash=make_password("staff@123"),
                role=UserRole.STAFF,
                status=UserStatus.ACTIVE,
            )
            db.session.add(u)
            db.session.flush()
            profile = Staff(
                user_id=u.id,
                contact=s["contact"],
                experience=s["experience"],
                specialization=s["specialization"],
            )
            db.session.add(profile)
            db.session.flush()
            staff_users.append(profile)
        print(f"  Created {len(staff_users)} staff members")

        # Trekkers
        trekker_users = []
        for t in TREKKER_DATA:
            u = User(
                name=t["name"],
                email=t["email"],
                password_hash=make_password("trekker@123"),
                role=UserRole.TREKKER,
                status=UserStatus.ACTIVE,
            )
            db.session.add(u)
            db.session.flush()
            profile = Trekker(user_id=u.id, contact=t["contact"])
            db.session.add(profile)
            db.session.flush()
            trekker_users.append(u)
        print(f"  Created {len(trekker_users)} trekkers")

        # Treks
        treks = []
        for t in TREK_DATA:
            staff_profile = staff_users[t["staff_idx"]] if t["staff_idx"] is not None else None
            trek = Trek(
                name=t["name"],
                location=t["location"],
                difficulty=t["difficulty"],
                duration=t["duration"],
                slots=t["slots"],
                staff_id=staff_profile.id if staff_profile else None,
                status=t["status"],
                start_date=t["start_date"],
                end_date=t["end_date"],
            )
            db.session.add(trek)
            db.session.flush()
            treks.append(trek)
        print(f"  Created {len(treks)} treks")

        # Bookings
        count = 0
        for trekker_idx, trek_idx, b_status, days_before in BOOKING_DATA:
            trek = treks[trek_idx]
            booking = Booking(
                user_id=trekker_users[trekker_idx].id,
                trek_id=trek.id,
                booking_date=booking_dt(trek.start_date, days_before),
                status=b_status,
            )
            db.session.add(booking)
            count += 1
        print(f"  Created {count} bookings")

        db.session.commit()
        print("\nDone! Login credentials:")
        print("  Staff  : arjun.mehta@tma.com (and others) / staff@123")
        print("  Trekker: aarav.gupta@gmail.com (and others) / trekker@123")


if __name__ == "__main__":
    seed()