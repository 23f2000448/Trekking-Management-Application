from celery.schedules import crontab

# This dict is imported into app.py to configure Beat
CELERYBEAT_SCHEDULE = {

    "daily-trek-reminders": {
        "task": "tasks.send_daily_reminders",
        "schedule": crontab(hour=8, minute=0),
    },

    "monthly-admin-report": {
        "task": "tasks.send_monthly_report",
        "schedule": crontab(day_of_month=1, hour=9, minute=0),
    },
}