from flask import Flask, render_template
from flask_login import LoginManager

from config import Config
from database.db_connection import db, User

from routes.auth import auth
from routes.dashboard import dashboard


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Initialize login system
    login_manager = LoginManager()

    login_manager.login_view = "auth.login"

    login_manager.login_message_category = "warning"

    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register routes
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)

    @app.route("/")
    def index():
        return render_template("index.html")

    # Create tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)