import csv
import io
from datetime import date, timedelta

from flask_mail import Message
from sqlalchemy import func

from app import celery, mail
from models import db, User, Trek, Booking, TrekStatus, BookingStatus, UserRole


@celery.task(name="tasks.send_daily_reminders")
def send_daily_reminders():
    today = date.today()
    upcoming_cutoff = today + timedelta(days=3)

    bookings = (
        db.session.query(Booking)
        .join(Trek, Booking.trek_id == Trek.id)
        .filter(
            Booking.status == BookingStatus.BOOKED,
            Trek.start_date >= today,
            Trek.start_date <= upcoming_cutoff,
        )
        .all()
    )

    sent = 0

    for booking in bookings:
        user = booking.user
        trek = booking.trek

        msg = Message(
            subject=f"Reminder: Your trek '{trek.name}' starts on {trek.start_date}",
            recipients=[user.email],
        )

        msg.body = (
            f"Hi {user.name},\n\n"
            f"This is a reminder that your upcoming trek is starting soon!\n\n"
            f"Trek: {trek.name}\n"
            f"Location: {trek.location}\n"
            f"Start Date: {trek.start_date}\n"
            f"End Date: {trek.end_date}\n"
            f"Difficulty: {trek.difficulty.value.capitalize()}\n\n"
            f"Please make sure you are prepared and arrive on time.\n\n"
            f"Happy Trekking!\n"
            f"TMA Team"
        )

        mail.send(msg)
        sent += 1

    # Return value is stored in Redis backend useful for monitoring
    return f"Sent {sent} reminder(s) for {today}"


def _build_monthly_report_html(period_start, period_end):
    """
    Queries the DB for the given period and returns (month_label, html_body).
    Shared by the scheduled task and the on-demand task so the email
    template only lives in one place.
    """

    month_label = period_start.strftime("%B %Y")  # e.g. "January 2025"

    # Count + names of treks that were completed in this period
    conducted_treks_list = Trek.query.filter(
        Trek.status == TrekStatus.COMPLETED,
        Trek.start_date >= period_start,
        Trek.start_date < period_end,
    ).with_entities(Trek.name).all()
    completed_treks = len(conducted_treks_list)

    # All bookings for treks that started in the report month
    total_bookings = (
        db.session.query(Booking)
        .join(Trek, Booking.trek_id == Trek.id)
        .filter(
            Trek.start_date >= period_start,
            Trek.start_date < period_end,
        )
        .count()
    )

    # Unique participants (non-cancelled) for treks in the report month
    total_participants = (
        db.session.query(Booking.user_id)
        .join(Trek, Booking.trek_id == Trek.id)
        .filter(
            Booking.status != BookingStatus.CANCELLED,
            Trek.start_date >= period_start,
            Trek.start_date < period_end,
        )
        .distinct()
        .count()
    )

    # Top 5 most booked treks in the report month (non-cancelled bookings only)
    popular = (
        db.session.query(Trek.name, func.count(Booking.id).label("cnt"))
        .join(Booking, Booking.trek_id == Trek.id)
        .filter(
            Booking.status != BookingStatus.CANCELLED,
            Trek.start_date >= period_start,
            Trek.start_date < period_end,
        )
        .group_by(Trek.id)
        .order_by(func.count(Booking.id).desc())
        .limit(5)
        .all()
    )

    # Conducted treks rows
    if conducted_treks_list:
        conducted_rows = "".join(
            f"""
            <tr>
                <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;">{i + 1}</td>
                <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;">{name}</td>
            </tr>"""
            for i, (name,) in enumerate(conducted_treks_list)
        )
    else:
        conducted_rows = """
            <tr>
                <td colspan="2" style="padding: 14px; text-align: center; color: #6b7280;">
                    No treks were completed this period.
                </td>
            </tr>"""

    # Most booked treks rows
    if popular:
        popular_rows = "".join(
            f"""
            <tr>
                <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;">{i + 1}</td>
                <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;">{name}</td>
                <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb; text-align: center;">{cnt}</td>
            </tr>"""
            for i, (name, cnt) in enumerate(popular)
        )
    else:
        popular_rows = """
            <tr>
                <td colspan="3" style="padding: 14px; text-align: center; color: #6b7280;">
                    No booking activity recorded for this period.
                </td>
            </tr>"""

    html_body = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Monthly Trekking Report — {month_label}</title>
