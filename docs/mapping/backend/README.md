# Backend Architecture Mapping - Fommes Project

This document provides a comprehensive mapping of the backend code structure for the Fommes project, a Django-based application built with Wagtail CMS and headless architecture for Next.js frontend integration.

## Table of Contents

1. [Overview](#overview)
2. [Project Architecture](#project-architecture)
3. [Directory Structure](#directory-structure)
4. [Core Components](#core-components)
5. [Data Flow](#data-flow)
6. [API Architecture](#api-architecture)
7. [Authentication & Authorization](#authentication--authorization)
8. [Content Management](#content-management)
9. [Workflow Patterns](#workflow-patterns)
10. [Development Guidelines](#development-guidelines)

## Overview

The Fommes backend is a Django application utilizing:
- **Wagtail CMS**: Content management and page modeling
- **Django REST Framework**: API endpoints for frontend communication
- **PostgreSQL with PostGIS**: Database with geographic extensions
- **Headless Architecture**: API-first approach for Next.js frontend
- **Multi-language Support**: Internationalization capabilities
- **Custom User Management**: Extended user model with roles

## Project Architecture

```
Backend Architecture
├── Django Core (src/)
│   ├── Main Application (main/)
│   ├── Configuration (teki/)
│   ├── Custom Apps (customuser/, customimage/, customdocument/)
│   ├── Utilities (utils/)
│   └── API Layer (nextjs/)
├── Static Assets (static/)
├── Media Files (media/)
└── Templates (templates/)
```

### Key Architectural Decisions

1. **Headless CMS**: Wagtail serves as a headless CMS, providing content via API endpoints
2. **Component-Based Pages**: Each page type has corresponding serializers for frontend consumption
3. **Multi-tenancy Ready**: Site-based content organization
4. **API-First Design**: All content accessible through REST API endpoints
5. **Extensible User Model**: Custom user model with role-based permissions

## Directory Structure

### `/src` - Main Application Directory

```
src/
├── manage.py                 # Django management script
├── requirements/             # Environment-specific dependencies
├── teki/                    # Main Django configuration package
├── main/                    # Core application logic
├── customuser/              # Custom user management
├── customimage/             # Custom image handling
├── customdocument/          # Custom document management
├── sitesettings/            # Site-wide settings
├── nextjs/                  # API layer for Next.js integration
├── fields/                  # Custom field definitions
├── utils/                   # Utility functions and helpers
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User-uploaded media files
└── templates/               # Django templates
```

## Core Components

### 1. Main Configuration (`/src/teki/`)

**Purpose**: Central Django configuration and routing

**Key Files**:
- `settings/base.py` - Base configuration settings
- `settings/local.py` - Development environment settings
- `settings/prod.py` - Production environment settings
- `urls.py` - Main URL routing configuration
- `wsgi.py` - WSGI application entry point

**Configuration Highlights**:
```python
# Multi-language support
WAGTAIL_I18N_ENABLED = True
WAGTAIL_CONTENT_LANGUAGES = [
    ('en', "English"),
    ('fr', "French"),
    ('he', "Hebrew"),
    ('de', "German"),
    ('jp', "Japanese"),
]

# Custom models
AUTH_USER_MODEL = "customuser.User"
WAGTAILIMAGES_IMAGE_MODEL = "customimage.CustomImage"
WAGTAILDOCS_DOCUMENT_MODEL = "customdocument.CustomDocument"
```

### 2. Main Application (`/src/main/`)

**Purpose**: Core business logic, page models, and content structure

**Structure**:
```
main/
├── models.py               # Model imports
├── pages/                  # Page type definitions
│   ├── base.py            # Base page class
│   ├── home.py            # Homepage model
│   ├── article.py         # Article page model
│   ├── auth/              # Authentication-related pages
│   └── *_serializer.py    # Page serializers for API
├── blocks/                # Wagtail StreamField blocks
├── views/                 # Django views
├── templates/             # HTML templates
├── migrations/            # Database migrations
└── tests/                 # Test files
```

**Base Page Architecture**:
```python
class BasePage(EnhancedPanelMixin, SeoMixin, Page):
    """
    Base class for all pages providing:
    - JSON API responses
    - Component-based frontend integration
    - SEO optimization
    - Enhanced admin panels
    """
```

### 3. Custom User Management (`/src/customuser/`)

**Purpose**: Extended user model with additional fields and role-based access

**Key Features**:
- Extended AbstractUser with profile fields
- Role-based permissions (regular_user, collaborator)
- Country and contact information
- Photo upload functionality

**Model Structure**:
```python
class User(AbstractUser):
    display_name = models.CharField(...)
    date_of_birth = models.DateField(...)
    address1/address2 = models.CharField(...)
    country = CountryField(...)
    mobile_phone = models.CharField(...)
    role = models.CharField(choices=ROLES, ...)
    photo = models.ImageField(...)
```

### 4. API Layer (`/src/nextjs/`)

**Purpose**: REST API endpoints for Next.js frontend communication

**Key API ViewSets**:
- `PageByPathAPIViewSet` - Serves pages by URL path
- `PagePreviewAPIViewSet` - Preview functionality
- `PasswordProtectedPageViewSet` - Password-protected content
- `LocaleListAPIViewSet` - Language/locale information
- `AuthPageAPIViewSet` - Authentication page serving

**API Routing**:
```python
api_router = WagtailAPIRouter("nextjs")
# Registered endpoints:
# - page_by_path
# - page_preview
# - password_protected_page
# - locales
# - auth_page
```

### 5. Utilities (`/src/utils/`)

**Purpose**: Shared utility functions and environment management

**Key Components**:
- `env.py` - Environment variable management
- `email.py` - Email utilities

## Data Flow

### Content Publishing Workflow

1. **Content Creation**
   ```
   Admin Panel → Wagtail Models → Database
   ```

2. **API Consumption**
   ```
   Frontend Request → API Router → Page ViewSet → Serializer → JSON Response
   ```

3. **Preview System**
   ```
   Admin Preview → PagePreview Model → Preview API → Frontend
   ```

### Request Flow Architecture

```
Frontend (Next.js)
    ↓ HTTP Request
API Router (nextjs/api.py)
    ↓ Route Resolution
Page ViewSet
    ↓ Model Query
Wagtail Page Model
    ↓ Serialization
Page Serializer
    ↓ JSON Response
Frontend Component
```

## API Architecture

### Endpoint Structure

**Base URL**: `/wt/api/nextjs/v1/`

**Key Endpoints**:
- `page_by_path/` - Main page serving endpoint
- `page_preview/` - Preview system
- `locales/` - Language information
- `auth_page/` - Authentication pages
- `password_protected_page/` - Protected content

### Response Format

```json
{
  "component_name": "HomePage",
  "component_props": {
    "title": "Page Title",
    "body": [...],
    "meta": {...}
  }
}
```

## Authentication & Authorization

### User Roles
- **regular_user**: Standard user access
- **collaborator**: Enhanced permissions for content contribution

### Authentication Methods
- Django session authentication
- Token-based authentication for API
- Password-protected pages

### Permission Structure
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
}
```

## Content Management

### Page Hierarchy
```
HomePage (Root)
├── DevIndexPage
├── ArticleIndexPage
├── AuthorsPage
├── AboutPage
├── ContactPage
├── CategoriesPage
├── DirectoryPage
├── FictionaryIndexPage
└── PlatformPage
```

### Content Blocks System
- **StreamField Architecture**: Flexible content composition
- **Reusable Blocks**: Modular content components
- **Rich Text with Footnotes**: Enhanced text editing
- **Media Integration**: Video and image blocks

### Multilingual Content
- Wagtail Localize integration
- Translation workflows
- Language-specific content paths

## Workflow Patterns

### Development Workflow
1. **Model Definition**: Create/modify Wagtail page models
2. **Serializer Creation**: Define API serializers for frontend
3. **Template Creation**: Admin panel templates (optional for headless)
4. **API Testing**: Verify endpoint responses
5. **Frontend Integration**: Connect with Next.js components

### Content Publishing Workflow
1. **Content Creation**: Admin creates content via Wagtail admin
2. **Preview**: Content preview through preview API
3. **Publication**: Content becomes available via main API
4. **Frontend Rendering**: Next.js consumes API and renders

### Deployment Workflow
1. **Environment Configuration**: Settings per environment
2. **Database Migration**: Schema updates
3. **Static File Collection**: Asset compilation
4. **Media File Sync**: User upload synchronization

## Development Guidelines

### Adding New Page Types
1. Create page model in `main/pages/`
2. Create corresponding serializer
3. Add to parent page's `subpage_types`
4. Create frontend component in Next.js

### API Extension
1. Create new ViewSet in `nextjs/api.py`
2. Register with `api_router`
3. Define URL patterns
4. Test endpoint responses

### Custom Field Development
1. Define fields in `fields/` directory
2. Register with Wagtail admin
3. Create serializer methods
4. Document usage patterns

### Environment Management
- Use environment variables for configuration
- Separate settings for each environment
- Secure secret management
- Database connection pooling

## Dependencies

### Core Dependencies
- Django 5.0.7
- Wagtail 6.1.3
- Django REST Framework
- PostgreSQL (with PostGIS)
- Python-dotenv

### Content Management
- wagtail-headless-preview
- wagtail-localize
- wagtail-footnotes
- wagtailmedia

### Additional Features
- django-countries
- django-cors-headers
- markdown & pygments
- boto3 (for S3 storage)

This mapping provides a comprehensive overview of the backend architecture, enabling developers to understand the codebase structure, data flows, and development patterns used in the Fommes project.