# Django REST API Starter Template

A production-ready Django REST API starter template with JWT authentication via cookies, comprehensive testing, linting, and automated quality gates.

## Features

- ✅ **Django 5.0** with **Django REST Framework**
- 🔐 **JWT Authentication** via httpOnly cookies for enhanced security
- 🧪 **Comprehensive Testing** with pytest and 95% coverage threshold
- 📝 **Linting & Type Checking** with ruff, black, isort, and mypy
- 🎯 **API Documentation** with drf-spectacular (Swagger/ReDoc)
- 🔄 **CORS Support** for frontend integration
- 🎨 **Code Quality Gates** with Husky pre-commit hooks
- 📦 **Semantic Versioning** with automated version bumping
- 🐳 **Docker Ready** (optional)

## Quick Start

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements/dev.txt
npm install  # For Husky hooks
```

### 3. Setup Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 4. Initialize Database

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Authentication

- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login (sets JWT cookies)
- `POST /api/auth/logout/` - Logout (clears cookies)
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/me/` - Get current user info

### Core

- `GET /api/health/` - Health check endpoint

### Documentation

- `GET /api/docs/` - Swagger UI
- `GET /api/redoc/` - ReDoc UI
- `GET /api/schema/` - OpenAPI schema

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=backend --cov-report=html

# Run specific test file
pytest backend/authentication/tests/test_views.py
```

### Linting & Formatting

```bash
# Lint code
ruff check backend/

# Format code
black backend/
isort backend/

# Type checking
mypy backend/
```

### Git Hooks

The project uses Husky for automated quality gates:

- **pre-commit**: Runs linting, type checking, tests, and coverage checks
- **commit-msg**: Validates commit message format and auto-bumps version

### Commit Message Format

Follow conventional commits:

```text
feat: add new feature
fix: fix bug
docs: update documentation
style: format code
refactor: refactor code
perf: improve performance
test: add tests
chore: maintenance tasks
```

## Project Structure

```text
gherk-django-server/
├── backend/
│   ├── core/                   # Core app (health, version, auth)
│   │   ├── authentication.py   # Custom JWT cookie auth
│   │   ├── exceptions.py       # Custom exception handler
│   │   └── views.py           # Core views
│   └── authentication/         # Authentication app
│       ├── serializers.py     # DRF serializers
│       ├── views.py           # Auth views
│       └── tests/             # Tests
├── config/                     # Django configuration
│   ├── settings.py            # Main settings
│   └── urls.py                # URL configuration
├── requirements/               # Dependencies by environment
│   ├── base.txt               # Base dependencies
│   ├── dev.txt                # Development dependencies
│   └── prod.txt               # Production dependencies
├── scripts/                    # Utility scripts
│   ├── bump-version.sh        # Auto version bumping
│   ├── check_coverage.py      # Coverage validation
│   └── update_version.py      # Version synchronization
├── .husky/                     # Git hooks
└── pyproject.toml             # Python tooling config
```

## Configuration

### Environment Variables

See `.env.example` for all available configuration options:

- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode
- `ALLOWED_HOSTS` - Allowed hosts
- `CORS_ALLOWED_ORIGINS` - CORS origins
- `JWT_ACCESS_TOKEN_LIFETIME` - Access token lifetime (minutes)
- `JWT_REFRESH_TOKEN_LIFETIME` - Refresh token lifetime (minutes)
- `JWT_COOKIE_SECURE` - Use secure cookies (HTTPS only)
- `JWT_COOKIE_SAMESITE` - SameSite cookie attribute

## Security Features

### JWT Cookie Authentication

This template uses httpOnly cookies for JWT tokens instead of localStorage:

- **httpOnly**: Prevents XSS attacks
- **secure**: HTTPS only (in production)
- **SameSite**: CSRF protection
- **Automatic refresh**: Seamless token renewal

### CORS Configuration

Properly configured CORS with credentials support for frontend integration.

## Testing

The project maintains 95% code coverage with comprehensive tests:

- Unit tests for serializers
- Integration tests for API endpoints
- Authentication flow tests
- Cookie handling tests

## License

MIT
