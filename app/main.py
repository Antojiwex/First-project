"""Flask application factory.

SECURITY:
- Debug mode is NEVER enabled (even in development)
- CORS is restricted to configured origins only
- All security headers are set
"""

import os

from flask import Flask, jsonify

from .config import config_by_name
from .database import init_db
from .routes import api


def create_app(config_name: str | None = None) -> Flask:
    """Create and configure the Flask application."""
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "production")

    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    # Register blueprints
    app.register_blueprint(api)

    # Security headers middleware
    @app.after_request
    def set_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Content-Security-Policy"] = "default-src 'self'"

        # Restrictive CORS — only allow configured origins
        origin = response.headers.get("Access-Control-Allow-Origin")
        if not origin:
            allowed = app.config.get("CORS_ORIGINS", [])
            request_origin = None
            from flask import request as req

            request_origin = req.headers.get("Origin")
            if request_origin and request_origin in allowed:
                response.headers["Access-Control-Allow-Origin"] = request_origin
                response.headers["Access-Control-Allow-Credentials"] = "true"
                response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE"
                response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"

        return response

    # Global error handlers — never leak stack traces
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def internal_error(error):
        # Log the actual error server-side, return generic message to client
        app.logger.error(f"Internal error: {error}")
        return jsonify({"error": "Internal server error"}), 500

    # Initialize database on first request
    with app.app_context():
        init_db()

    return app
