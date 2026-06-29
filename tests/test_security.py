"""Security-focused tests verifying protective measures are in place."""

import os

# Set required env vars before importing app
os.environ.setdefault("SECRET_KEY", "test-secret-key-not-for-production")
os.environ.setdefault("FLASK_ENV", "testing")

import pytest  # noqa: E402

from app.main import create_app  # noqa: E402


@pytest.fixture
def client(tmp_path):
    """Create a test client with a temporary database."""
    os.environ["DATABASE_URL"] = f"sqlite:///{tmp_path / 'test.db'}"
    app = create_app("testing")
    with app.test_client() as client:
        yield client


class TestAuthentication:
    """Verify authentication checks are enforced."""

    def test_protected_endpoint_requires_auth(self, client):
        """Protected endpoints return 401 without authentication."""
        response = client.get("/api/items")
        assert response.status_code == 401

    def test_cannot_create_item_without_auth(self, client):
        """Cannot create items without being logged in."""
        response = client.post(
            "/api/items", json={"title": "test", "description": "test"}
        )
        assert response.status_code == 401

    def test_login_with_wrong_password(self, client):
        """Login fails with invalid credentials."""
        response = client.post(
            "/api/auth/login", json={"username": "nouser", "password": "wrong"}
        )
        assert response.status_code == 401
        # Verify generic error message (no username enumeration)
        data = response.get_json()
        assert "Invalid credentials" in data["error"]


class TestInputValidation:
    """Verify input validation rejects malicious/invalid input."""

    def test_register_rejects_empty_username(self, client):
        response = client.post(
            "/api/auth/register",
            json={"username": "", "email": "a@b.com", "password": "longpassword123"},
        )
        assert response.status_code == 400

    def test_register_rejects_sql_in_username(self, client):
        """SQL injection attempt in username is rejected by validation."""
        response = client.post(
            "/api/auth/register",
            json={
                "username": "'; DROP TABLE users; --",
                "email": "hack@evil.com",
                "password": "longpassword123",
            },
        )
        assert response.status_code == 400

    def test_register_rejects_short_password(self, client):
        response = client.post(
            "/api/auth/register",
            json={"username": "validuser", "email": "a@b.com", "password": "short"},
        )
        assert response.status_code == 400

    def test_register_rejects_invalid_email(self, client):
        response = client.post(
            "/api/auth/register",
            json={"username": "validuser", "email": "not-an-email", "password": "longpassword123"},
        )
        assert response.status_code == 400


class TestSecurityHeaders:
    """Verify security headers are set on all responses."""

    def test_security_headers_present(self, client):
        response = client.get("/api/health")
        assert response.headers.get("X-Content-Type-Options") == "nosniff"
        assert response.headers.get("X-Frame-Options") == "DENY"
        assert "max-age" in response.headers.get("Strict-Transport-Security", "")
        assert response.headers.get("Content-Security-Policy") == "default-src 'self'"


class TestCORS:
    """Verify CORS is restrictive."""

    def test_cors_rejects_unknown_origin(self, client):
        """Requests from unknown origins don't get CORS headers."""
        response = client.get(
            "/api/health", headers={"Origin": "https://evil.com"}
        )
        assert "Access-Control-Allow-Origin" not in response.headers


class TestNoDebugEndpoints:
    """Verify no debug/diagnostic endpoints are exposed."""

    def test_no_debug_info_endpoint(self, client):
        """Common debug paths return 404."""
        for path in ["/debug", "/debug/info", "/_debug", "/api/debug"]:
            response = client.get(path)
            assert response.status_code == 404, f"{path} should not exist"

    def test_health_endpoint_no_sensitive_info(self, client):
        """Health endpoint doesn't leak config or env vars."""
        response = client.get("/api/health")
        data = response.get_json()
        assert "SECRET_KEY" not in str(data)
        assert "DATABASE_URL" not in str(data)
        assert "password" not in str(data).lower()
