from app import app
from models import db, User, UserRole
from werkzeug.security import generate_password_hash


def seed_admin():
    with app.app_context():

        admin = User.query.filter_by(email="admin@tma.com").first()

        if admin:
            print("Admin already exists.")
            return

        admin = User(
            name="Admin",
            email="admin@tma.com",
            password_hash=generate_password_hash("admin@123"),
            role=UserRole.ADMIN
        )

        db.session.add(admin)
        db.session.commit()

        print("Admin created successfully.")
        print("Email: admin@tma.com")
        print("Password: admin@123")


if __name__ == "__main__":
    seed_admin()