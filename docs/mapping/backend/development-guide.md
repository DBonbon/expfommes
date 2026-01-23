# Development and Deployment Guide

## Development Environment Setup

### Prerequisites
- Python 3.8+
- PostgreSQL with PostGIS
- Node.js (for frontend integration)
- Docker (optional but recommended)

### Local Development Setup

#### 1. Environment Configuration
```bash
# Create environment files
touch .env.local
```

**Required Environment Variables**:
```env
# Database Configuration
DATABASE_NAME=fommes_dev
DATABASE_USER=postgres
DATABASE_PASSWORD=your_password
DATABASE_HOST=localhost
DATABASE_PORT=5432

# Security
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Media and Static Files
MEDIA_PATH=/path/to/media
STATIC_PATH=/path/to/static

# Email Configuration (Development)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Frontend Integration
FRONTEND_URL=http://localhost:3000
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8081
CSRF_TRUSTED_ORIGINS=http://localhost:3000,http://localhost:8081
```

#### 2. Python Environment Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r src/requirements/local.txt
```

#### 3. Database Setup
```bash
# Create PostgreSQL database with PostGIS
createdb fommes_dev
psql -d fommes_dev -c "CREATE EXTENSION postgis;"

# Run migrations
cd src/
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

#### 4. Development Server
```bash
cd src/
python manage.py runserver 8000
```

### Development Tools Configuration

#### Testing Setup
```bash
# Run tests
pytest

# Run with coverage
pytest --cov=.

# Run specific test
pytest main/tests/test_pages.py
```

#### Code Quality Tools
```bash
# Type checking
mypy .

# Code formatting (if using black)
black .

# Linting (if using flake8)
flake8
```

## Project Structure for Development

### Key Development Files
```
src/
├── manage.py                 # Django management commands
├── requirements/
│   ├── base.txt             # Core dependencies
│   ├── local.txt            # Development dependencies
│   └── prod.txt             # Production dependencies
├── teki/settings/
│   ├── base.py              # Base settings
│   ├── local.py             # Development settings
│   └── prod.py              # Production settings
└── pytest.ini              # Test configuration
```

### Environment-Specific Settings

#### Development (`local.py`)
```python
from .base import *

DEBUG = True

# Database for development
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": "fommes_dev",
        "USER": "postgres",
        "PASSWORD": "password",
        "HOST": "localhost",
        "PORT": "5432",
    }
}

# Development-specific apps
INSTALLED_APPS += [
    "debug_toolbar",  # Django Debug Toolbar
]

MIDDLEWARE += [
    "debug_toolbar.middleware.DebugToolbarMiddleware",
]

# Email backend for development
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
```

## Testing Strategy

### Test Structure
```
tests/
├── test_models.py           # Model tests
├── test_views.py            # View tests
├── test_api.py              # API endpoint tests
├── test_serializers.py      # Serializer tests
└── test_integration.py      # Integration tests
```

### Test Categories

#### Unit Tests
- Model validation
- Serializer functionality
- Utility functions
- Custom field behavior

#### Integration Tests
- API endpoint responses
- Page rendering
- Authentication flows
- Content creation workflows

#### Factory Usage
```python
# Using factories for test data
from main.factories import HomePageFactory, UserFactory

def test_homepage_creation():
    homepage = HomePageFactory()
    assert homepage.title
    assert homepage.slug
```

### API Testing
```python
# Example API test
def test_page_by_path_api(client):
    response = client.get('/wt/api/nextjs/v1/page_by_path/?html_path=/')
    assert response.status_code == 200
    data = response.json()
    assert 'component_name' in data
    assert 'component_props' in data
```

## Deployment Architecture

### Production Configuration

#### Environment Variables (Production)
```env
# Security
DEBUG=False
SECRET_KEY=production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database
DATABASE_NAME=fommes_prod
DATABASE_USER=prod_user
DATABASE_PASSWORD=secure_password
DATABASE_HOST=db.yourdomain.com

# Static Files
STATIC_URL=/static/
STATIC_ROOT=/var/www/static/

# Media Files
MEDIA_URL=/media/
MEDIA_ROOT=/var/www/media/

# Email
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.yourdomain.com
EMAIL_PORT=587
EMAIL_USE_TLS=True

# Security Headers
SECURE_SSL_REDIRECT=True
SECURE_CONTENT_TYPE_NOSNIFF=True
```

#### Production Settings (`prod.py`)
```python
from .base import *

DEBUG = False

# Security settings
SECURE_SSL_REDIRECT = get_env_bool("SECURE_SSL_REDIRECT", default=True)
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Static files with WhiteNoise
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

# Database connection pooling
DATABASES["default"]["CONN_MAX_AGE"] = 60

# Sentry error tracking
if SENTRY_DSN:
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration
    
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[DjangoIntegration()],
        environment=SENTRY_ENVIRONMENT,
    )
```

### Docker Deployment

#### Dockerfile
```dockerfile
FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Install Python dependencies
COPY src/requirements/ /app/requirements/
RUN pip install -r requirements/prod.txt

# Copy project
COPY src/ /app/

# Collect static files
RUN python manage.py collectstatic --noinput

# Run migrations and start server
COPY docker-entrypoint.sh /app/
RUN chmod +x /app/docker-entrypoint.sh

EXPOSE 8000
CMD ["./docker-entrypoint.sh"]
```

#### Docker Compose (Production)
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DJANGO_SETTINGS_MODULE=teki.settings.prod
    volumes:
      - media_files:/app/media
      - static_files:/app/static
    depends_on:
      - db

  db:
    image: postgis/postgis:14-3.2
    environment:
      POSTGRES_DB: fommes_prod
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
  media_files:
  static_files:
```

### Deployment Workflow

#### CI/CD Pipeline
```yaml
# Example GitHub Actions workflow
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r src/requirements/test.txt
          pytest

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to server
        run: |
          # Deployment script
          ssh user@server 'cd /app && git pull && docker-compose up -d'
```

#### Manual Deployment Steps
1. **Backup Database**: `pg_dump fommes_prod > backup.sql`
2. **Update Code**: `git pull origin main`
3. **Install Dependencies**: `pip install -r requirements/prod.txt`
4. **Run Migrations**: `python manage.py migrate`
5. **Collect Static Files**: `python manage.py collectstatic`
6. **Restart Services**: `systemctl restart uwsgi nginx`

### Monitoring and Maintenance

#### Log Management
```python
# Logging configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': '/var/log/django/fommes.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

#### Performance Monitoring
- **Database Query Monitoring**: Django Debug Toolbar in development
- **Error Tracking**: Sentry integration
- **Performance Metrics**: Custom middleware for API response times
- **Health Checks**: `/wt/health-check/` endpoint

#### Backup Strategy
```bash
# Database backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
pg_dump -h localhost -U postgres fommes_prod > /backups/db_$DATE.sql

# Media files backup
rsync -av /var/www/media/ /backups/media_$DATE/
```

### Security Considerations

#### Production Security Checklist
- [ ] DEBUG set to False
- [ ] Secure SECRET_KEY
- [ ] HTTPS enforcement
- [ ] Secure cookie settings
- [ ] CORS properly configured
- [ ] Database access restricted
- [ ] Media files access control
- [ ] Regular security updates

#### Environment Security
- Use environment variables for secrets
- Separate database credentials per environment
- Implement proper user permissions
- Regular security audits
- Monitor for suspicious activity

This deployment guide ensures a robust, secure, and maintainable production environment for the Fommes project.