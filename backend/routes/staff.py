from flask import Blueprint, g, jsonify, request
from models import db, BookingStatus, Trek, TrekStatus, Staff, Booking
from utils.decorators import staff_required

staff_bp = Blueprint("staff", __name__, url_prefix="/api/staff")

def get_staff_by_user_id(user_id):
    return Staff.query.filter_by(user_id=user_id).first()

@staff_bp.route("/dashboard", methods=["GET"])
@staff_required
def dashboard():
    staff = get_staff_by_user_id(g.current_user_id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    return jsonify({
        "name": staff.user.name,
        "assigned_treks": [
            {
                "id": trek.id,
                "name": trek.name,
                "location": trek.location,
                "slots": trek.slots,
                "registered_count": sum(
                    1 for b in trek.bookings if b.status != BookingStatus.CANCELLED
                ),
                "status": trek.status.value,
                "start_date": trek.start_date.isoformat(),
                "end_date": trek.end_date.isoformat(),
            }
            for trek in staff.assigned_treks
        ]
    }), 200


@staff_bp.route("/treks/<int:id>", methods=["GET"])
@staff_required
def get_trek_detail(id):
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    trek = db.session.get(Trek, id)
    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    if trek.staff_id != staff.id:
        return jsonify({"error": "You are not assigned to this trek"}), 403

    participants = [
        {
            "booking_id": b.id,
            "user_name": b.user.name,
            "user_email": b.user.email,
            "booking_date": b.booking_date.isoformat(),
            "status": b.status.value,
        }
        for b in trek.bookings
        if b.status != BookingStatus.CANCELLED
    ]

    return jsonify({
        "id": trek.id,
        "name": trek.name,
        "location": trek.location,
        "difficulty": trek.difficulty.value,
        "slots": trek.slots,
        "status": trek.status.value,
        "start_date": trek.start_date.isoformat(),
        "end_date": trek.end_date.isoformat(),
        "registered_count": len(participants),
        "participants": participants,
    }), 200



@staff_bp.route("/treks/<int:id>", methods=["PUT"])
@staff_required
def update_trek(id):
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    trek = db.session.get(Trek, id)
    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    if trek.staff_id != staff.id:
        return jsonify({"error": "You are not assigned to this trek"}), 403

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Request body must be a non-empty JSON object"}), 400

    if "slots" in data:
        slots = data["slots"]

        # bool is a subclass of int in Python so it may accept TnF as int which we don't want to.
        if isinstance(slots, bool) or not isinstance(slots, int):
            return jsonify({"error": "Slots must be an integer"}), 400

        if slots < 0:
            return jsonify({"error": "Slots cannot be negative"}), 400

        registered_count = sum(
            1 for booking in trek.bookings
            if booking.status != BookingStatus.CANCELLED
        )

        if slots < registered_count:
            return jsonify({
                "error": (
                    f"Slots cannot be less than the "
                    f"{registered_count} existing bookings"
                )
            }), 400

    if "status" in data:
        try:
            status = TrekStatus(data["status"])
        except (ValueError, TypeError):
            return jsonify({
                "error": "Invalid status. Choose open or closed"
            }), 400

        if status not in (TrekStatus.OPEN, TrekStatus.CLOSED):
            return jsonify({
                "error": "Staff can only set trek status to open or closed"
            }), 400

    if "slots" in data:
        trek.slots = data["slots"]

    if "status" in data:
        trek.status = status

    db.session.commit()

    return jsonify({"message": "Trek updated successfully"}), 200

@staff_bp.route("/treks/<int:id>/complete", methods=["PUT"])
@staff_required
def complete_trek(id):
    staff = get_staff_by_user_id(g.current_user_id)

    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    trek = db.session.get(Trek, id)

    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    if trek.staff_id != staff.id:
        return jsonify({
            "error": "You are not assigned to this trek"
        }), 403

    if trek.status != TrekStatus.CLOSED:
        return jsonify({
            "error": "Close the trek before marking it as completed"
        }), 400

    try:
        trek.status = TrekStatus.COMPLETED

        for booking in trek.bookings:
            if booking.status == BookingStatus.BOOKED:
                booking.status = BookingStatus.COMPLETED

        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "error": "Failed to complete trek"
        }), 500

    return jsonify({
        "message": "Trek and its active bookings marked as completed"
    }), 200

@staff_bp.route("/profile", methods=["GET"])
@staff_required
def get_profile():
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    return jsonify({
        "name": staff.user.name,
        "email": staff.user.email,
        "contact": staff.contact or "",
        "experience": staff.experience or "",
        "specialization": staff.specialization or "",
        "status": staff.user.status.value,
    }), 200

@staff_bp.route("/profile", methods=["PUT"])
@staff_required
def update_profile():
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Request body must be a non-empty JSON object"}), 400

    if "contact" in data:
        staff.contact = (data["contact"] or "").strip()
    if "experience" in data:
        staff.experience = (data["experience"] or "").strip()
    if "specialization" in data:
        staff.specialization = (data["specialization"] or "").strip()

    db.session.commit()
    return jsonify({"message": "Profile updated successfully"}), 200

@staff_bp.route("/participants", methods=["GET"])
@staff_required
def get_all_participants():
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    result = []
    for trek in staff.assigned_treks:
        for b in trek.bookings:
            if b.status != BookingStatus.CANCELLED:
                result.append({
                    "booking_id": b.id,
                    "trek_name": trek.name,
                    "user_name": b.user.name,
                    "user_email": b.user.email,
                    "contact": b.user.trekker_profile.contact or "—",
                    "booking_date": b.booking_date.isoformat(),
                    "status": b.status.value,
                })

    return jsonify(result), 200

@staff_bp.route("/participants/<int:booking_id>/cancel", methods=["PUT"])
@staff_required
def cancel_participant(booking_id):
    staff = get_staff_by_user_id(g.current_user_id)
    if not staff:
        return jsonify({"error": "Staff not found"}), 404

    booking = db.session.get(Booking, booking_id)
    if not booking:
        return jsonify({"error": "Booking not found"}), 404

    if booking.trek.staff_id != staff.id:
        return jsonify({"error": "You are not assigned to this trek"}), 403

    if booking.status != BookingStatus.BOOKED:
        return jsonify({"error": "Only active bookings can be cancelled"}), 400

    booking.status = BookingStatus.CANCELLED
    db.session.commit()

    return jsonify({"message": "Participant removed successfully"}), 200