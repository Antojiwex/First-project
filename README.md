# First-project

A secure Flask REST API scaffold demonstrating security best practices.

## Security Practices

This project demonstrates protection against common vulnerabilities:

| Vulnerability | Mitigation |
|---|---|
| Hardcoded secrets | All secrets loaded from environment variables (`SECRET_KEY`, `API_KEY`) |
| SQL injection | All queries use parameterized placeholders (`?`) — never string concatenation |
| Unvalidated input | Every endpoint validates and sanitizes input before processing |
| Insecure dependencies | Pinned versions in `requirements.txt`; audit with `pip-audit` |
| Overly permissive CORS | Origins restricted to explicit allowlist via `CORS_ORIGINS` env var |
| Exposed debug endpoints | `DEBUG=False` always; no debug/diagnostic routes exist |
| Missing auth checks | Protected endpoints use `@login_required` or `@validate_api_key` decorators |
| Weak password storage | PBKDF2-SHA256 with 600k iterations and random salt |
| Information leakage | Generic error messages; no stack traces in responses; security headers set |

## Quick Start

```bash
# 1. Clone and set up environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with real values (generate SECRET_KEY with: python -c "import secrets; print(secrets.token_hex(32))")

# 3. Run tests
pytest tests/ -v

# 4. Run the app (development)
export FLASK_ENV=development
source .env  # or use python-dotenv
gunicorn app.main:create_app() --bind 0.0.0.0:8000
```

## Project Structure

```
app/
├── __init__.py
├── main.py          # Application factory with security headers
├── config.py        # Environment-based configuration
├── auth.py          # Authentication decorators and password hashing
├── database.py      # Parameterized database queries
├── validation.py    # Input validation utilities
└── routes.py        # API endpoints with auth + validation
tests/
└── test_security.py # Security-focused test suite
```

## Security Checklist for New Endpoints

Before adding any new endpoint, verify:

1. Authentication decorator applied (`@login_required` or `@validate_api_key`)
2. All input validated using functions from `validation.py`
3. Database queries use parameterized placeholders only
4. Response does not leak sensitive data (no password hashes, internal IDs, stack traces)
5. Appropriate HTTP status codes returned
