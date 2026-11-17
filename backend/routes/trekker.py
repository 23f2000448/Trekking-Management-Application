import csv
import json
import io

from flask import Blueprint, g, jsonify, request, make_response

from cache import cache
from models import Booking, BookingStatus, Trekker, Trek, TrekDifficulty, TrekStatus, db
from utils.decorators import trekker_required

trekker_bp = Blueprint("trekker", __name__, url_prefix="/api/trekker")


def get_trekker_by_user_id(user_id):
    return Trekker.query.filter_by(user_id=user_id).first()


def _build_trek_list():
    treks = Trek.query.filter_by(status=TrekStatus.OPEN).all()

    return [
        {
            "id": t.id,
            "name": t.name,
            "location": t.location,
            "difficulty": t.difficulty.value,
            "duration": t.duration,
            "slots": t.slots,
            "available_slots": t.slots - sum(
                1 for b in t.bookings if b.status != BookingStatus.CANCELLED
            ),
            "start_date": t.start_date.isoformat(),
            "end_date": t.end_date.isoformat(),
        }
        for t in treks
    ]


@trekker_bp.route("/profile", methods=["GET"])
@trekker_required
def get_profile():
    trekker = get_trekker_by_user_id(g.current_user_id)
    if not trekker:
        return jsonify({"error": "Trekker not found"}), 404

    return jsonify({
        "name": trekker.user.name,
        "email": trekker.user.email,
        "contact": trekker.contact or "",
    }), 200


