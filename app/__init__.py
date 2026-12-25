from flask import Flask, jsonify
from app.config import Config
from app.routes import main


def create_app(config_class=Config):
    # Create the Flask application
    app = Flask(__name__)

    # Load the selected configuration
    app.config.from_object(config_class)

    # Application homepage
    @app.route("/")
    def home():
        return "Automated Resume Screener & Career Matcher API is running!"

    # Register versioned API routes
    app.register_blueprint(main, url_prefix="/api/v1")

    # Handle invalid URLs
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "The requested resource was not found."
        }), 404

    @app.errorhandler(413)
    def file_too_large(error):
        return jsonify({
            "status": "error",
            "message": "File is too large. Maximum allowed size is 5 MB."
        }), 413
        
    return app