</head>
<body style="margin: 0; padding: 0; background-color: #f3f4f6; font-family: Arial, sans-serif;">

  <table width="100%" cellpadding="0" cellspacing="0" style="background-color: #f3f4f6; padding: 32px 0;">
    <tr>
      <td align="center">

        <!-- Card container -->
        <table width="600" cellpadding="0" cellspacing="0"
               style="background-color: #ffffff; border-radius: 8px;
                      box-shadow: 0 1px 4px rgba(0,0,0,0.08); overflow: hidden;">

          <!-- Header -->
          <tr>
            <td style="background-color: #1d4ed8; padding: 28px 32px;">
              <p style="margin: 0; color: #bfdbfe; font-size: 12px; letter-spacing: 0.05em;">
                TREKKING MANAGEMENT APPLICATION
              </p>
              <h1 style="margin: 6px 0 0; color: #ffffff; font-size: 22px; font-weight: 700;">
                Monthly Activity Report
              </h1>
              <p style="margin: 6px 0 0; color: #93c5fd; font-size: 14px;">
                {month_label}
              </p>
            </td>
          </tr>

          <!-- Body -->
          <tr>
            <td style="padding: 32px;">

              <!-- Summary stats -->
              <h2 style="margin: 0 0 16px; font-size: 15px; font-weight: 700;
                          color: #111827; text-transform: uppercase; letter-spacing: 0.04em;">
                Summary
              </h2>

              <table width="100%" cellpadding="0" cellspacing="0"
                     style="border: 1px solid #e5e7eb; border-radius: 6px;
                            border-collapse: separate; border-spacing: 0; overflow: hidden;">
                <thead>
                  <tr style="background-color: #f9fafb;">
                    <th style="padding: 10px 14px; text-align: left; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb;">Metric</th>
                    <th style="padding: 10px 14px; text-align: center; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb;">Count</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb; font-size: 14px; color: #374151;">
                      Treks Conducted
                    </td>
                    <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;
                                text-align: center; font-size: 14px; font-weight: 700; color: #1d4ed8;">
                      {completed_treks}
                    </td>
                  </tr>
                  <tr>
                    <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb; font-size: 14px; color: #374151;">
                      Total Bookings
                    </td>
                    <td style="padding: 10px 14px; border-bottom: 1px solid #e5e7eb;
                                text-align: center; font-size: 14px; font-weight: 700; color: #1d4ed8;">
                      {total_bookings}
                    </td>
                  </tr>
                  <tr>
                    <td style="padding: 10px 14px; font-size: 14px; color: #374151;">
                      Unique Participants
                    </td>
                    <td style="padding: 10px 14px; text-align: center;
                                font-size: 14px; font-weight: 700; color: #1d4ed8;">
                      {total_participants}
                    </td>
                  </tr>
                </tbody>
              </table>

              <div style="height: 28px;"></div>

              <h2 style="margin: 0 0 16px; font-size: 15px; font-weight: 700;
                          color: #111827; text-transform: uppercase; letter-spacing: 0.04em;">
                Treks Conducted
              </h2>

              <table width="100%" cellpadding="0" cellspacing="0"
                     style="border: 1px solid #e5e7eb; border-radius: 6px;
                            border-collapse: separate; border-spacing: 0; overflow: hidden;">
                <thead>
                  <tr style="background-color: #f9fafb;">
                    <th style="padding: 10px 14px; text-align: left; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb; width: 36px;">#</th>
                    <th style="padding: 10px 14px; text-align: left; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb;">Trek Name</th>
                  </tr>
                </thead>
                <tbody>
                  {conducted_rows}
                </tbody>
              </table>

              <!-- Spacer -->
              <div style="height: 28px;"></div>

              <!-- Popular treks -->
              <h2 style="margin: 0 0 16px; font-size: 15px; font-weight: 700;
                          color: #111827; text-transform: uppercase; letter-spacing: 0.04em;">
                Most Booked Treks
              </h2>

              <table width="100%" cellpadding="0" cellspacing="0"
                     style="border: 1px solid #e5e7eb; border-radius: 6px;
                            border-collapse: separate; border-spacing: 0; overflow: hidden;">
                <thead>
                  <tr style="background-color: #f9fafb;">
                    <th style="padding: 10px 14px; text-align: left; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb; width: 36px;">#</th>
                    <th style="padding: 10px 14px; text-align: left; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb;">Trek Name</th>
                    <th style="padding: 10px 14px; text-align: center; font-size: 13px;
                                color: #6b7280; border-bottom: 1px solid #e5e7eb; width: 80px;">Bookings</th>
                  </tr>
                </thead>
                <tbody>
                  {popular_rows}
                </tbody>
              </table>

            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="background-color: #f9fafb; padding: 18px 32px; border-top: 1px solid #e5e7eb;">
              <p style="margin: 0; font-size: 12px; color: #9ca3af;">
                This report was generated by TMA on {date.today().strftime("%d %B %Y")}.
                It covers trek activity for {month_label}.
              </p>
            </td>
          </tr>

        </table>
        <!-- /Card container -->

      </td>
    </tr>
  </table>

