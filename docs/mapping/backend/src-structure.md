# src/ Folder Structure Analysis

## Directory Overview

The `src/` directory contains the main Django application code organized into several key modules:

```
src/
├── manage.py                     # Django management script
├── docker-entrypoint.sh          # Docker container entry point
├── Dockerfile                    # Docker container configuration
├── uwsgi.ini                     # uWSGI server configuration
├── mypy.ini                      # Type checking configuration
├── pyproject.toml                # Python project configuration
├── pytest.ini                   # Test configuration
├── requirements/                 # Environment-specific dependencies
├── coverage/                     # Code coverage reports
├── htmlcov/                      # HTML coverage reports
├── .coverage                     # Coverage data file
├── .coveragerc                   # Coverage configuration
├── .pytest_cache/                # Pytest cache
├── media/                        # User-uploaded media files
├── static/                       # Static assets (CSS, JS, images)
├── scripts/                      # Management and utility scripts
└── [Application Modules]/        # Core Django applications
```

## Core Application Modules

### 1. `teki/` - Main Configuration Package
**Purpose**: Django project configuration and settings management

```
teki/
├── __init__.py
├── context_processors.py        # Template context processors
├── test_runner.py               # Custom test runner
├── urls.py                      # Main URL configuration
├── wagtail_hooks.py             # Wagtail admin customizations
├── wsgi.py                      # WSGI application entry point
├── settings/                    # Environment-specific settings
│   ├── __init__.py
│   ├── base.py                  # Base configuration
│   ├── local.py                 # Development settings
│   ├── prod.py                  # Production settings
│   ├── stage.py                 # Staging settings
│   └── test.py                  # Test settings
├── locale/                      # Translation files
├── management/                  # Custom Django management commands
├── static/                      # Project-specific static files
└── templates/                   # Base templates
```

### 2. `main/` - Core Application Logic
**Purpose**: Primary business logic, page models, and content management

```
main/
├── __init__.py
├── models.py                    # Model imports aggregator
├── mixins.py                    # Reusable model mixins
├── serializers.py               # API serializers
├── pages/                       # Wagtail page models
│   ├── __init__.py
│   ├── base.py                  # Base page class with API integration
│   ├── home.py                  # Homepage model
│   ├── article.py               # Article page model
│   ├── article_index.py         # Article listing page
│   ├── about.py                 # About page model
│   ├── contact.py               # Contact page model
│   ├── author.py                # Author profile page
│   ├── authors.py               # Authors listing page
│   ├── categories.py            # Categories page
│   ├── directory.py             # Directory page
│   ├── platform.py              # Platform page
│   ├── fictionary.py            # Fiction content page
│   ├── fictionary_index.py      # Fiction listing page
│   ├── dev.py                   # Development content page
│   ├── dev_index.py             # Development listing page
│   ├── utility.py               # Utility page
│   ├── auth/                    # Authentication-related pages
│   └── *_serializer.py          # Individual page serializers
├── blocks/                      # Wagtail StreamField blocks
│   ├── __init__.py
│   └── blocks.py                # Content blocks definition
├── views/                       # Django views
│   ├── error_500.py             # Custom 500 error handler
│   └── page_not_found.py        # Custom 404 handler
├── templates/                   # HTML templates
├── migrations/                  # Database migration files
├── middlewares/                 # Custom middleware
├── factories/                   # Test data factories
└── tests/                       # Test files
```

### 3. `customuser/` - User Management
**Purpose**: Extended user model with additional profile information

```
customuser/
├── __init__.py
├── admin.py                     # Admin interface customization
├── models.py                    # Custom User model
├── serializers.py               # User API serializers
├── urls.py                      # User-related URL patterns
├── views.py                     # User management views
├── migrations/                  # User model migrations
└── templates/                   # User-specific templates
```

### 4. `customimage/` - Image Management
**Purpose**: Custom image model extending Wagtail's image functionality

```
customimage/
├── __init__.py
├── [model files]                # Custom image model implementation
└── migrations/                  # Image model migrations
```

### 5. `customdocument/` - Document Management
**Purpose**: Custom document model extending Wagtail's document functionality

```
customdocument/
├── __init__.py
├── [model files]                # Custom document model implementation
└── migrations/                  # Document model migrations
```

### 6. `sitesettings/` - Site Configuration
**Purpose**: Site-wide settings and configuration management

```
sitesettings/
├── __init__.py
├── admin.py                     # Settings admin interface
├── apps.py                      # App configuration
├── models.py                    # Site settings models
├── serializers.py               # Settings API serializers
├── factories.py                 # Test factories
├── tests.py                     # Unit tests
└── migrations/                  # Settings migrations
```

### 7. `nextjs/` - API Layer
**Purpose**: REST API endpoints for Next.js frontend integration

```
nextjs/
├── __init__.py
├── api.py                       # API router and viewsets
├── factories.py                 # API test factories
└── tests/                       # API tests
```

### 8. `fields/` - Custom Field Definitions
**Purpose**: Custom Django and Wagtail field implementations

```
fields/
├── __init__.py
└── [custom field implementations]
```

### 9. `utils/` - Utility Functions
**Purpose**: Shared utility functions and helpers

```
utils/
├── __init__.py
├── env.py                       # Environment variable management
├── email.py                     # Email utilities
└── tests/                       # Utility tests
```

## Key Configuration Files

### Application Configuration
- `manage.py` - Django management script with environment loading
- `pyproject.toml` - Python project metadata and tool configuration
- `uwsgi.ini` - Production server configuration

### Testing & Quality
- `pytest.ini` - Test runner configuration
- `mypy.ini` - Type checking configuration
- `.coveragerc` - Code coverage settings

### Environment & Dependencies
- `requirements/` - Environment-specific dependency files
  - `base.txt` - Core dependencies
  - `local.txt` - Development dependencies
  - `prod.txt` - Production dependencies
  - `stage.txt` - Staging dependencies
  - `test.txt` - Testing dependencies

### Docker Configuration
- `Dockerfile` - Container build instructions
- `docker-entrypoint.sh` - Container startup script

## Data Storage Directories

### Static Files (`static/`)
- CSS stylesheets
- JavaScript files
- Images and icons
- Compiled frontend assets

### Media Files (`media/`)
- User-uploaded images
- Documents and files
- Generated thumbnails
- User profile photos

## Module Interdependencies

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│    teki/    │───▶│    main/     │───▶│   nextjs/   │
│ (config)    │    │ (core logic) │    │ (API layer) │
└─────────────┘    └──────────────┘    └─────────────┘
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐    ┌──────────────┐    ┌─────────────┐
│customuser/  │    │sitesettings/ │    │   utils/    │
│(auth)       │    │(site config) │    │(utilities)  │
└─────────────┘    └──────────────┘    └─────────────┘
       │                   │
       ▼                   ▼
┌─────────────┐    ┌──────────────┐
│customimage/ │    │customdocument│
│(media)      │    │(documents)   │
└─────────────┘    └──────────────┘
```

## Development Workflow

1. **Core Configuration** (`teki/`) - Set up Django settings and routing
2. **Model Development** (`main/pages/`) - Define content models
3. **API Serialization** (`main/pages/*_serializer.py`) - Create API interfaces
4. **API Endpoints** (`nextjs/api.py`) - Expose endpoints for frontend
5. **Custom Features** (`customuser/`, `fields/`) - Extend base functionality
6. **Utilities** (`utils/`) - Add shared functionality

This structure supports a headless CMS architecture where Wagtail manages content and provides APIs for a Next.js frontend, while maintaining clear separation of concerns and modularity.