import os

from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_cors import CORS
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()

from config.database import db
from models import entities
from routes import register_blueprints


def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "sqlite:///educonnect.db",
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "development-only-secret")

    db.init_app(app)

    origins = os.getenv("CORS_ORIGINS", "http://localhost:3000")
    CORS(app, resources={r"/api/*": {"origins": [origin.strip() for origin in origins.split(",")]}})

    register_blueprints(app)

    with app.app_context():
        db.create_all()

    @app.errorhandler(SQLAlchemyError)
    def handle_database_error(error):
        app.logger.error("Database error: %s", error)
        return jsonify({"error": "Erro interno de persistencia"}), 500

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