</body>
</html>"""

    return month_label, html_body


@celery.task(name="tasks.send_monthly_report")
def send_monthly_report():
    """Scheduled task — runs on 1st of every month via Celery Beat.
    Sends the previous month's activity report to the admin."""

    # Task runs on the 1st, so yesterday is the last day of the previous month.
    today = date.today()
    first_of_this_month = today.replace(day=1)
    period_start = (first_of_this_month - timedelta(days=1)).replace(day=1)
    period_end   = first_of_this_month  # exclusive upper bound

    month_label, html_body = _build_monthly_report_html(period_start, period_end)

    admin = User.query.filter_by(role=UserRole.ADMIN).first()
    if not admin:
        return "No admin found"

    msg = Message(
        subject=f"Monthly Trekking Report — {month_label}",
        recipients=[admin.email],
        html=html_body,
    )

    mail.send(msg)
    return f"Monthly report for {month_label} sent to {admin.email}"


@celery.task(name="tasks.email_monthly_report_ondemand")
def email_monthly_report_ondemand(admin_id, month, year):
    """On-demand task — triggered by admin from the Reports page.
    Sends the activity report for the requested month/year to the admin."""

    period_start = date(year, month, 1)
    if month == 12:
        period_end = date(year + 1, 1, 1)
    else:
        period_end = date(year, month + 1, 1)

    month_label, html_body = _build_monthly_report_html(period_start, period_end)

    admin = db.session.get(User, admin_id)
    if not admin:
        return f"Admin {admin_id} not found"

    msg = Message(
        subject=f"Monthly Trekking Report — {month_label}",
        recipients=[admin.email],
        html=html_body,
    )
    mail.send(msg)
    return f"On-demand report for {month_label} sent to {admin.email}"


@celery.task(name="tasks.export_trekking_history")
def export_trekking_history(user_id):

    user = db.session.get(User, user_id)
    if not user:
        return f"User {user_id} not found"

    bookings = Booking.query.filter_by(user_id=user_id).all()

    # Use Python's csv module to write into an in-memory string buffer
    # io.StringIO is like a fake file in memory no actual file on disk
    output = io.StringIO()
    writer = csv.writer(output)

    # Header row
    writer.writerow([
        "User ID", "User Name", "Booking ID", "Trek Name", "Location",
        "Difficulty", "Start Date", "End Date", "Booking Date", "Booking Status"
    ])

    # One row per booking
    for b in bookings:
        writer.writerow([
            user.id,
            user.name,
            b.id,
            b.trek.name,
            b.trek.location,
            b.trek.difficulty.value,
            b.trek.start_date,
            b.trek.end_date,
            b.booking_date.date(),
            b.status.value,
        ])

    csv_content = output.getvalue()  # get the full CSV string

    msg = Message(
        subject="Your Trekking History Export",
        recipients=[user.email],
    )
    msg.body = (
        f"Hi {user.name},\n\n"
        f"Please find your trekking history attached as a CSV file.\n\n"
        f"TMA Team"
    )

    # Attach the CSV attach() takes (filename, mimetype, data)
    msg.attach(
        "trekking_history.csv",
        "text/csv",
        csv_content,
    )

    mail.send(msg)
    return f"CSV export sent to {user.email}"

