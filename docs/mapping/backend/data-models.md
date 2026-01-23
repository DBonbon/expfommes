# Data Models and Database Schema

## Database Architecture Overview

The Fommes project uses PostgreSQL with PostGIS extensions, providing robust data storage with geographic capabilities. The database schema is designed around Wagtail CMS patterns with custom extensions.

## Database Configuration

```python
# Located in: src/teki/settings/base.py
DATABASES = {
    "default": {
        "ENGINE": "django.contrib.gis.db.backends.postgis",
        "NAME": get_env("DATABASE_NAME", required=True),
        "USER": get_env("DATABASE_USER", required=True),
        "PASSWORD": get_env("DATABASE_PASSWORD", required=True),
        "HOST": get_env("DATABASE_HOST", required=True),
        "PORT": int(get_env("DATABASE_PORT", default="5432")),
    }
}
```

## Core Model Architecture

### 1. Custom User Model (`customuser.User`)

**Purpose**: Extended user model with additional profile information and role-based access

**Location**: `src/customuser/models.py`

```python
class User(AbstractUser):
    # Profile Information
    display_name = models.CharField(max_length=30, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    
    # Address Information
    address1 = models.CharField(max_length=1024, blank=True, null=True)
    address2 = models.CharField(max_length=1024, blank=True, null=True)
    zip_code = models.CharField(max_length=12, blank=True, null=True)
    city = models.CharField(max_length=1024, blank=True, null=True)
    country = CountryField(blank=True, null=True)
    
    # Contact Information
    mobile_phone = models.CharField(max_length=17, blank=True, null=True)
    
    # Role-based Access
    role = models.CharField(
        choices=[('regular_user', 'Regular_user'), ('collaborator', 'Collaborator')],
        max_length=50,
        default='regular_user'
    )
    
    # Additional Fields
    additional_information = models.CharField(max_length=4096, blank=True, null=True)
    photo = models.ImageField(upload_to='photos/', default='photos/default-user-avatar.png')
```

**Key Features**:
- Extends Django's AbstractUser
- International phone number validation
- Country selection with django-countries
- Role-based permissions system
- Photo upload with default avatar

### 2. Page Models Architecture

**Base Page Class** (`main.pages.base.BasePage`)

**Location**: `src/main/pages/base.py`

```python
class BasePage(EnhancedPanelMixin, SeoMixin, Page):
    """
    Base class for all pages providing:
    - JSON API responses via serve() method
    - Component-based frontend integration
    - SEO optimization through SeoMixin
    - Enhanced admin panels
    """
    
    is_creatable = False
    show_in_menus_default = True
    serializer_class = "main.pages.BasePageSerializer"
    
    def serve(self, request, *args, **kwargs):
        """Override to return JSON for API consumption"""
        json = self.get_component_data({"request": request})
        return JsonResponse(json)
```

### 3. Content Page Models

#### HomePage (`main.pages.home.HomePage`)
```python
class HomePage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, null=True)
    body = StreamField(HomePageStoryBlock(), use_json_field=True, default=list)
    sections = StreamField(HomePageStoryBlock(), use_json_field=True, default=list)
    
    subpage_types = [
        'DevIndexPage', 'ArticleIndexPage', 'AuthorsPage',
        'AboutPage', 'ContactPage', 'CategoriesPage',
        'DirectoryPage', 'FictionaryIndexPage', 'PlatformPage'
    ]
```

#### Article Pages
- **ArticlePage**: Individual article content
- **ArticleIndexPage**: Article listing and filtering
- **Categories management**: Article categorization

#### Author System
- **AuthorPage**: Individual author profiles
- **AuthorsPage**: Author directory and listings

#### Content Organization
- **DevPage/DevIndexPage**: Development-related content
- **FictionaryPage/FictionaryIndexPage**: Fiction content management
- **UtilityPage**: Utility and tool pages

### 4. Custom Media Models

#### Custom Image Model (`customimage.CustomImage`)
**Purpose**: Extended image model with additional metadata

**Features**:
- Enhanced image processing
- Additional metadata fields
- Custom admin interface
- API serialization support

#### Custom Document Model (`customdocument.CustomDocument`)
**Purpose**: Extended document management

**Features**:
- Document categorization
- Access control
- Version management
- API integration

### 5. Site Settings Model (`sitesettings`)

**Purpose**: Site-wide configuration and settings

**Location**: `src/sitesettings/models.py`

**Features**:
- Global site configuration
- Contact information
- Social media links
- Theme settings
- API exposure through serializers

