"""
Fresh seed script for Trekking Management Application V2
Run from the backend/ directory: python seed_fresh.py

What this creates:
  - 1 Admin
  - 8 Staff  (all with complete profiles, valid 10-digit contacts)
  - 20 Trekkers (all with complete profiles, valid 10-digit contacts)
  - 15 Treks spread across all statuses and difficulties
  - ~60 Bookings with realistic mixed statuses
"""

from app import app
from models import (
    db,
    User, Trekker, Staff, Trek, Booking,
    UserRole, UserStatus,
    TrekDifficulty, TrekStatus,
    BookingStatus, PaymentStatus,
)
from werkzeug.security import generate_password_hash
from datetime import date, datetime, timezone


# ── helpers ──────────────────────────────────────────────────────────────────

def make_password(raw):
    return generate_password_hash(raw)

def utcnow():
    return datetime.now(timezone.utc)

def d(s):
    return date.fromisoformat(s)


# ── data definitions ──────────────────────────────────────────────────────────

STAFF_DATA = [
    dict(name="Arjun Mehta",   email="arjun.mehta@tma.com",   contact="9811000001", experience="8 years",  specialization="High Altitude Treks"),
    dict(name="Priya Sharma",  email="priya.sharma@tma.com",  contact="9811000002", experience="6 years",  specialization="Forest & Nature Treks"),
    dict(name="Rahul Singh",   email="rahul.singh@tma.com",   contact="9811000003", experience="5 years",  specialization="Desert & Plateau Treks"),
    dict(name="Neha Verma",    email="neha.verma@tma.com",    contact="9811000004", experience="7 years",  specialization="River & Valley Treks"),
    dict(name="Vikram Joshi",  email="vikram.joshi@tma.com",  contact="9811000005", experience="10 years", specialization="Technical Treks"),
    dict(name="Ananya Kapoor", email="ananya.kapoor@tma.com", contact="9811000006", experience="4 years",  specialization="Beginner & Easy Treks"),
    dict(name="Rohan Patel",   email="rohan.patel@tma.com",   contact="9811000007", experience="6 years",  specialization="Camping & Navigation"),
    dict(name="Simran Kaur",   email="simran.kaur@tma.com",   contact="9811000008", experience="5 years",  specialization="Winter Treks"),
]

TREKKER_DATA = [
    dict(name="Aarav Gupta",      email="aarav.gupta@gmail.com",      contact="9900000001"),
    dict(name="Ishita Malhotra",  email="ishita.malhotra@gmail.com",  contact="9900000002"),
    dict(name="Kabir Khanna",     email="kabir.khanna@gmail.com",     contact="9900000003"),
    dict(name="Meera Shah",       email="meera.shah@gmail.com",       contact="9900000004"),
    dict(name="Vivaan Kapoor",    email="vivaan.kapoor@gmail.com",    contact="9900000005"),
    dict(name="Anika Bansal",     email="anika.bansal@gmail.com",     contact="9900000006"),
    dict(name="Aryan Sethi",      email="aryan.sethi@gmail.com",      contact="9900000007"),
    dict(name="Riya Arora",       email="riya.arora@gmail.com",       contact="9900000008"),
    dict(name="Dev Malhotra",     email="dev.malhotra@gmail.com",     contact="9900000009"),
    dict(name="Tanya Jain",       email="tanya.jain@gmail.com",       contact="9900000010"),
    dict(name="Karan Chawla",     email="karan.chawla@gmail.com",     contact="9900000011"),
    dict(name="Sanya Mehta",      email="sanya.mehta@gmail.com",      contact="9900000012"),
    dict(name="Yash Agarwal",     email="yash.agarwal@gmail.com",     contact="9900000013"),
    dict(name="Diya Sharma",      email="diya.sharma@gmail.com",      contact="9900000014"),
    dict(name="Aman Verma",       email="aman.verma@gmail.com",       contact="9900000015"),
    dict(name="Nisha Kapoor",     email="nisha.kapoor@gmail.com",     contact="9900000016"),
    dict(name="Aditi Rao",        email="aditi.rao@gmail.com",        contact="9900000017"),
    dict(name="Manav Joshi",      email="manav.joshi@gmail.com",      contact="9900000018"),
    dict(name="Pooja Nair",       email="pooja.nair@gmail.com",       contact="9900000019"),
    dict(name="Harsh Patel",      email="harsh.patel@gmail.com",      contact="9900000020"),
]

