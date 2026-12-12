
import os
import logging

from flask import Flask, render_template, jsonify
from flask_login import LoginManager

from config import Config
from database.db_connection import db, User

from routes.auth import auth
from routes.dashboard import dashboard
from routes.skills import skills_bp
from routes.roadmap import roadmap_bp
from routes.analytics import analytics_bp
from routes.career import career_bp


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)


def create_app():

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Security settings
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    app.config["SESSION_COOKIE_SECURE"] = (
        os.getenv("FLASK_ENV") == "production"
    )

    # Initialize database
    db.init_app(app)

    # Initialize Flask Login
    login_manager = LoginManager()

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"

    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register all blueprints
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(skills_bp)
    app.register_blueprint(roadmap_bp)
    app.register_blueprint(analytics_bp)
    app.register_blueprint(career_bp)

    # Home page
    @app.route("/")
    def index():
        return render_template("index.html")

    # Health check
    @app.route("/health")
    def health_check():
        return jsonify({
            "status": "healthy",
            "application": "SkillGraph AI",
            "version": "1.0.0"
        }), 200

    # 404 Error
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "Page not found"
        }), 404

    # 500 Error
    @app.errorhandler(500)
    def internal_error(error):
        logger.exception("Internal server error")

        return jsonify({
            "status": "error",
            "message": "Internal server error"
        }), 500

    # Create database tables
    with app.app_context():
        db.create_all()

    return app


# Create application
app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
