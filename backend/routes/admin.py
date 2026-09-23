from flask import Blueprint, request, jsonify
from models import db, Trek, Trekker, Staff, Booking, User, TrekDifficulty, TrekStatus, UserRole
from datetime import date
from werkzeug.security import generate_password_hash

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


def get_dashboard_stats():
    return {
        "total_users": User.query.count(),
        "total_treks": Trek.query.count(),
        "total_trekkers": Trekker.query.count(),
        "total_staff": Staff.query.count(),
        "total_bookings": Booking.query.count(),
    }

@admin_bp.route("/dashboard")
def dashboard():
    return jsonify(get_dashboard_stats()), 200


@admin_bp.route("/treks")
def manage_treks():
    treks = Trek.query.all()

    result = []

    for trek in treks:

        result.append({
            "id": trek.id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty.value,
            "status":trek.status.value,
            "slots":trek.slots,
        })
    return jsonify(result),200

@admin_bp.route("/treks/<int:id>", methods=["DELETE"])
def delete_treks(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return {"message": "Trek not found"}, 404

    db.session.delete(trek)
    db.session.commit()
    return {"message": "Trek deleted successfully"}, 200


@admin_bp.route("/treks", methods=["POST"])
def create_treks():

    data = request.get_json(silent=True)

    name = data.get("name", "")
    location = data.get("location", "")
    difficulty = TrekDifficulty(data.get("difficulty", "easy"))
    duration = data.get("duration", "")
    slots = int(data.get("slots", ""))
    startDate = date.fromisoformat(data.get("startDate", ""))
    endDate = date.fromisoformat(data.get("endDate", ""))

    trek = Trek(
    name=name,
    location=location,
    difficulty=difficulty,
    duration=duration,
    slots=slots,
    start_date=startDate,
    end_date=endDate
    )
    
    db.session.add(trek)
    db.session.commit()

    return {"message": "Trek created successfully"}, 201


@admin_bp.route("/treks/<int:id>", methods=["PUT"])
def update_trek(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({
            "success": False,
            "message": "Trek not found"
        }), 404

    data = request.get_json(silent=True)

    trek.name = data.get("name", trek.name)
    trek.location = data.get("location", trek.location)
    trek.duration = data.get("duration", trek.duration)
    trek.slots = int(data.get("slots", trek.slots))

    if data.get("startDate"):
        trek.start_date = date.fromisoformat(data["startDate"])

    if data.get("endDate"):
        trek.end_date = date.fromisoformat(data["endDate"])

    if data.get("status"):
        trek.status = TrekStatus(data["status"])

    if data.get("difficulty"):
        trek.difficulty = TrekDifficulty(data["difficulty"])

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Trek updated successfully"
    }), 200


@admin_bp.route("/treks/<int:id>", methods=["GET"])
def get_trek(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({"message": "Trek not found"}), 404

    return jsonify({
        "id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "status": trek.status.value,
        "duration": trek.duration,
        "slots": trek.slots,
        "startDate": trek.start_date.isoformat(),
        "endDate": trek.end_date.isoformat(),
    }), 200


@admin_bp.route("/staff")
def get_staff():

    staff_list = Staff.query.all()

    result = []

    for staff in staff_list:
        result.append({
            "id": staff.id,
            "name": staff.user.name,
            "email": staff.user.email,
            "experience": staff.experience,
            "specialization": staff.specialization,
            "contact": staff.contact,
            "status":staff.user.status.value,
        })

    return jsonify(result)


@admin_bp.route("/staff", methods=["POST"])
def add_staff():

    data = request.get_json()

    name = data.get("name", "")
    email = data.get("email", "")
    password = generate_password_hash(data.get("password", ""))
    experience = data.get("experience", "")
    specialization = data.get("specialization", "")
    contact = data.get("contact", "")

    user = User(
        name=name,
        email=email,
        password_hash=password,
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

    return {"message": "Staff added successfully"}, 201


@admin_bp.route("/staff/<int:id>", methods=["GET"])
def get_staff_detail(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"message": "Staff not found"}), 404

    return jsonify({
        "id": staff.id,
        "name": staff.user.name,
        "email": staff.user.email,
        "experience": staff.experience,
        "specialization": staff.specialization,
        "contact": staff.contact,
    }), 200


@admin_bp.route("/staff/<int:id>", methods=["PUT"])
def update_staff(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return jsonify({"message": "Staff not found"}), 404

    data = request.get_json()

    staff.user.name = data.get("name", staff.user.name)
    staff.user.email = data.get("email", staff.user.email)
    staff.experience = data.get("experience", staff.experience)
    staff.specialization = data.get(
        "specialization",
        staff.specialization
    )
    staff.contact = data.get("contact", staff.contact)

    if data.get("password"):
        staff.user.password_hash = generate_password_hash(data["password"])

    db.session.commit()

    return jsonify({
        "message": "Staff updated successfully"
    }), 200

@admin_bp.route("/staff/<int:id>", methods=["DELETE"])
def delete_staff(id):

    staff = db.session.get(Staff, id)

    if not staff:
        return {"message": "Staff not found"}, 404

    db.session.delete(staff)
    db.session.commit()
    return {"message": "Staff deleted successfully"}, 200