# staff_idx refers to index in STAFF_DATA (0-based); None = unassigned
# slots = total capacity (available_slots in the app sense is slots minus active bookings,
# but the DB column 'slots' is just the total — your app manages this as a static value)
TREK_DATA = [
    # ── COMPLETED (past treks) ────────────────────────────────────────────────
    dict(name="Triund Trek",         location="McLeod Ganj",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=20, staff_idx=0, status=TrekStatus.COMPLETED, start_date=d("2026-07-10"), end_date=d("2026-07-12")),
    dict(name="Nag Tibba Trek",      location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=1, status=TrekStatus.COMPLETED, start_date=d("2026-07-20"), end_date=d("2026-07-22")),
    dict(name="Kheerganga Trek",     location="Parvati Valley",    difficulty=TrekDifficulty.MODERATE, duration=3,  slots=20, staff_idx=2, status=TrekStatus.COMPLETED, start_date=d("2026-08-05"), end_date=d("2026-08-08")),
    dict(name="Beas Kund Trek",      location="Manali",            difficulty=TrekDifficulty.MODERATE, duration=4,  slots=18, staff_idx=3, status=TrekStatus.COMPLETED, start_date=d("2026-08-15"), end_date=d("2026-08-19")),
    # ── CLOSED (ended but not marked complete) ────────────────────────────────
    dict(name="Prashar Lake Trek",   location="Himachal Pradesh",  difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=4, status=TrekStatus.CLOSED,    start_date=d("2026-09-10"), end_date=d("2026-09-12")),
    dict(name="Hampta Pass Trek",    location="Himachal Pradesh",  difficulty=TrekDifficulty.MODERATE, duration=5,  slots=20, staff_idx=5, status=TrekStatus.CLOSED,    start_date=d("2026-09-18"), end_date=d("2026-09-23")),
    # ── OPEN (upcoming, accepting bookings) ───────────────────────────────────
    dict(name="Brahmatal Trek",      location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=6,  slots=20, staff_idx=6, status=TrekStatus.OPEN,      start_date=d("2026-11-05"), end_date=d("2026-11-11")),
    dict(name="Kedarkantha Trek",    location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=25, staff_idx=7, status=TrekStatus.OPEN,      start_date=d("2026-11-10"), end_date=d("2026-11-15")),
    dict(name="Dayara Bugyal Trek",  location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=4,  slots=30, staff_idx=0, status=TrekStatus.OPEN,      start_date=d("2026-11-15"), end_date=d("2026-11-19")),
    dict(name="Sandakphu Trek",      location="West Bengal",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=1, status=TrekStatus.OPEN,      start_date=d("2026-11-20"), end_date=d("2026-11-27")),
    dict(name="Roopkund Trek",       location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=8,  slots=15, staff_idx=2, status=TrekStatus.OPEN,      start_date=d("2026-11-25"), end_date=d("2026-12-03")),
    dict(name="Tarsar Marsar Trek",  location="Kashmir",           difficulty=TrekDifficulty.MODERATE, duration=7,  slots=20, staff_idx=None, status=TrekStatus.OPEN,   start_date=d("2026-12-01"), end_date=d("2026-12-08")),
    dict(name="Pin Parvati Trek",    location="Himachal Pradesh",  difficulty=TrekDifficulty.HARD,     duration=10, slots=12, staff_idx=3, status=TrekStatus.OPEN,      start_date=d("2026-12-05"), end_date=d("2026-12-15")),
    # ── PENDING / APPROVED (admin pipeline) ───────────────────────────────────
    dict(name="Goechala Trek",       location="Sikkim",            difficulty=TrekDifficulty.HARD,     duration=11, slots=12, staff_idx=4, status=TrekStatus.APPROVED,  start_date=d("2026-12-10"), end_date=d("2026-12-21")),
    dict(name="Dzongri Trek",        location="Sikkim",            difficulty=TrekDifficulty.MODERATE, duration=6,  slots=18, staff_idx=None, status=TrekStatus.PENDING, start_date=d("2026-12-18"), end_date=d("2026-12-24")),
]