@celery.task(name="tasks.export_admin_bookings")
def export_admin_bookings(admin_id):
    admin = db.session.get(User, admin_id)
    if not admin:
        return f"Admin {admin_id} not found"

    bookings = Booking.query.all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Booking ID", "Trekker", "Trek Name", "Booking Date", "Status"])
    for b in bookings:
        writer.writerow([
            b.id, b.user.name, b.trek.name,
            b.booking_date.date(), b.status.value,
        ])

    msg = Message(
        subject="Bookings Export",
        recipients=[admin.email],
        body="Please find all bookings attached.",
    )
    msg.attach("bookings.csv", "text/csv", output.getvalue())
    mail.send(msg)
    return f"Bookings CSV sent to {admin.email}"


@celery.task(name="tasks.export_admin_history")
def export_admin_history(admin_id):
    admin = db.session.get(User, admin_id)
    if not admin:
        return f"Admin {admin_id} not found"

    records = (
        db.session.query(Booking)
        .join(Trek, Booking.trek_id == Trek.id)
        .order_by(Trek.start_date.desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Booking ID", "Trekker", "Trek", "Location", "Start Date", "End Date", "Booking Status", "Trek Status"])
    for b in records:
        writer.writerow([
            b.id, b.user.name, b.trek.name, b.trek.location,
            b.trek.start_date, b.trek.end_date,
            b.status.value, b.trek.status.value,
        ])

    msg = Message(
        subject="Trekking History Export",
        recipients=[admin.email],
        body="Please find the full trekking history attached.",
    )
    msg.attach("trekking_history.csv", "text/csv", output.getvalue())
    mail.send(msg)
    return f"History CSV sent to {admin.email}"


@celery.task(name="tasks.export_admin_report")
def export_admin_report(admin_id):

    admin = db.session.get(User, admin_id)
    if not admin:
        return f"Admin {admin_id} not found"

    trek_counts = (
        db.session.query(Trek.difficulty, func.count(Trek.id))
        .group_by(Trek.difficulty)
        .all()
    )
    booking_counts = (
        db.session.query(Booking.status, func.count(Booking.id))
        .group_by(Booking.status)
        .all()
    )
    popular = (
        db.session.query(Trek.name, func.count(Booking.id))
        .join(Booking, Booking.trek_id == Trek.id)
        .group_by(Trek.id)
        .order_by(func.count(Booking.id).desc())
        .all()
    )

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow(["Trek Difficulty Breakdown"])
    writer.writerow(["Difficulty", "Count"])
    for difficulty, count in trek_counts:
        writer.writerow([difficulty.value.capitalize(), count])

    writer.writerow([])
    writer.writerow(["Booking Status Breakdown"])
    writer.writerow(["Status", "Count"])
    for status, count in booking_counts:
        writer.writerow([status.value.capitalize(), count])

    writer.writerow([])
    writer.writerow(["Popular Treks"])
    writer.writerow(["Trek Name", "Total Bookings"])
    for name, count in popular:
        writer.writerow([name, count])

    msg = Message(
        subject=f"Admin Report — {date.today()}",
        recipients=[admin.email],
        body="Please find the admin report summary attached.",
    )
    msg.attach("report.csv", "text/csv", output.getvalue())
    mail.send(msg)
    return f"Report CSV sent to {admin.email}"