## StreamField and Content Blocks

### Block Architecture
**Location**: `src/main/blocks/blocks.py`

**Available Block Types**:
```python
# Text Content
- RichTextBlock
- RichTextBlockWithFootnotes  # Enhanced with footnote support
- CharBlock
- TextBlock

# Media Blocks
- ImageChooserBlock
- VideoChooserBlock (wagtailmedia)
- EmbedBlock

# Structural Blocks
- StructBlock
- ListBlock
- StreamBlock

# Custom Blocks
- HomePageStoryBlock  # Homepage-specific content blocks
- BodyBlock          # General body content
```

### Content Composition
```python
# Example StreamField usage
body = StreamField([
    ('paragraph', RichTextBlock()),
    ('image', ImageChooserBlock()),
    ('video', VideoChooserBlock()),
    ('embed', EmbedBlock()),
    ('code', CodeBlock()),
], use_json_field=True)
```

## Internationalization Schema

### Locale Management
```python
# Wagtail Localize integration
WAGTAIL_I18N_ENABLED = True
WAGTAIL_CONTENT_LANGUAGES = [
    ('en', "English"),
    ('fr', "French"), 
    ('he', "Hebrew"),
    ('de', "German"),
    ('jp', "Japanese"),
]
```

### Translation Workflow
- **Locale Model**: Built-in Wagtail locale management
- **Translation Tree**: Page hierarchy per language
- **Synchronized Fields**: Content synchronization across languages
- **API Locale Support**: Language-specific API endpoints

## Media and File Storage

### Media Configuration
```python
MEDIA_URL = "/wt/media/"
MEDIA_ROOT = get_env("MEDIA_PATH", required=True)

# Wagtail Media Support
WAGTAILMEDIA = {
    "MEDIA_MODEL": "wagtailmedia.Media",
    "AUDIO_EXTENSIONS": ["aac", "aiff", "flac", "m4a", "mp3", "ogg", "wav"],
    "VIDEO_EXTENSIONS": ["avi", "h264", "m4v", "mkv", "mov", "mp4", "webm"],
}
```

### File Storage Strategy
- **Local Development**: File system storage
- **Production**: S3/CloudStorage integration (via django-storages)
- **Image Processing**: Multiple rendition sizes
- **Document Management**: Secure document access

## Database Relationships

### Content Hierarchy
```
Site (Wagtail Core)
├── HomePage (Root Page)
│   ├── ArticleIndexPage
│   │   └── ArticlePage (Multiple)
│   ├── AuthorsPage
│   │   └── AuthorPage (Multiple)
│   ├── DevIndexPage
│   │   └── DevPage (Multiple)
│   └── [Other Index Pages...]
```

### User Relationships
```
User (Custom)
├── Created Pages (ForeignKey)
├── Authored Articles (ForeignKey)
├── Profile Information (OneToOne implied)
└── Media Uploads (ForeignKey)
```

### Media Relationships
```
Page Models
├── Featured Images (ForeignKey to CustomImage)
├── Body Images (via StreamField ImageBlocks)
├── Documents (ForeignKey to CustomDocument)
└── Video Content (via wagtailmedia)
```

## Migration Strategy

### Migration Files Organization
```
migrations/
├── 0001_initial.py          # Initial model creation
├── 0002_add_fields.py       # Field additions
├── 0003_streamfield_data.py # StreamField data migration
└── 0004_localization.py     # I18n setup
```

### Data Migration Patterns
- **Content Migration**: StreamField format updates
- **User Data Migration**: Profile field additions
- **Localization Migration**: Content translation setup
- **Media Migration**: File path updates

## Performance Considerations

### Database Optimization
- **Indexes**: Strategic index placement on frequently queried fields
- **Query Optimization**: Select/prefetch related usage
- **Connection Pooling**: PostgreSQL connection management
- **Caching**: Page and query result caching

### StreamField Optimization
- **JSON Field Usage**: Native PostgreSQL JSON support
- **Block Rendering**: Efficient block-to-HTML conversion
- **Image Renditions**: Lazy loading and multiple sizes

## Backup and Data Management

### Database Backup Strategy
- **Regular Backups**: Automated PostgreSQL dumps
- **Media Backup**: Separate media file backup
- **Migration Versioning**: Database schema version control

### Data Import/Export
- **Content Export**: Wagtail page export functionality
- **User Data Export**: GDPR compliance exports
- **Media Migration**: Asset transfer between environments

This database schema provides a solid foundation for content management, user interaction, and media handling while maintaining flexibility for future expansion and internationalization needs.