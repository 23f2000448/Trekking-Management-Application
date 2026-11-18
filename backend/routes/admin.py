# Standard library imports
import csv
import io
import json
from datetime import date

# Third-party imports
from flask import Blueprint, jsonify, make_response, request
from flask_jwt_extended import get_jwt_identity
from sqlalchemy import func, or_
from werkzeug.security import generate_password_hash

# Local application imports
from cache import cache
from models import (
    db,
    Trek,
    Trekker,
    Staff,
    Booking,
    User,
    TrekDifficulty,
    TrekStatus,
    UserRole,
    UserStatus,
    BookingStatus,
)
from utils.decorators import admin_required

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


def get_dashboard_stats():
    cached = cache.get("admin_dashboard_stats")
    if cached:
        return json.loads(cached)

    result = {
        "total_users": User.query.count(),
        "total_treks": Trek.query.count(),
        "total_trekkers": Trekker.query.count(),
        "total_staff": Staff.query.count(),
        "total_bookings": Booking.query.count(),
    }

    cache.setex("admin_dashboard_stats", 300, json.dumps(result))
    return result

def get_trek_stats():
    counts = (
        db.session.query(
            Trek.difficulty,
            func.count(Trek.id)
        )
        .group_by(Trek.difficulty)
        .all()
    )

    result = {
        difficulty.value: count
        for difficulty, count in counts
    }

    return {
        "easy": result.get("easy", 0),
        "moderate": result.get("moderate", 0),
        "hard": result.get("hard", 0),
    }

def get_booking_stats():
    counts = (
        db.session.query(
            Booking.status,
            func.count(Booking.id)
        )
        .group_by(Booking.status)
        .all()
    )

    result = {
        status.value: count
        for status, count in counts
    }

    return {
        "total_bookings": sum(result.values()),
        "booked": result.get("booked", 0),
        "cancelled": result.get("cancelled", 0),
        "completed": result.get("completed", 0),
    }

def get_popular_treks():
    counts = (
        db.session.query(
            Trek.id,
            Trek.name,
            func.count(Booking.id)
        )
        .join(Booking, Booking.trek_id == Trek.id)
        .group_by(Trek.id, Trek.name)
        .order_by(func.count(Booking.id).desc())
        .all()
    )

    result = [
        {
            "trek_id": trek_id,
            "trek_name": trek_name,
            "bookings": booking_count,
        }
        for trek_id, trek_name, booking_count in counts
    ]

    return result

def get_trekking_history():
    records = (
        db.session.query(
            Booking.id,
            User.id,
            User.name,
            Trek.id,
            Trek.name,
            Trek.location,
            Trek.start_date,
            Trek.end_date,
            Booking.status,
            Trek.status,
        )
        .join(User, Booking.user_id == User.id)
        .join(Trek, Booking.trek_id == Trek.id)
        .order_by(Trek.start_date.desc(), Booking.booking_date.desc())
        .all()
    )

    result = [
        {
            "booking_id": booking_id,
            "user_id": user_id,
            "user_name": user_name,
            "trek_id": trek_id,
            "trek_name": trek_name,
            "location": location,
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat(),
            "booking_status": booking_status.value,
            "trek_status": trek_status.value,
        }
        for (
            booking_id,
            user_id,
            user_name,
            trek_id,
            trek_name,
            location,
            start_date,
            end_date,
            booking_status,
            trek_status,
        ) in records
    ]

    return result

@admin_bp.route("/dashboard")
@admin_required
def dashboard():
    return jsonify(get_dashboard_stats()), 200


@admin_bp.route("/treks", methods=["GET"])
@admin_required
def manage_treks():

    search = request.args.get("search", "").strip()

    if not search:
        treks = Trek.query.all()
    else:
        conditions = [
            Trek.name.ilike(f"%{search}%"),
            Trek.location.ilike(f"%{search}%")
        ]

        if search.isdigit():
            conditions.append(Trek.id == int(search))

        treks = Trek.query.filter(or_(*conditions)).all()

    result = []

    for trek in treks:
        result.append({
            "id": trek.id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty.value,
            "status": trek.status.value,
            "slots": trek.slots,
        })

    return jsonify(result), 200