@trekker_bp.route("/profile", methods=["PUT"])
@trekker_required
def update_profile():
    trekker = get_trekker_by_user_id(g.current_user_id)
    if not trekker:
        return jsonify({"error": "Trekker not found"}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data:
        return jsonify({"error": "Request body must be a non-empty JSON object"}), 400

    if "name" in data:
        name = (data["name"] or "").strip()

        if not name:
            return jsonify({"error": "Name cannot be empty."}), 400
        
        if len(name) < 2:
            return jsonify({"error": "Name must be at least 2 characters."}), 400
        
        if len(name) > 120:
            return jsonify({"error": "Name must be 120 characters or fewer."}), 400
        
        if not all(c.isalpha() or c.isspace() for c in name):
            return jsonify({"error": "Name must contain only letters and spaces."}), 400
        trekker.user.name = name

    if "contact" in data:
        contact = (data["contact"] or "").strip()

        if contact and not contact.isdigit():
            return jsonify({"error": "Contact must contain only digits."}), 400

        if contact and len(contact) != 10:
            return jsonify({"error": "Contact must be exactly 10 digits."}), 400

        trekker.contact = contact

    db.session.commit()
    return jsonify({"message": "Profile updated successfully"}), 200


@trekker_bp.route("/treks", methods=["GET"])
@trekker_required
def list_treks():
    cached = cache.get("open_treks")
    if cached:
        treks = json.loads(cached)
    else:
        treks = _build_trek_list()
        cache.setex("open_treks", 300, json.dumps(treks))

    booked_trek_ids = {
        b.trek_id for b in Booking.query.filter_by(
            user_id=g.current_user_id
        ).all()
        if b.status != BookingStatus.CANCELLED
    }

    for t in treks:
        t["already_booked"] = t["id"] in booked_trek_ids

    return jsonify(treks), 200


@trekker_bp.route("/treks/<int:id>/book", methods=["POST"])
@trekker_required
def book_trek(id):
    trek = db.session.get(Trek, id)
    if not trek:
        return jsonify({"error": "Trek not found"}), 404

    if trek.status != TrekStatus.OPEN:
        return jsonify({"error": "This trek is not open for booking"}), 400

    existing = Booking.query.filter_by(
        user_id=g.current_user_id, trek_id=id
    ).first()
    if existing and existing.status != BookingStatus.CANCELLED:
        return jsonify({"error": "You have already booked this trek"}), 409

    active_bookings = sum(
        1 for b in trek.bookings if b.status != BookingStatus.CANCELLED
    )
    if active_bookings >= trek.slots:
        return jsonify({"error": "No slots available for this trek"}), 400

    # Prevent booking a trek whose dates overlap with any existing active booking.
    # Two date ranges [s1, e1] and [s2, e2] overlap when s1 <= e2 AND s2 <= e1.
    user_active = (
        Booking.query
        .filter(
            Booking.user_id == g.current_user_id,
            Booking.status != BookingStatus.CANCELLED,
            Booking.trek_id != id,
        )
        .all()
    )
    for b in user_active:
        other = b.trek
        if trek.start_date <= other.end_date and trek.end_date >= other.start_date:
            return jsonify({
                "error": (
                    f"Date conflict with your booking for \"{other.name}\" "
                    f"({other.start_date.isoformat()} – {other.end_date.isoformat()}). "
                    "Please cancel that booking before booking this trek."
                )
            }), 409

    if existing and existing.status == BookingStatus.CANCELLED:
        existing.status = BookingStatus.BOOKED
    else:
        booking = Booking(user_id=g.current_user_id, trek_id=id)
        db.session.add(booking)

    # Shared key: all users see the same open treks data.
    # Per-user key (open_treks_user_{id}) was wasteful: 500 users = 500 copies of identical trek data.
    cache.delete("open_treks")
    db.session.commit()

    return jsonify({"message": "Trek booked successfully"}), 201


@trekker_bp.route("/bookings", methods=["GET"])
@trekker_required
def get_bookings():
    bookings = Booking.query.filter_by(user_id=g.current_user_id).all()

    return jsonify([
        {
            "id": b.id,
            "trek_id": b.trek.id,
            "trek_name": b.trek.name,
            "location": b.trek.location,
            "difficulty": b.trek.difficulty.value,
            "start_date": b.trek.start_date.isoformat(),
            "end_date": b.trek.end_date.isoformat(),
            "booking_date": b.booking_date.isoformat(),
            "status": b.status.value,
            "trek_status": b.trek.status.value,
        }
        for b in bookings
    ]), 200


@trekker_bp.route("/bookings/<int:id>/cancel", methods=["PUT"])
@trekker_required
def cancel_booking(id):
    booking = db.session.get(Booking, id)

    if not booking:
        return jsonify({"error": "Booking not found"}), 404

    if booking.user_id != g.current_user_id:
        return jsonify({"error": "You do not own this booking"}), 403

    if booking.status != BookingStatus.BOOKED:
        return jsonify({"error": "Only active bookings can be cancelled"}), 400

    booking.status = BookingStatus.CANCELLED
    # Shared key: all users see the same open treks data.
    # Per-user key (open_treks_user_{id}) was wasteful: 500 users = 500 copies of identical trek data.
    cache.delete("open_treks")
    db.session.commit()

    return jsonify({"message": "Booking cancelled successfully"}), 200


@trekker_bp.route("/export-history", methods=["POST"])
@trekker_required
def export_history():
    from tasks import export_trekking_history 
    #import inside the function? To avoid circular imports at module load time

    # .delay(user_id) queues the task
    # The worker runs it in background and emails the CSV
    task = export_trekking_history.delay(g.current_user_id)

    return jsonify({
        "message": "Export started. You will receive an email shortly.",
        "task_id": task.id
    }), 202  # 202 = Accepted (not 200, because work is still in progress)


@trekker_bp.route("/export/download", methods=["GET"])
@trekker_required
def download_history_csv():
    bookings = Booking.query.filter_by(user_id=g.current_user_id).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Booking ID", "Trek Name", "Location", "Difficulty", "Start Date", "End Date", "Booking Date", "Status"])
    for b in bookings:
        writer.writerow([
            b.id, b.trek.name, b.trek.location, b.trek.difficulty.value,
            b.trek.start_date, b.trek.end_date,
            b.booking_date.date(), b.status.value,
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = "attachment; filename=my_history.csv"
    response.headers["Content-Type"] = "text/csv"
    return response


@trekker_bp.route("/history", methods=["GET"])
@trekker_required
def get_history():
    bookings = (
        Booking.query
        .filter(
            Booking.user_id == g.current_user_id,
            Booking.status.in_([BookingStatus.COMPLETED, BookingStatus.CANCELLED])
        )
        .order_by(Booking.booking_date.desc())
        .all()
    )

    return jsonify([
        {
            "id": b.id,
            "trek_name": b.trek.name,
            "location": b.trek.location,
            "difficulty": b.trek.difficulty.value,
            "start_date": b.trek.start_date.isoformat(),
            "end_date": b.trek.end_date.isoformat(),
            "booking_date": b.booking_date.isoformat(),
            "status": b.status.value,
        }
        for b in bookings
    ]), 200