# (trekker_idx, trek_idx, booking_status, payment_status)
# Only book COMPLETED/CLOSED treks as COMPLETED, OPEN treks as BOOKED or CANCELLED
BOOKING_DATA = [
    # Trek 0 - Triund (COMPLETED) — 6 bookings
    (0,  0, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (1,  0, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (2,  0, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (3,  0, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (4,  0, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (5,  0, BookingStatus.COMPLETED, PaymentStatus.PAID),
    # Trek 1 - Nag Tibba (COMPLETED) — 5 bookings
    (6,  1, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (7,  1, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (8,  1, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (9,  1, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (10, 1, BookingStatus.COMPLETED, PaymentStatus.PAID),
    # Trek 2 - Kheerganga (COMPLETED) — 5 bookings
    (11, 2, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (12, 2, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (0,  2, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (1,  2, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (2,  2, BookingStatus.COMPLETED, PaymentStatus.PAID),
    # Trek 3 - Beas Kund (COMPLETED) — 4 bookings
    (3,  3, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (4,  3, BookingStatus.COMPLETED, PaymentStatus.PAID),
    (5,  3, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (6,  3, BookingStatus.COMPLETED, PaymentStatus.PAID),
    # Trek 4 - Prashar Lake (CLOSED) — 5 bookings
    (7,  4, BookingStatus.BOOKED, PaymentStatus.PAID),
    (8,  4, BookingStatus.BOOKED, PaymentStatus.PAID),
    (9,  4, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (10, 4, BookingStatus.BOOKED, PaymentStatus.PAID),
    (11, 4, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 5 - Hampta Pass (CLOSED) — 5 bookings
    (12, 5, BookingStatus.BOOKED, PaymentStatus.PAID),
    (13, 5, BookingStatus.BOOKED, PaymentStatus.PAID),
    (14, 5, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (15, 5, BookingStatus.BOOKED, PaymentStatus.PAID),
    (16, 5, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 6 - Brahmatal (OPEN) — 5 bookings
    (0,  6, BookingStatus.BOOKED, PaymentStatus.PAID),
    (3,  6, BookingStatus.BOOKED, PaymentStatus.PAID),
    (6,  6, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (9,  6, BookingStatus.BOOKED, PaymentStatus.PAID),
    (12, 6, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 7 - Kedarkantha (OPEN) — 6 bookings
    (1,  7, BookingStatus.BOOKED, PaymentStatus.PAID),
    (4,  7, BookingStatus.BOOKED, PaymentStatus.PAID),
    (7,  7, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (10, 7, BookingStatus.BOOKED, PaymentStatus.PAID),
    (13, 7, BookingStatus.BOOKED, PaymentStatus.PAID),
    (16, 7, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 8 - Dayara Bugyal (OPEN) — 5 bookings
    (2,  8, BookingStatus.BOOKED, PaymentStatus.PAID),
    (5,  8, BookingStatus.BOOKED, PaymentStatus.PAID),
    (8,  8, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (11, 8, BookingStatus.BOOKED, PaymentStatus.PAID),
    (17, 8, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 9 - Sandakphu (OPEN) — 4 bookings
    (14, 9, BookingStatus.BOOKED, PaymentStatus.PAID),
    (15, 9, BookingStatus.BOOKED, PaymentStatus.PAID),
    (18, 9, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (19, 9, BookingStatus.BOOKED, PaymentStatus.PAID),
    # Trek 10 - Roopkund (OPEN) — 4 bookings
    (3,  10, BookingStatus.BOOKED, PaymentStatus.PAID),
    (7,  10, BookingStatus.BOOKED, PaymentStatus.PAID),
    (11, 10, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (15, 10, BookingStatus.BOOKED, PaymentStatus.PAID),
    # Trek 11 - Tarsar Marsar (OPEN, no staff) — 3 bookings
    (1,  11, BookingStatus.BOOKED, PaymentStatus.PAID),
    (5,  11, BookingStatus.BOOKED, PaymentStatus.PAID),
    (9,  11, BookingStatus.BOOKED, PaymentStatus.PENDING),
    # Trek 12 - Pin Parvati (OPEN) — 3 bookings
    (16, 12, BookingStatus.BOOKED, PaymentStatus.PAID),
    (17, 12, BookingStatus.CANCELLED, PaymentStatus.REFUNDED),
    (18, 12, BookingStatus.BOOKED, PaymentStatus.PAID),
]


# ── seed function ─────────────────────────────────────────────────────────────

def seed():
    with app.app_context():

        # Safety check
        if User.query.count() > 0:
            print("Database is not empty. Drop app.db first and re-run.")
            return

        print("Seeding...")

        # Admin
        admin = User(
            name="Admin",
            email="admin@tma.com",
            password_hash=make_password("admin@123"),
            role=UserRole.ADMIN,
            status=UserStatus.ACTIVE,
        )
        db.session.add(admin)
        db.session.flush()
        print(f"  Created admin: {admin.email}")

        # Staff
        staff_users = []
        for i, s in enumerate(STAFF_DATA):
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
        for trekker_idx, trek_idx, b_status, p_status in BOOKING_DATA:
            booking = Booking(
                user_id=trekker_users[trekker_idx].id,
                trek_id=treks[trek_idx].id,
                booking_date=utcnow(),
                status=b_status,
                payment_status=p_status,
            )
            db.session.add(booking)
            count += 1
        print(f"  Created {count} bookings")

        db.session.commit()
        print("\nDone! Login credentials:")
        print("  Admin  : admin@tma.com      / admin@123")
        print("  Staff  : arjun.mehta@tma.com (and others) / staff@123")
        print("  Trekker: aarav.gupta@gmail.com (and others) / trekker@123")


if __name__ == "__main__":
    seed()