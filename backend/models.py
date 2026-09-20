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
    PENDING = "pending"
    APPROVED = "approved"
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

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    trekker_profile = db.relationship("Trekker", back_populates="user", uselist=False)
    staff_profile   = db.relationship("Staff",   back_populates="user", uselist=False)
    bookings        = db.relationship("Booking",  back_populates="user")


class Trekker(db.Model):
    __tablename__ = "trekkers"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    name = db.Column(db.String(200), nullable=False)

    contact = db.Column(db.String(15), nullable=True)

    user = db.relationship("User", back_populates="trekker_profile")


class Staff(db.Model):
    __tablename__ = "staff"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    name = db.Column(db.String(200), nullable=False)

    contact = db.Column(db.String(15), nullable=True)

    experience = db.Column(db.String(100), nullable=True)

    specialization = db.Column(db.String(100), nullable=True)

    status = db.Column(
        db.Enum(UserStatus),
        nullable=False,
        default=UserStatus.ACTIVE
    )

    user           = db.relationship("User",  back_populates="staff_profile")
    assigned_treks = db.relationship("Trek",  back_populates="staff")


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
        db.ForeignKey("staff.id"),
        nullable=True
    )

    status = db.Column(
        db.Enum(TrekStatus),
        nullable=False,
        default=TrekStatus.PENDING
    )

    start_date = db.Column(db.Date, nullable=False)
    end_date   = db.Column(db.Date, nullable=False)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    staff    = db.relationship("Staff",   back_populates="assigned_treks")
    bookings = db.relationship("Booking", back_populates="trek")

    def __repr__(self):
        return f"<User id={self.id}, name={self.name}, location={self.location}>"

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

    user = db.relationship("User", back_populates="bookings")
    trek = db.relationship("Trek", back_populates="bookings")

    __table_args__ = (
        db.UniqueConstraint("user_id", "trek_id", name="uq_user_trek"),
    )