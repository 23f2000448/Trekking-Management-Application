"""
Demo seed script for Trekking Management Application
Run from the backend/ directory: python seed_demo.py

Prerequisites: run seed.py first

What this creates:
  - 10 Staff  (all with complete profiles, valid 10-digit contacts)
  - 50 Trekkers (all with complete profiles, valid 10-digit contacts)
  - 28 Treks spread across every month of 2026 (Jan–Dec)
  - ~280 Bookings with varied counts per trek (3–14) so popular treks
    differ meaningfully from conducted treks, and each month has a
    clear most-booked winner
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
    # 20 additional trekkers so we have enough unique users for large bookings
    dict(name="Siddharth Bose",      email="siddharth.bose@gmail.com",      contact="9900000031"),
    dict(name="Lara Fernandes",      email="lara.fernandes@gmail.com",      contact="9900000032"),
    dict(name="Dhruv Pillai",        email="dhruv.pillai@gmail.com",        contact="9900000033"),
    dict(name="Zara Hussain",        email="zara.hussain@gmail.com",        contact="9900000034"),
    dict(name="Arnav Chatterjee",    email="arnav.chatterjee@gmail.com",    contact="9900000035"),
    dict(name="Nandini Kulkarni",    email="nandini.kulkarni@gmail.com",    contact="9900000036"),
    dict(name="Parth Desai",         email="parth.desai@gmail.com",         contact="9900000037"),
    dict(name="Rhea Iyer",           email="rhea.iyer@gmail.com",           contact="9900000038"),
    dict(name="Shaurya Menon",       email="shaurya.menon@gmail.com",       contact="9900000039"),
    dict(name="Tanisha Ghosh",       email="tanisha.ghosh@gmail.com",       contact="9900000040"),
    dict(name="Vihaan Reddy",        email="vihaan.reddy@gmail.com",        contact="9900000041"),
    dict(name="Myra Singh",          email="myra.singh@gmail.com",          contact="9900000042"),
    dict(name="Reyansh Kumar",       email="reyansh.kumar@gmail.com",       contact="9900000043"),
    dict(name="Avni Saxena",         email="avni.saxena@gmail.com",         contact="9900000044"),
    dict(name="Krish Sharma",        email="krish.sharma@gmail.com",        contact="9900000045"),
    dict(name="Pari Verma",          email="pari.verma@gmail.com",          contact="9900000046"),
    dict(name="Aadhya Joshi",        email="aadhya.joshi@gmail.com",        contact="9900000047"),
    dict(name="Veer Kapoor",         email="veer.kapoor@gmail.com",         contact="9900000048"),
    dict(name="Saanvi Mehta",        email="saanvi.mehta@gmail.com",        contact="9900000049"),
    dict(name="Iaan Malhotra",       email="iaan.malhotra@gmail.com",       contact="9900000050"),
]

TREK_DATA = [
    # ── COMPLETED — January 2026 ──────────────────────────────────────────────
    # Trek 0 — easy, popular (most booked in Jan)
    dict(name="Chopta Chandrashila",   location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=3,  slots=20, staff_idx=0, status=TrekStatus.COMPLETED, start_date=d("2026-01-10"), end_date=d("2026-01-13")),
    # Trek 1 — hard, fewer takers
    dict(name="Kuari Pass Trek",        location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=18, staff_idx=1, status=TrekStatus.COMPLETED, start_date=d("2026-01-22"), end_date=d("2026-01-27")),

    # ── COMPLETED — February 2026 ─────────────────────────────────────────────
    # Trek 2 — moderate, most booked in Feb
    dict(name="Deoriatal Trek",         location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=2, status=TrekStatus.COMPLETED, start_date=d("2026-02-05"), end_date=d("2026-02-07")),
    # Trek 3 — hard, few bookings
    dict(name="Pindari Glacier Trek",   location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=3, status=TrekStatus.COMPLETED, start_date=d("2026-02-15"), end_date=d("2026-02-22")),

    # ── COMPLETED — March 2026 ────────────────────────────────────────────────
    # Trek 4 — heavy demand, most booked in Mar
    dict(name="Kedarkantha Trek",       location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=5,  slots=25, staff_idx=4, status=TrekStatus.COMPLETED, start_date=d("2026-03-10"), end_date=d("2026-03-15")),
    # Trek 5 — hard, niche
    dict(name="Sandakphu Trek",         location="West Bengal",       difficulty=TrekDifficulty.HARD,     duration=7,  slots=15, staff_idx=5, status=TrekStatus.COMPLETED, start_date=d("2026-03-20"), end_date=d("2026-03-27")),

    # ── COMPLETED — April 2026 ────────────────────────────────────────────────
    # Trek 6 — moderate, most booked in Apr
    dict(name="Bhrigu Lake Trek",       location="Himachal Pradesh",  difficulty=TrekDifficulty.MODERATE, duration=4,  slots=20, staff_idx=6, status=TrekStatus.COMPLETED, start_date=d("2026-04-07"), end_date=d("2026-04-11")),
    # Trek 7 — moderate, fewer
    dict(name="Hampta Pass Trek",       location="Himachal Pradesh",  difficulty=TrekDifficulty.MODERATE, duration=5,  slots=20, staff_idx=7, status=TrekStatus.COMPLETED, start_date=d("2026-04-18"), end_date=d("2026-04-23")),

    # ── COMPLETED — May 2026 ──────────────────────────────────────────────────
    # Trek 8 — easy, most booked in May (peak summer)
    dict(name="Triund Trek",            location="McLeod Ganj",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=8, status=TrekStatus.COMPLETED, start_date=d("2026-05-05"), end_date=d("2026-05-07")),
    # Trek 9 — hard, low bookings
    dict(name="Rupin Pass Trek",        location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=8,  slots=15, staff_idx=9, status=TrekStatus.COMPLETED, start_date=d("2026-05-15"), end_date=d("2026-05-23")),

    # ── COMPLETED — June 2026 ─────────────────────────────────────────────────
    # Trek 10 — moderate, most booked in Jun
    dict(name="Kheerganga Trek",        location="Parvati Valley",    difficulty=TrekDifficulty.MODERATE, duration=3,  slots=20, staff_idx=0, status=TrekStatus.COMPLETED, start_date=d("2026-06-08"), end_date=d("2026-06-11")),
    # Trek 11 — easy, fewer
    dict(name="Nag Tibba Trek",         location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=1, status=TrekStatus.COMPLETED, start_date=d("2026-06-21"), end_date=d("2026-06-23")),

    # ── COMPLETED — July 2026 ─────────────────────────────────────────────────
    # Trek 12 — moderate, low bookings
    dict(name="Beas Kund Trek",         location="Manali",            difficulty=TrekDifficulty.MODERATE, duration=4,  slots=18, staff_idx=2, status=TrekStatus.COMPLETED, start_date=d("2026-07-10"), end_date=d("2026-07-14")),
    # Trek 13 — most booked in Jul (famous trek)
    dict(name="Valley of Flowers Trek", location="Uttarakhand",       difficulty=TrekDifficulty.MODERATE, duration=6,  slots=20, staff_idx=3, status=TrekStatus.COMPLETED, start_date=d("2026-07-22"), end_date=d("2026-07-28")),

    # ── COMPLETED — August 2026 ───────────────────────────────────────────────
    # Trek 14 — most booked in Aug
    dict(name="Tarsar Marsar Trek",     location="Kashmir",           difficulty=TrekDifficulty.MODERATE, duration=7,  slots=18, staff_idx=4, status=TrekStatus.COMPLETED, start_date=d("2026-08-05"), end_date=d("2026-08-12")),
    # Trek 15 — easy, low bookings
    dict(name="Kasol Kheerganga",       location="Himachal Pradesh",  difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=5, status=TrekStatus.COMPLETED, start_date=d("2026-08-20"), end_date=d("2026-08-22")),

    # ── COMPLETED — September 2026 ────────────────────────────────────────────
    # Trek 16 — easy, modest bookings
    dict(name="Prashar Lake Trek",      location="Himachal Pradesh",  difficulty=TrekDifficulty.EASY,     duration=2,  slots=25, staff_idx=6, status=TrekStatus.COMPLETED, start_date=d("2026-09-08"), end_date=d("2026-09-10")),
    # Trek 17 — hard, most booked in Sep (iconic)
    dict(name="Roopkund Trek",          location="Uttarakhand",       difficulty=TrekDifficulty.HARD,     duration=8,  slots=15, staff_idx=7, status=TrekStatus.COMPLETED, start_date=d("2026-09-18"), end_date=d("2026-09-26")),

    # ── COMPLETED — October 2026 ──────────────────────────────────────────────
    # Trek 18 — easy, most booked in Oct
    dict(name="Dayara Bugyal Trek",     location="Uttarakhand",       difficulty=TrekDifficulty.EASY,     duration=4,  slots=30, staff_idx=8, status=TrekStatus.COMPLETED, start_date=d("2026-10-08"), end_date=d("2026-10-12")),
    # Trek 19 — moderate, fewer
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
#
# Design goals:
#   - Each trek gets a different booking count (3–14) so the "most booked" rankings
#     are meaningful and vary by month
#   - Within each month the two treks have noticeably different counts so there's
#     a clear winner
#   - Cancelled bookings are mixed in naturally (~1 per trek) but do not affect
#     the active count enough to change the ranking
#   - Trekker indices are spread across all 50 trekkers so unique-participant
#     counts are realistic
#
# Booking counts per trek (non-cancelled / cancelled):
#   Jan : Trek 0 (Chopta Chandrashila)   13 booked + 1 cancelled = 14 total  ← winner
#         Trek 1 (Kuari Pass)             4 booked + 1 cancelled =  5 total
#   Feb : Trek 2 (Deoriatal)             11 booked + 1 cancelled = 12 total  ← winner
#         Trek 3 (Pindari Glacier)        3 booked + 1 cancelled =  4 total
#   Mar : Trek 4 (Kedarkantha)           12 booked + 2 cancelled = 14 total  ← winner
#         Trek 5 (Sandakphu)              4 booked + 1 cancelled =  5 total
#   Apr : Trek 6 (Bhrigu Lake)           10 booked + 1 cancelled = 11 total  ← winner
#         Trek 7 (Hampta Pass)            5 booked + 1 cancelled =  6 total
#   May : Trek 8 (Triund)               13 booked + 1 cancelled = 14 total  ← winner
#         Trek 9 (Rupin Pass)             3 booked + 1 cancelled =  4 total
#   Jun : Trek 10 (Kheerganga)           9 booked + 1 cancelled = 10 total  ← winner
#         Trek 11 (Nag Tibba)            4 booked + 1 cancelled =  5 total
#   Jul : Trek 12 (Beas Kund)            4 booked + 1 cancelled =  5 total
#         Trek 13 (Valley of Flowers)   11 booked + 1 cancelled = 12 total  ← winner
#   Aug : Trek 14 (Tarsar Marsar)       12 booked + 1 cancelled = 13 total  ← winner
#         Trek 15 (Kasol Kheerganga)     3 booked + 1 cancelled =  4 total
#   Sep : Trek 16 (Prashar Lake)         5 booked + 1 cancelled =  6 total
#         Trek 17 (Roopkund)            11 booked + 1 cancelled = 12 total  ← winner
#   Oct : Trek 18 (Dayara Bugyal)       13 booked + 1 cancelled = 14 total  ← winner
#         Trek 19 (Har Ki Dun)           6 booked + 1 cancelled =  7 total
#   Nov : Trek 20 (Kedarkantha Autumn)  10 booked + 1 cancelled = 11 total  ← winner
#         Trek 21 (Nag Tibba Autumn)     5 booked + 1 cancelled =  6 total
#         Trek 22 (Brahmatal)            7 booked + 1 cancelled =  8 total
#         Trek 23 (Sandakphu Winter)     4 booked + 0 cancelled =  4 total
#   Dec : Trek 24 (Chopta Winter)        8 booked + 1 cancelled =  9 total  ← winner
#         Trek 25 (Goechala)             4 booked + 1 cancelled =  5 total
#         Trek 26 (Dzongri)              3 booked + 0 cancelled =  3 total
#         Trek 27 (Pin Parvati)          2 booked + 0 cancelled =  2 total

BOOKING_DATA = [
    # ── Trek 0 — Chopta Chandrashila (COMPLETED, Jan 10) — 13 booked + 1 cancelled ──
    ( 0,  0, BookingStatus.COMPLETED, 32),
    ( 1,  0, BookingStatus.COMPLETED, 29),
    ( 2,  0, BookingStatus.COMPLETED, 27),
    ( 3,  0, BookingStatus.COMPLETED, 25),
    ( 4,  0, BookingStatus.COMPLETED, 22),
    ( 5,  0, BookingStatus.COMPLETED, 20),
    ( 6,  0, BookingStatus.COMPLETED, 18),
    ( 7,  0, BookingStatus.COMPLETED, 16),
    ( 8,  0, BookingStatus.COMPLETED, 14),
    ( 9,  0, BookingStatus.COMPLETED, 13),
    (10,  0, BookingStatus.COMPLETED, 11),
    (11,  0, BookingStatus.COMPLETED,  9),
    (12,  0, BookingStatus.COMPLETED,  7),
    (13,  0, BookingStatus.CANCELLED, 15),  # cancelled

    # ── Trek 1 — Kuari Pass (COMPLETED, Jan 22) — 4 booked + 1 cancelled ──
    (20,  1, BookingStatus.COMPLETED, 28),
    (21,  1, BookingStatus.COMPLETED, 22),
    (22,  1, BookingStatus.COMPLETED, 17),
    (23,  1, BookingStatus.COMPLETED, 14),
    (24,  1, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 2 — Deoriatal (COMPLETED, Feb 5) — 11 booked + 1 cancelled ──
    (14,  2, BookingStatus.COMPLETED, 30),
    (15,  2, BookingStatus.COMPLETED, 27),
    (16,  2, BookingStatus.COMPLETED, 24),
    (17,  2, BookingStatus.COMPLETED, 21),
    (18,  2, BookingStatus.COMPLETED, 19),
    (19,  2, BookingStatus.COMPLETED, 17),
    (25,  2, BookingStatus.COMPLETED, 15),
    (26,  2, BookingStatus.COMPLETED, 13),
    (27,  2, BookingStatus.COMPLETED, 11),
    (28,  2, BookingStatus.COMPLETED,  9),
    (29,  2, BookingStatus.COMPLETED,  7),
    (30,  2, BookingStatus.CANCELLED, 18),  # cancelled

    # ── Trek 3 — Pindari Glacier (COMPLETED, Feb 15) — 3 booked + 1 cancelled ──
    (31,  3, BookingStatus.COMPLETED, 30),
    (32,  3, BookingStatus.COMPLETED, 24),
    (33,  3, BookingStatus.COMPLETED, 18),
    (34,  3, BookingStatus.CANCELLED, 22),  # cancelled

    # ── Trek 4 — Kedarkantha (COMPLETED, Mar 10) — 12 booked + 2 cancelled ──
    ( 0,  4, BookingStatus.COMPLETED, 35),
    ( 2,  4, BookingStatus.COMPLETED, 32),
    ( 4,  4, BookingStatus.COMPLETED, 28),
    ( 6,  4, BookingStatus.COMPLETED, 25),
    ( 8,  4, BookingStatus.COMPLETED, 22),
    (10,  4, BookingStatus.COMPLETED, 19),
    (12,  4, BookingStatus.COMPLETED, 17),
    (14,  4, BookingStatus.COMPLETED, 15),
    (16,  4, BookingStatus.COMPLETED, 13),
    (18,  4, BookingStatus.COMPLETED, 11),
    (20,  4, BookingStatus.COMPLETED,  9),
    (22,  4, BookingStatus.COMPLETED,  7),
    ( 1,  4, BookingStatus.CANCELLED, 30),  # cancelled
    ( 3,  4, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 5 — Sandakphu (COMPLETED, Mar 20) — 4 booked + 1 cancelled ──
    (35,  5, BookingStatus.COMPLETED, 28),
    (36,  5, BookingStatus.COMPLETED, 22),
    (37,  5, BookingStatus.COMPLETED, 17),
    (38,  5, BookingStatus.COMPLETED, 14),
    (39,  5, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 6 — Bhrigu Lake (COMPLETED, Apr 7) — 10 booked + 1 cancelled ──
    ( 5,  6, BookingStatus.COMPLETED, 30),
    ( 7,  6, BookingStatus.COMPLETED, 27),
    ( 9,  6, BookingStatus.COMPLETED, 24),
    (11,  6, BookingStatus.COMPLETED, 21),
    (13,  6, BookingStatus.COMPLETED, 18),
    (15,  6, BookingStatus.COMPLETED, 16),
    (17,  6, BookingStatus.COMPLETED, 14),
    (19,  6, BookingStatus.COMPLETED, 12),
    (21,  6, BookingStatus.COMPLETED, 10),
    (23,  6, BookingStatus.COMPLETED,  8),
    (25,  6, BookingStatus.CANCELLED, 22),  # cancelled

    # ── Trek 7 — Hampta Pass (COMPLETED, Apr 18) — 5 booked + 1 cancelled ──
    (40,  7, BookingStatus.COMPLETED, 28),
    (41,  7, BookingStatus.COMPLETED, 23),
    (42,  7, BookingStatus.COMPLETED, 18),
    (43,  7, BookingStatus.COMPLETED, 14),
    (44,  7, BookingStatus.COMPLETED, 10),
    (45,  7, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 8 — Triund (COMPLETED, May 5) — 13 booked + 1 cancelled ──
    ( 1,  8, BookingStatus.COMPLETED, 28),
    ( 3,  8, BookingStatus.COMPLETED, 25),
    ( 5,  8, BookingStatus.COMPLETED, 22),
    ( 7,  8, BookingStatus.COMPLETED, 20),
    ( 9,  8, BookingStatus.COMPLETED, 18),
    (11,  8, BookingStatus.COMPLETED, 16),
    (13,  8, BookingStatus.COMPLETED, 14),
    (15,  8, BookingStatus.COMPLETED, 12),
    (17,  8, BookingStatus.COMPLETED, 10),
    (19,  8, BookingStatus.COMPLETED,  9),
    (21,  8, BookingStatus.COMPLETED,  8),
    (23,  8, BookingStatus.COMPLETED,  7),
    (25,  8, BookingStatus.COMPLETED,  6),
    (27,  8, BookingStatus.CANCELLED, 15),  # cancelled

    # ── Trek 9 — Rupin Pass (COMPLETED, May 15) — 3 booked + 1 cancelled ──
    (46,  9, BookingStatus.COMPLETED, 30),
    (47,  9, BookingStatus.COMPLETED, 24),
    (48,  9, BookingStatus.COMPLETED, 18),
    (49,  9, BookingStatus.CANCELLED, 22),  # cancelled

    # ── Trek 10 — Kheerganga (COMPLETED, Jun 8) — 9 booked + 1 cancelled ──
    ( 0, 10, BookingStatus.COMPLETED, 32),
    ( 4, 10, BookingStatus.COMPLETED, 28),
    ( 8, 10, BookingStatus.COMPLETED, 24),
    (12, 10, BookingStatus.COMPLETED, 20),
    (16, 10, BookingStatus.COMPLETED, 17),
    (20, 10, BookingStatus.COMPLETED, 14),
    (24, 10, BookingStatus.COMPLETED, 11),
    (28, 10, BookingStatus.COMPLETED,  9),
    (32, 10, BookingStatus.COMPLETED,  7),
    (36, 10, BookingStatus.CANCELLED, 18),  # cancelled

    # ── Trek 11 — Nag Tibba (COMPLETED, Jun 21) — 4 booked + 1 cancelled ──
    (40, 11, BookingStatus.COMPLETED, 20),
    (42, 11, BookingStatus.COMPLETED, 16),
    (44, 11, BookingStatus.COMPLETED, 12),
    (46, 11, BookingStatus.COMPLETED,  9),
    (48, 11, BookingStatus.CANCELLED, 14),  # cancelled

    # ── Trek 12 — Beas Kund (COMPLETED, Jul 10) — 4 booked + 1 cancelled ──
    ( 2, 12, BookingStatus.COMPLETED, 28),
    ( 6, 12, BookingStatus.COMPLETED, 22),
    (10, 12, BookingStatus.COMPLETED, 17),
    (14, 12, BookingStatus.COMPLETED, 13),
    (18, 12, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 13 — Valley of Flowers (COMPLETED, Jul 22) — 11 booked + 1 cancelled ──
    ( 1, 13, BookingStatus.COMPLETED, 35),
    ( 3, 13, BookingStatus.COMPLETED, 31),
    ( 5, 13, BookingStatus.COMPLETED, 28),
    ( 7, 13, BookingStatus.COMPLETED, 25),
    ( 9, 13, BookingStatus.COMPLETED, 22),
    (11, 13, BookingStatus.COMPLETED, 19),
    (13, 13, BookingStatus.COMPLETED, 16),
    (15, 13, BookingStatus.COMPLETED, 13),
    (17, 13, BookingStatus.COMPLETED, 10),
    (19, 13, BookingStatus.COMPLETED,  8),
    (21, 13, BookingStatus.COMPLETED,  6),
    (23, 13, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 14 — Tarsar Marsar (COMPLETED, Aug 5) — 12 booked + 1 cancelled ──
    (22, 14, BookingStatus.COMPLETED, 35),
    (24, 14, BookingStatus.COMPLETED, 32),
    (26, 14, BookingStatus.COMPLETED, 29),
    (28, 14, BookingStatus.COMPLETED, 26),
    (30, 14, BookingStatus.COMPLETED, 23),
    (32, 14, BookingStatus.COMPLETED, 20),
    (34, 14, BookingStatus.COMPLETED, 17),
    (36, 14, BookingStatus.COMPLETED, 14),
    (38, 14, BookingStatus.COMPLETED, 11),
    (40, 14, BookingStatus.COMPLETED,  9),
    (42, 14, BookingStatus.COMPLETED,  7),
    (44, 14, BookingStatus.COMPLETED,  5),
    (46, 14, BookingStatus.CANCELLED, 22),  # cancelled

    # ── Trek 15 — Kasol Kheerganga (COMPLETED, Aug 20) — 3 booked + 1 cancelled ──
    (47, 15, BookingStatus.COMPLETED, 20),
    (48, 15, BookingStatus.COMPLETED, 15),
    (49, 15, BookingStatus.COMPLETED, 10),
    ( 0, 15, BookingStatus.CANCELLED, 18),  # cancelled

    # ── Trek 16 — Prashar Lake (COMPLETED, Sep 8) — 5 booked + 1 cancelled ──
    ( 2, 16, BookingStatus.COMPLETED, 28),
    ( 6, 16, BookingStatus.COMPLETED, 24),
    (10, 16, BookingStatus.COMPLETED, 20),
    (14, 16, BookingStatus.COMPLETED, 16),
    (18, 16, BookingStatus.COMPLETED, 12),
    (22, 16, BookingStatus.CANCELLED, 18),  # cancelled

    # ── Trek 17 — Roopkund (COMPLETED, Sep 18) — 11 booked + 1 cancelled ──
    ( 4, 17, BookingStatus.COMPLETED, 38),
    ( 8, 17, BookingStatus.COMPLETED, 34),
    (12, 17, BookingStatus.COMPLETED, 30),
    (16, 17, BookingStatus.COMPLETED, 26),
    (20, 17, BookingStatus.COMPLETED, 22),
    (24, 17, BookingStatus.COMPLETED, 19),
    (28, 17, BookingStatus.COMPLETED, 16),
    (32, 17, BookingStatus.COMPLETED, 13),
    (36, 17, BookingStatus.COMPLETED, 10),
    (40, 17, BookingStatus.COMPLETED,  8),
    (44, 17, BookingStatus.COMPLETED,  6),
    (48, 17, BookingStatus.CANCELLED, 25),  # cancelled

    # ── Trek 18 — Dayara Bugyal (COMPLETED, Oct 8) — 13 booked + 1 cancelled ──
    ( 1, 18, BookingStatus.COMPLETED, 35),
    ( 3, 18, BookingStatus.COMPLETED, 32),
    ( 5, 18, BookingStatus.COMPLETED, 29),
    ( 7, 18, BookingStatus.COMPLETED, 26),
    ( 9, 18, BookingStatus.COMPLETED, 23),
    (11, 18, BookingStatus.COMPLETED, 20),
    (13, 18, BookingStatus.COMPLETED, 17),
    (15, 18, BookingStatus.COMPLETED, 14),
    (17, 18, BookingStatus.COMPLETED, 11),
    (19, 18, BookingStatus.COMPLETED,  9),
    (21, 18, BookingStatus.COMPLETED,  7),
    (23, 18, BookingStatus.COMPLETED,  5),
    (25, 18, BookingStatus.COMPLETED,  4),
    (27, 18, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 19 — Har Ki Dun (COMPLETED, Oct 20) — 6 booked + 1 cancelled ──
    (29, 19, BookingStatus.COMPLETED, 30),
    (31, 19, BookingStatus.COMPLETED, 26),
    (33, 19, BookingStatus.COMPLETED, 22),
    (35, 19, BookingStatus.COMPLETED, 18),
    (37, 19, BookingStatus.COMPLETED, 14),
    (39, 19, BookingStatus.COMPLETED, 10),
    (41, 19, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 20 — Kedarkantha Autumn (CLOSED, Nov 1) — 10 booked + 1 cancelled ──
    ( 0, 20, BookingStatus.BOOKED, 35),
    ( 2, 20, BookingStatus.BOOKED, 31),
    ( 4, 20, BookingStatus.BOOKED, 27),
    ( 6, 20, BookingStatus.BOOKED, 23),
    ( 8, 20, BookingStatus.BOOKED, 20),
    (10, 20, BookingStatus.BOOKED, 17),
    (12, 20, BookingStatus.BOOKED, 14),
    (14, 20, BookingStatus.BOOKED, 11),
    (16, 20, BookingStatus.BOOKED,  9),
    (18, 20, BookingStatus.BOOKED,  7),
    (20, 20, BookingStatus.CANCELLED, 22),  # cancelled

    # ── Trek 21 — Nag Tibba Autumn (CLOSED, Nov 8) — 5 booked + 1 cancelled ──
    (22, 21, BookingStatus.BOOKED, 28),
    (24, 21, BookingStatus.BOOKED, 23),
    (26, 21, BookingStatus.BOOKED, 18),
    (28, 21, BookingStatus.BOOKED, 14),
    (30, 21, BookingStatus.BOOKED, 10),
    (32, 21, BookingStatus.CANCELLED, 20),  # cancelled

    # ── Trek 22 — Brahmatal (OPEN, Nov 22) — 7 booked + 1 cancelled ──
    ( 1, 22, BookingStatus.BOOKED, 20),
    ( 3, 22, BookingStatus.BOOKED, 17),
    ( 5, 22, BookingStatus.BOOKED, 14),
    ( 7, 22, BookingStatus.BOOKED, 11),
    ( 9, 22, BookingStatus.BOOKED,  9),
    (11, 22, BookingStatus.BOOKED,  7),
    (13, 22, BookingStatus.BOOKED,  5),
    (15, 22, BookingStatus.CANCELLED, 12),  # cancelled

    # ── Trek 23 — Sandakphu Winter (OPEN, Nov 28) — 4 booked ──
    (34, 23, BookingStatus.BOOKED, 18),
    (36, 23, BookingStatus.BOOKED, 14),
    (38, 23, BookingStatus.BOOKED, 10),
    (40, 23, BookingStatus.BOOKED,  7),

    # ── Trek 24 — Chopta Winter (OPEN, Dec 5) — 8 booked + 1 cancelled ──
    (17, 24, BookingStatus.BOOKED, 24),
    (19, 24, BookingStatus.BOOKED, 21),
    (21, 24, BookingStatus.BOOKED, 18),
    (23, 24, BookingStatus.BOOKED, 15),
    (25, 24, BookingStatus.BOOKED, 12),
    (27, 24, BookingStatus.BOOKED,  9),
    (29, 24, BookingStatus.BOOKED,  7),
    (31, 24, BookingStatus.BOOKED,  5),
    (33, 24, BookingStatus.CANCELLED, 16),  # cancelled

    # ── Trek 25 — Goechala (OPEN, Dec 12) — 4 booked + 1 cancelled ──
    (42, 25, BookingStatus.BOOKED, 22),
    (44, 25, BookingStatus.BOOKED, 17),
    (46, 25, BookingStatus.BOOKED, 12),
    (48, 25, BookingStatus.BOOKED,  8),
    (49, 25, BookingStatus.CANCELLED, 15),  # cancelled

    # ── Trek 26 — Dzongri (PENDING, Dec 20) — 3 booked ──
    (43, 26, BookingStatus.BOOKED, 30),
    (45, 26, BookingStatus.BOOKED, 25),
    (47, 26, BookingStatus.BOOKED, 20),

    # ── Trek 27 — Pin Parvati (PENDING, Dec 25) — 2 booked ──
    (35, 27, BookingStatus.BOOKED, 35),
    (37, 27, BookingStatus.BOOKED, 28),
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