@admin_bp.route("/treks/<int:id>", methods=["GET"])
@admin_required
def get_trek(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    return jsonify({
        "id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "staff_id": trek.staff_id,
        "staff_name": trek.staff.user.name if trek.staff else None,
        "status": trek.status.value,
        "duration": trek.duration,
        "slots": trek.slots,
        "startDate": trek.start_date.isoformat(),
        "endDate": trek.end_date.isoformat(),
    }), 200


@admin_bp.route("/treks", methods=["POST"])
@admin_required
def create_treks():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    name = (data.get("name") or "").strip()
    location = (data.get("location") or "").strip()
    staff_id = (data.get("staff_id"))
    difficulty_raw = (data.get("difficulty") or "").strip()
    duration_raw = data.get("duration")
    slots_raw = data.get("slots")
    start_date_raw = data.get("startDate")
    end_date_raw = data.get("endDate")

    if not name or not location or not difficulty_raw:
        return jsonify({"error": "Name, location, and difficulty are required."}), 400

    if slots_raw is None or duration_raw is None:
        return jsonify({"error": "Slots and duration are required."}), 400

    if not start_date_raw or not end_date_raw:
        return jsonify({"error": "Start date and end date are required."}), 400

    try:
        slots = int(slots_raw)
        duration = int(duration_raw)
        if duration < 1 or duration > 30:
            return jsonify({"error": "Duration must be between 1 and 30 days."}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Slots and duration must be integers."}), 400

    try:
        start_date = date.fromisoformat(start_date_raw)
        end_date = date.fromisoformat(end_date_raw)
    except (ValueError, TypeError):
        return jsonify({"error": "Dates must be in YYYY-MM-DD format."}), 400

    if end_date <= start_date:
        return jsonify({"error": "End date must be after start date."}), 400

    if duration != (end_date - start_date).days:
        return jsonify({"error": "Duration must equal the number of days between start and end date."}), 400

    try:
        difficulty = TrekDifficulty(difficulty_raw)
    except ValueError:
        return jsonify({"error": f"Invalid difficulty. Choose from: {[d.value for d in TrekDifficulty]}"}), 400

    trek = Trek(
        name=name,
        location=location,
        staff_id=staff_id,
        difficulty=difficulty,
        duration=duration,
        slots=slots,
        start_date=start_date,
        end_date=end_date,
    )

    db.session.add(trek)
    db.session.commit()

    return jsonify({"message": "Trek created successfully."}), 201


@admin_bp.route("/treks/<int:id>", methods=["PUT"])
@admin_required
def update_trek(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    if trek.status == TrekStatus.COMPLETED:
        return jsonify({"error": "Completed treks cannot be edited."}), 400

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    try:
        new_slots = int(data.get("slots", trek.slots))
        booked_count = Booking.query.filter_by(trek_id=trek.id, status=BookingStatus.BOOKED).count()
        
        if new_slots < booked_count:
            return jsonify({"error": f"Slots cannot be less than current bookings ({booked_count})."}), 400

        if data.get("startDate"):
            trek.start_date = date.fromisoformat(data["startDate"])

        if data.get("endDate"):
            trek.end_date = date.fromisoformat(data["endDate"])

        if trek.end_date <= trek.start_date:
            return jsonify({"error": "End date must be after start date."}), 400

        duration = data.get("duration", trek.duration)
        if duration != (trek.end_date - trek.start_date).days:
            return jsonify({"error": "Duration must equal the number of days between start and end date."}), 400

        if data.get("status"):
            new_status = TrekStatus(data["status"])
            
            if new_status == TrekStatus.COMPLETED and trek.end_date > date.today():
                return jsonify({"error": "Trek cannot be marked as completed before its end date."}), 400

            trek.status = new_status

        if data.get("difficulty"):
            trek.difficulty = TrekDifficulty(data["difficulty"])

        trek.name = data.get("name", trek.name)
        trek.location = data.get("location", trek.location)
        trek.staff_id = data.get("staff_id", trek.staff_id)
        trek.duration = duration
        trek.slots = new_slots

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid date, status, difficulty, or slots."}), 400

    cache.delete("open_treks")
    db.session.commit()

    return jsonify({"message": "Trek updated successfully"}), 200


@admin_bp.route("/treks/<int:id>", methods=["DELETE"])
@admin_required
def delete_treks(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    Booking.query.filter_by(trek_id=id).delete()
    db.session.delete(trek)
    db.session.commit()
    return jsonify({"message": "Trek deleted successfully"}), 200


@admin_bp.route("/staff", methods=["GET"])
@admin_required
def get_staff():

    search = request.args.get("search", "").strip()

    if not search:
        staff_members = Staff.query.all()
    else:
        conditions = [
            User.name.ilike(f"%{search}%")
        ]

        if search.isdigit():
            conditions.append(Staff.id == int(search))

        staff_members = (
            Staff.query.join(User)
            .filter(or_(*conditions))
            .all()
        )

    staff_data = [
        {
            "id": staff.id,
            "name": staff.user.name,
            "email": staff.user.email,
            "experience": staff.experience,
            "specialization": staff.specialization,
            "contact": staff.contact,
            "status": staff.user.status.value,
        }
        for staff in staff_members
    ]

    return jsonify(staff_data), 200


@admin_bp.route("/staff/dropdown", methods=["GET"])
@admin_required
def get_staff_dropdown():
    staff_members = (
        db.session.query(Staff.id, User.name)
        .join(Staff.user)
        .all()
    )

    staff_data = [
        {
            "id": staff.id,
            "name": staff.name,
        }
        for staff in staff_members
    ]

    return jsonify(staff_data), 200


@admin_bp.route("/staff/<int:id>", methods=["GET"])
@admin_required
def get_staff_detail(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404
    
    return jsonify({
        "id": staff.id,
        "name": staff.user.name,
        "email": staff.user.email,
        "experience": staff.experience or "",
        "specialization": staff.specialization or "",
        "contact": staff.contact,
    }), 200


@admin_bp.route("/staff", methods=["POST"])
@admin_required
def add_staff():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    experience = (data.get("experience") or "").strip()
    specialization = (data.get("specialization") or "").strip()
    contact = (data.get("contact") or "").strip()

    if not name or not email or not password:
        return jsonify({"error": "Name, email, and password are required."}), 400

    if contact and not contact.isdigit():
        return jsonify({"error": "Contact must contain only digits."}), 400
    if contact and len(contact) != 10:
        return jsonify({"error": "Contact must be exactly 10 digits."}), 400

    existing = User.query.filter_by(email=email).first()
    if existing:
        return jsonify({"error": "A user with this email already exists."}), 409

    user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash(password),
        role=UserRole("staff"),
    )

    db.session.add(user)
    db.session.flush()

    staff = Staff(
        user_id=user.id,
        contact=contact,
        experience=experience,
        specialization=specialization,
    )

    db.session.add(staff)
    db.session.commit()

    return jsonify({"message": "Staff added successfully."}), 201


@admin_bp.route("/staff/<int:id>", methods=["PUT"])
@admin_required
def update_staff(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    staff.user.name = data.get("name", staff.user.name)
    if "email" in data:
        new_email = (data["email"] or "").strip().lower()

        if new_email != staff.user.email:
            existing_user = User.query.filter_by(email=new_email).first()

            if existing_user:
                return jsonify({
                    "error": "A user with this email already exists."
                }), 409
        
        staff.user.email = new_email

    staff.experience = data.get("experience", staff.experience)
    staff.specialization = data.get(
        "specialization",
        staff.specialization
    )
    contact = data.get("contact")

    if contact and not contact.isdigit():
        return jsonify({"error": "Contact must contain only digits."}), 400
    if contact and len(contact) != 10:
        return jsonify({"error": "Contact must be exactly 10 digits."}), 400

    staff.contact = contact if contact else staff.contact

    if data.get("password"):
        staff.user.password_hash = generate_password_hash(data["password"])

    db.session.commit()

    return jsonify({
        "message": "Staff updated successfully"
    }), 200

@admin_bp.route("/staff/<int:id>", methods=["DELETE"])
@admin_required
def delete_staff(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    user = staff.user
    db.session.delete(staff)
    db.session.flush()
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "Staff deleted successfully"}), 200


@admin_bp.route("/trekkers", methods=["GET"])
@admin_required
def get_trekker():

    search = request.args.get("search", "").strip()

    if not search:
        trekkers = Trekker.query.all()
    else:
        conditions = [
            User.name.ilike(f"%{search}%")
        ]

        if search.isdigit():
            conditions.append(Trekker.id == int(search))

        trekkers = (
            Trekker.query.join(User)
            .filter(or_(*conditions))
            .all()
        )

    trekker_data = [
        {
            "id": trekker.id,
            "name": trekker.user.name,
            "email": trekker.user.email,
            "contact": trekker.contact,
            "status": trekker.user.status.value,
        }
        for trekker in trekkers
    ]

    return jsonify(trekker_data), 200


@admin_bp.route("/staff/<int:id>/status", methods=["PATCH"])
@admin_required
def toggle_staff_status(id):
    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    if staff.user.status == UserStatus.ACTIVE:
        staff.user.status = UserStatus.BLACKLISTED
    else:
        staff.user.status = UserStatus.ACTIVE

    db.session.commit()

    return jsonify({
        "message": "Status updated successfully",
        "new_status": staff.user.status.value
    }), 200


@admin_bp.route("/trekkers/<int:id>/status", methods=["PATCH"])
@admin_required
def toggle_trekker_status(id):
    trekker = db.session.get(Trekker, id)

    if not trekker:
        return jsonify({"error": "Trekker not found"}), 404

    if trekker.user.status == UserStatus.ACTIVE:
        trekker.user.status = UserStatus.BLACKLISTED
    else:
        trekker.user.status = UserStatus.ACTIVE

    db.session.commit()

    return jsonify({
        "message": "Status updated successfully",
        "new_status": trekker.user.status.value
    }), 200


@admin_bp.route("/bookings", methods=["GET"])
@admin_required
def get_bookings():

    status = request.args.get("status", "").strip()
    limit = request.args.get("limit", "").strip()
    search = request.args.get("search", "").strip()

    query = Booking.query.join(User, Booking.user_id == User.id).join(Trek, Booking.trek_id == Trek.id)
    # joins needed so we can filter/search on User.name and Trek.name

    if status:
        try:
            status_enum = BookingStatus(status)
        except ValueError:
            return jsonify({"error": "Invalid Booking status"}), 400
        
        query = query.filter(
            Booking.status == status_enum
        )

    if search:
        conditions = [
            User.name.ilike(f"%{search}%"),
            Trek.name.ilike(f"%{search}%"),
        ]
        if search.isdigit():
            conditions.append(Booking.id == int(search))
        
        query = query.filter(or_(*conditions))

    if limit:
        try:
            limit = int(limit)
        except ValueError:
            return jsonify({"error": "Invalid limit"}), 400
        
        query = query.order_by(Booking.id.desc()).limit(limit)

    bookings = query.all()

    booking_data = [
        {
            "id": booking.id,
            "user_name": booking.user.name,
            "trek_name": booking.trek.name,
            "booking_date": booking.booking_date.isoformat(),
            "status": booking.status.value,
        }
        for booking in bookings
    ]

    return jsonify(booking_data), 200


@admin_bp.route("/reports")
@admin_required
def get_reports():
    cached = cache.get("admin_reports")
    if cached:
        return jsonify(json.loads(cached)), 200

    result = {
        "treks": get_trek_stats(),
        "bookings": get_booking_stats(),
        "popular_treks": get_popular_treks(),
    }

    cache.setex("admin_reports", 300, json.dumps(result))

    return jsonify(result), 200

@admin_bp.route("/trekking-history")
@admin_required
def get_trekking_history_records():
    return jsonify(get_trekking_history()), 200


@admin_bp.route("/export/bookings", methods=["GET"])
@admin_required
def download_bookings_csv():
    bookings = Booking.query.all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Booking ID", "Trekker", "Trek Name", "Booking Date", "Status"])
    for b in bookings:
        writer.writerow([
            b.id, b.user.name, b.trek.name,
            b.booking_date.date(), b.status.value,
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=bookings.csv"
    response.headers["Content-Type"] = "text/csv"
    return response


@admin_bp.route("/export/bookings/email", methods=["POST"])
@admin_required
def email_bookings_csv():
    from tasks import export_admin_bookings
    admin_id = int(get_jwt_identity())
    export_admin_bookings.delay(admin_id)
    return jsonify({"message": "Bookings CSV will be sent to your email shortly."}), 202


@admin_bp.route("/export/history", methods=["GET"])
@admin_required
def download_history_csv():
    records = (
        db.session.query(Booking)
        .join(Trek, Booking.trek_id == Trek.id)
        .order_by(Trek.start_date.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Booking ID", "Trekker", "Trek", "Location", "Start Date", "End Date", "Booking Status", "Trek Status"])
    for b in records:
        writer.writerow([
            b.id, b.user.name, b.trek.name, b.trek.location,
            b.trek.start_date, b.trek.end_date,
            b.status.value, b.trek.status.value,
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=trekking_history.csv"
    response.headers["Content-Type"] = "text/csv"
    return response


@admin_bp.route("/export/history/email", methods=["POST"])
@admin_required
def email_history_csv():
    from tasks import export_admin_history
    admin_id = int(get_jwt_identity())
    export_admin_history.delay(admin_id)
    return jsonify({"message": "Trekking history CSV will be sent to your email shortly."}), 202


@admin_bp.route("/export/report", methods=["GET"])
@admin_required
def download_report_csv():
    trek_stats = get_trek_stats()
    booking_stats = get_booking_stats()
    popular_treks = get_popular_treks()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Trek Difficulty Breakdown"])
    writer.writerow(["Difficulty", "Count"])
    for difficulty, count in trek_stats.items():
        writer.writerow([difficulty.capitalize(), count])

    writer.writerow([])
    writer.writerow(["Booking Status Breakdown"])
    writer.writerow(["Status", "Count"])
    for key, count in booking_stats.items():
        writer.writerow([key.replace("_", " ").capitalize(), count])

    writer.writerow([])
    writer.writerow(["Popular Treks"])
    writer.writerow(["Trek Name", "Total Bookings"])
    for trek in popular_treks:
        writer.writerow([trek["trek_name"], trek["bookings"]])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=report.csv"
    response.headers["Content-Type"] = "text/csv"
    return response


@admin_bp.route("/export/report/email", methods=["POST"])
@admin_required
def email_report_csv():
    from tasks import export_admin_report
    admin_id = int(get_jwt_identity())
    export_admin_report.delay(admin_id)
    return jsonify({"message": "Report CSV will be sent to your email shortly."}), 202


@admin_bp.route("/reports/monthly/email", methods=["POST"])
@admin_required
def email_monthly_report():
    from tasks import email_monthly_report_ondemand

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON."}), 400

    month = data.get("month")
    year  = data.get("year")

    if not month or not year:
        return jsonify({"error": "Month and year are required."}), 400

    try:
        month = int(month)
        year  = int(year)
    except (ValueError, TypeError):
        return jsonify({"error": "Month and year must be integers."}), 400

    if not (1 <= month <= 12):
        return jsonify({"error": "Month must be between 1 and 12."}), 400

    try:
        period_start = date(year, month, 1)
    except ValueError:
        return jsonify({"error": "Invalid month or year."}), 400

    if period_start > date.today():
        return jsonify({"error": "Cannot generate a report for a future month."}), 400

    admin_id = int(get_jwt_identity())
    email_monthly_report_ondemand.delay(admin_id, month, year)

    period_label = period_start.strftime("%B %Y")
    return jsonify({"message": f"Report for {period_label} will be sent to your email shortly."}), 202


@admin_bp.route("/reports/monthly", methods=["GET"])
@admin_required
def get_monthly_report():

    month = request.args.get("month", type=int)
    year = request.args.get("year", type=int)

    if not month or not year:
        return jsonify({"error": "Month and year are required."}), 400

    if not (1 <= month <= 12):
        return jsonify({"error": "Month must be between 1 and 12."}), 400

    try:
        period_start = date(year, month, 1)
    except ValueError:
        return jsonify({"error": "Invalid month or year."}), 400

    if month == 12:
        period_end = date(year + 1, 1, 1)
    else:
        period_end = date(year, month + 1, 1)

    if period_start > date.today():
        return jsonify({"error": "Cannot generate report for a future month."}), 400

    completed_treks = Trek.query.filter(
        Trek.start_date >= period_start,
        Trek.start_date < period_end,
        Trek.status == TrekStatus.COMPLETED
    ).count()

    total_bookings = Booking.query.join(Trek, Booking.trek_id == Trek.id).filter(
        Trek.start_date >= period_start,
        Trek.start_date < period_end
    ).count()

    total_participants = db.session.query(Booking.user_id).join(Trek, Booking.trek_id == Trek.id).filter(
        Booking.status != BookingStatus.CANCELLED,
        Trek.start_date >= period_start,
        Trek.start_date < period_end
    ).distinct().count()

    popular = (
        db.session.query(Trek.id, Trek.name, func.count(Booking.id).label("cnt"))
        .join(Booking, Booking.trek_id == Trek.id)
        .filter(
            Booking.status != BookingStatus.CANCELLED,
            Trek.start_date >= period_start,
            Trek.start_date < period_end
        )
        .group_by(Trek.id)
        .order_by(func.count(Booking.id).desc())
        .limit(5)
        .all()
    )

    return jsonify({
        "period": period_start.strftime("%B %Y"),
        "completed_treks": completed_treks,
        "total_bookings": total_bookings,
        "total_participants": total_participants,
        "popular_treks": [
            {"trek_id": tid, "trek_name": name, "bookings": cnt}
            for tid, name, cnt in popular
        ]
    }), 200