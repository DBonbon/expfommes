# API Architecture and Workflows

## API Overview

The Fommes backend implements a headless CMS architecture using Django REST Framework and Wagtail API. The API serves as the primary interface between the Django backend and the Next.js frontend.

## API Router Structure

### Base Configuration
```python
# Located in: src/nextjs/api.py
from wagtail.api.v2.router import WagtailAPIRouter

api_router = WagtailAPIRouter("nextjs")
```

**Base URL**: `/wt/api/nextjs/v1/`

## Core API Endpoints

### 1. Page by Path API (`page_by_path/`)
**Purpose**: Serves page content based on URL path

**Endpoint**: `GET /wt/api/nextjs/v1/page_by_path/?html_path={path}`

**Workflow**:
```
Request → Path Resolution → Site Detection → Page Routing → 
Restriction Check → Component Data Generation → JSON Response
```

**Key Features**:
- Multi-site support via host parameter
- Automatic language detection from path
- View restrictions handling (password, login, groups)
- Redirect handling for authentication

**Response Format**:
```json
{
  "component_name": "HomePage",
  "component_props": {
    "id": 1,
    "title": "Page Title",
    "meta": {...},
    "body": [...],
    "sections": [...]
  }
}
```

### 2. Page Preview API (`page_preview/`)
**Purpose**: Handles content preview for unpublished pages

**Endpoint**: `GET /wt/api/nextjs/v1/page_preview/?content_type={type}&token={token}`

**Workflow**:
```
Preview Token → Content Type Resolution → Page Preview Retrieval → 
Fake PK Assignment → Component Data Generation → JSON Response
```

**Use Cases**:
- Admin panel live preview
- Draft content review
- Content staging

### 3. Password Protected Page API (`password_protected_page/`)
**Purpose**: Handles password-protected content access

**Endpoint**: `POST /wt/api/nextjs/v1/password_protected_page/{restriction_id}/{page_id}/`

**Workflow**:
```
Password Submission → Form Validation → Session Marking → 
Page Content Access → Component Data Generation
```

**Security Features**:
- CSRF protection
- Session-based access tracking
- Form validation

### 4. Locale List API (`locales/`)
**Purpose**: Provides available language information

**Endpoint**: `GET /wt/api/nextjs/v1/locales/`

**Response**:
```json
[
  {
    "language_code": "en",
    "language_name": "English"
  },
  {
    "language_code": "fr", 
    "language_name": "French"
  }
]
```

### 5. Authentication Pages API (`auth_page/`)
**Purpose**: Serves authentication-related page components

**Endpoints**:
- `GET /wt/api/nextjs/v1/auth_page/login/`
- `GET /wt/api/nextjs/v1/auth_page/register/`
- `GET /wt/api/nextjs/v1/auth_page/profile/`

**Response Format**:
```json
{
  "componentName": "LoginPage",
  "componentProps": {}
}
```

### 6. External View Data API (`external_view_data/`)
**Purpose**: Handles special views like 404 pages

**Endpoint**: `GET /wt/api/nextjs/v1/external_view_data/{view_id}/`

**Supported Views**:
- `404` - Page not found handler

### 7. Redirect by Path API (`redirect_by_path/`)
**Purpose**: Handles URL redirects

**Endpoint**: `GET /wt/api/nextjs/v1/redirect_by_path/?html_path={path}`

**Response**:
```json
{
  "old_path": "/old-url/",
  "destination": "/new-url/",
  "is_permanent": true
}
```

### 8. Page Relative URLs API (`page_relative_urls/`)
**Purpose**: Lists all pages with their relative URLs

**Endpoint**: `GET /wt/api/nextjs/v1/page_relative_urls/`

**Use Cases**:
- Sitemap generation
- Navigation menu building
- SEO optimization

## Authentication API (`/wt/api/auth/`)

### User Authentication Endpoints
Located in: `src/customuser/urls.py`

**Available Endpoints**:
- User registration
- Login/logout
- Password reset
- Profile management
- Token authentication

**Integration**:
```python
# URL configuration
path("wt/api/auth/", include("customuser.urls")),
```

## Page Serialization Architecture

### Base Page Serializer Pattern
```python
# Location: src/main/pages/base_serializer.py
class BasePageSerializer(serializers.ModelSerializer):
    """
    Base serializer providing common fields:
    - SEO metadata
    - Page hierarchy
    - Component mapping
    """
```

### Page-Specific Serializers
Each page type has its own serializer:
- `HomePageSerializer` - Homepage content
- `ArticlePageSerializer` - Article content and metadata
- `ArticleIndexPageSerializer` - Article listings
- `AuthorPageSerializer` - Author profiles
- And more...

### Serialization Workflow
```
Wagtail Page Model → Page Serializer → Component Props → JSON API Response
```

## Content Blocks API Integration

### StreamField Serialization
StreamField blocks are automatically serialized to JSON format:

```python
# Block definition in pages
body = StreamField(HomePageStoryBlock(), use_json_field=True)

# Serialized output
{
  "body": [
    {
      "type": "paragraph",
      "value": "Content here...",
      "id": "block-id"
    }
  ]
}
```

### Block Types Support
- Rich Text Blocks
- Image Blocks
- Video Blocks (wagtailmedia)
- Embed Blocks
- Custom Content Blocks

## Multilingual API Support

### Language Detection
```python
# Automatic language detection from URL path
if getattr(settings, "WAGTAIL_I18N_ENABLED", False):
    language_from_path = translation.get_language_from_path(path)
    if language_from_path:
        # Route to translated content
        translated_root_page = root_page.get_translations(...)
```

### Locale-Specific Content
- Automatic language routing
- Translated page discovery
- Language-specific URLs

## Error Handling

### API Error Responses
```json
{
  "error": "Page not found",
  "status_code": 404,
  "details": {...}
}
```

### Security Error Handling
- Password protection redirects
- Authentication requirement redirects
- Permission denied responses

## Performance Optimization

### Caching Strategy
- Wagtail page caching
- API response caching
- Static asset optimization

### Query Optimization
- Select related for foreign keys
- Prefetch related for many-to-many
- Efficient serialization

## Development Workflow

### Adding New API Endpoints
1. Create ViewSet in `nextjs/api.py`
2. Define URL patterns
3. Register with `api_router`
4. Test endpoint responses

### Extending Page APIs
1. Modify page serializer
2. Update component props
3. Test frontend integration
4. Document changes

### Custom API Integration
```python
# Example custom endpoint
class CustomAPIViewSet(BaseAPIViewSet):
    def listing_view(self, request):
        # Custom logic here
        return Response(data)
    
    @classmethod
    def get_urlpatterns(cls):
        return [
            path("", cls.as_view({"get": "listing_view"}), name="listing"),
        ]

# Register endpoint
api_router.register_endpoint("custom", CustomAPIViewSet)
```

## Security Considerations

### CORS Configuration
```python
CORS_ALLOW_CREDENTIALS = True
CORS_ALLOWED_ORIGINS = [
    "http://localhost:8081",
    "http://localhost:3000"
]
```

### CSRF Protection
- Token-based CSRF for forms
- Trusted origins configuration
- Cookie security settings

### Authentication Integration
- Session authentication
- Token authentication
- Permission classes

This API architecture provides a robust, scalable foundation for the headless CMS implementation, ensuring efficient communication between the Django backend and Next.js frontend.