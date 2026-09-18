import enum
from flask_sqlalchemy import SQLAlchemy
from flask_security import UserMixin

from datetime import datetime, timezone

db = SQLAlchemy()


class UserRole(enum.Enum):
    ADMIN = "admin"
    STAFF = "staff"
    TREKKER = "trekker"


class UserStatus(enum.Enum):
    ACTIVE = "active"
    BLACKLISTED = "blacklisted"


class TrekDifficulty(enum.Enum):
    EASY = "easy"
    MODERATE = "moderate"
    HARD = "hard"


class TrekStatus(enum.Enum):
    OPEN = "open"
    CLOSED = "closed"
    COMPLETED = "completed"


class BookingStatus(enum.Enum):
    BOOKED = "booked"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class PaymentStatus(enum.Enum):
    PENDING = "pending"
    PAID = "paid"
    REFUNDED = "refunded"


class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(
        db.String(120),
        nullable=False
    )
    
    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(256),
        nullable=False
    )

    role = db.Column(
        db.Enum(UserRole),
        nullable=False,
        default=UserRole.TREKKER
    )

    status = db.Column(
        db.Enum(UserStatus),
        nullable=False,
        default=UserStatus.ACTIVE
    )


class Trek(db.Model):
    __tablename__ = "treks"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(120), nullable=False)

    location = db.Column(db.String(120), nullable=False)

    difficulty = db.Column(
        db.Enum(TrekDifficulty),
        nullable=False
    )

    duration = db.Column(
        db.Integer,
        nullable=False
    )

    slots = db.Column(
        db.Integer,
        nullable=False
    )

    staff_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True
    )

    status = db.Column(
        db.Enum(TrekStatus),
        nullable=False,
        default=TrekStatus.OPEN
    )

    start_date = db.Column(
        db.Date,
        nullable=False
    )

    end_date = db.Column(
        db.Date,
        nullable=False
    )


class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    trek_id = db.Column(
        db.Integer,
        db.ForeignKey("treks.id"),
        nullable=False
    )

    booking_date = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    status = db.Column(
        db.Enum(BookingStatus),
        nullable=False,
        default=BookingStatus.BOOKED
    )

    payment_status = db.Column(
        db.Enum(PaymentStatus),
        nullable=False,
        default=PaymentStatus.PENDING
    )

    __table_args__ = (
        db.UniqueConstraint("user_id", "trek_id", name="uq_user_trek"),
    )