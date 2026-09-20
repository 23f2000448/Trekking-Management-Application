from flask import Blueprint, request, jsonify
from models import db, Trek, Trekker, Staff, Booking, User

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


@admin_bp.route("/manage/treks")
def manage_treks():
    treks = Trek.query.all()

    return jsonify([
        {
            "id": trek.id,
            "name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty.value,
            "status":trek.status.value,
            "slots":trek.slots,
        }
        for trek in treks
    ]), 200

@admin_bp.route("/manage/treks/<int:id>", methods=["DELETE"])
def delete_treks(id):

    trek = db.session.get(Trek, id)

    if not trek:
        return {"message": "Trek not found"}, 404

    db.session.delete(trek)
    db.session.commit()
    return {"message": "Trek deleted successfully"}, 200