from flask import Blueprint, request, jsonify
from models import Trek, Trekker, Staff, Booking, User

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")

@admin_bp.route("/dashboard")
def dashboard():
    return jsonify(get_dashboard_stats()), 200

def get_dashboard_stats():
    return {
        "total_users": User.query.count(),
        "total_treks": Trek.query.count(),
        "total_trekkers": Trekker.query.count(),
        "total_staff": Staff.query.count(),
        "total_bookings": Booking.query.count(),
    }