from flask import Blueprint, g, jsonify
from services.staff_service import get_staff_by_user_id

from utils.decorators import staff_required

staff_bp = Blueprint("staff", __name__, url_prefix="/api/staff")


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
                "slots":trek.slots,
                "status": trek.status.value,
                "start_date":trek.start_date.isoformat(),
                "end_date":trek.end_date.isoformat(),
            }
            for trek in staff.assigned_treks
        ]
    }), 200