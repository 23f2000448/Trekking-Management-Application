import os
from dotenv import load_dotenv
from flask import Flask
from flask_jwt_extended import JWTManager
from flask_mail import Mail
from models import db
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.trekker import trekker_bp
from celery_app import make_celery
from celery_beat_schedule import CELERYBEAT_SCHEDULE


load_dotenv()

mail = Mail()

def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
    app.config["JWT_SECRET_KEY"] = os.environ.get("SECRET_KEY")
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config["MAIL_SERVER"] = "localhost"
    app.config["MAIL_PORT"] = "1025"
    app.config["MAIL_USE_TLS"] = False
    app.config["MAIL_USE_SSL"] = False
    app.config["MAIL_DEFAULT_SENDER"] = "tma@trekking.com"

    db.init_app(app)
    JWTManager(app)
    mail.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(staff_bp)
    app.register_blueprint(trekker_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()
celery = make_celery(app)
celery.conf.beat_schedule = CELERYBEAT_SCHEDULE
celery.conf.broker_connection_retry_on_startup = True
celery.conf.timezone = "Asia/Kolkata"
celery.conf.include = ["tasks"]

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug)