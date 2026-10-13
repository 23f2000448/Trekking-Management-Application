from models import Staff


def get_staff_by_user_id(user_id):
    return Staff.query.filter_by(user_id=user_id).first()