"""Application routes with security best practices.

SECURITY CHECKLIST applied to every endpoint:
- [ ] Authentication check (login_required or validate_api_key)
- [ ] Input validation before processing
- [ ] Parameterized database queries
- [ ] Appropriate HTTP status codes
- [ ] No sensitive data in responses
"""

from flask import Blueprint, jsonify, request, session

from .auth import generate_password_hash, check_password_hash, login_required, validate_api_key
from .database import create_item, create_user, find_user_by_username, get_user_items
from .validation import (
    ValidationError,
    validate_description,
    validate_email,
    validate_password,
    validate_title,
    validate_username,
)

api = Blueprint("api", __name__, url_prefix="/api")


@api.errorhandler(ValidationError)
def handle_validation_error(error):
    """Return validation errors as structured JSON."""
    return jsonify({"error": error.message, "field": error.field}), 400


# --- Public endpoints ---


@api.route("/health", methods=["GET"])
def health_check():
    """Public health check — no sensitive info exposed."""
    return jsonify({"status": "ok"}), 200


@api.route("/auth/register", methods=["POST"])
def register():
    """Register a new user with validated input."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    try:
        username = validate_username(data.get("username", ""))
        email = validate_email(data.get("email", ""))
        password = validate_password(data.get("password", ""))
    except ValidationError as e:
        return jsonify({"error": e.message, "field": e.field}), 400

    # Check if user already exists
    if find_user_by_username(username):
        return jsonify({"error": "Username already taken"}), 409

    password_hash = generate_password_hash(password)
    user_id = create_user(username, email, password_hash)

    # Do NOT return the password hash or other sensitive fields
    return jsonify({"id": user_id, "username": username}), 201


@api.route("/auth/login", methods=["POST"])
def login():
    """Authenticate a user and create a session."""
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    username = data.get("username", "")
    password = data.get("password", "")

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    user = find_user_by_username(username)

    # Use constant-time comparison and generic error message
    # to prevent username enumeration
    if not user or not check_password_hash(user["password_hash"], password):
        return jsonify({"error": "Invalid credentials"}), 401

    session["user_id"] = user["id"]
    return jsonify({"message": "Logged in", "username": user["username"]}), 200


@api.route("/auth/logout", methods=["POST"])
@login_required
def logout():
    """Destroy the user session."""
    session.clear()
    return jsonify({"message": "Logged out"}), 200


# --- Protected endpoints ---


@api.route("/items", methods=["GET"])
@login_required
def list_items():
    """List items belonging to the authenticated user."""
    from flask import g

    items = get_user_items(g.current_user_id)
    return jsonify({"items": items}), 200


@api.route("/items", methods=["POST"])
@login_required
def create_new_item():
    """Create a new item with validated input."""
    from flask import g

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    try:
        title = validate_title(data.get("title", ""))
        description = validate_description(data.get("description"))
    except ValidationError as e:
        return jsonify({"error": e.message, "field": e.field}), 400

    item_id = create_item(g.current_user_id, title, description)
    return jsonify({"id": item_id, "title": title, "description": description}), 201


# --- API-key-protected endpoint (for external integrations) ---


@api.route("/external/items", methods=["GET"])
@validate_api_key
def external_list_items():
    """External endpoint protected by API key."""
    # This would typically query all items or items for a service account
    return jsonify({"items": [], "message": "Use user-scoped endpoints for user data"}), 200
