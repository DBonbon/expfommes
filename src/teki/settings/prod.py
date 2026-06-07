"""
Write prod settings here, or override base settings
"""
import sentry_sdk
from sentry_sdk import configure_scope
from sentry_sdk.integrations.django import DjangoIntegration

from teki.settings.base import *  # NOQA

INSTALLED_APPS = INSTALLED_APPS + [
    "storages",
]

DEBUG = False

DATABASES["default"]["CONN_MAX_AGE"] = int(
    get_env("DATABASE_CONN_MAX_AGE", default="60")
)

CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.db.DatabaseCache",
        "LOCATION": "cache_table",
    },
    "renditions": {
        "BACKEND": "django.core.cache.backends.db.DatabaseCache",
        "LOCATION": "cache_table_rendition",
        "TIMEOUT": 600,
        "OPTIONS": {
            "MAX_ENTRIES": 1000,
        },
    },
}

MIDDLEWARE = [
    *MIDDLEWARE[:1],
    "whitenoise.middleware.WhiteNoiseMiddleware",
    *MIDDLEWARE[1:],
]

STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

# Enable caching of templates in production environment
TEMPLATES[0]["OPTIONS"]["loaders"] = [  # type: ignore[index]
    (
        "django.template.loaders.cached.Loader",
        [
            "django.template.loaders.filesystem.Loader",
            "django.template.loaders.app_directories.Loader",
        ],
    )
]

# This ensures that Django will be able to detect a secure connection
# properly on Heroku.
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

# Prevent Man in the middle attacks with HTTP Strict Transport Security
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_PRELOAD = True
SECURE_HSTS_INCLUDE_SUBDOMAINS = True

# Block content that appears to be an XSS attack in certain browsers
SECURE_BROWSER_XSS_FILTER = True

# Use a secure cookie for the session cookie
SESSION_COOKIE_SECURE = True

# Use a secure cookie for the CSRF cookie
CSRF_COOKIE_SECURE = True

# Email notification url
WAGTAILADMIN_BASE_URL = "https://fommes.org"

#email

# Sentry
SENTRY_DSN = get_env("SENTRY_DSN", required=True)
SENTRY_ENVIRONMENT = "prod"

sentry_sdk.init(
    dsn=SENTRY_DSN,
    release=APP_VERSION,
    environment=SENTRY_ENVIRONMENT,
    integrations=[DjangoIntegration()],
    traces_sample_rate=0.1,
)

# Add sentry to logging
with configure_scope() as scope:
    scope.level = "error"

#CORS
if not FRONTEND_URL:
    FRONTEND_URL = "http://localhost:8081"

if not CORS_ALLOWED_ORIGINS or CORS_ALLOWED_ORIGINS == [""]:
    CORS_ALLOWED_ORIGINS = ["http://localhost:8081", "http://localhost:3000"]

if not CSRF_COOKIE_SAMESITE:
    CSRF_COOKIE_SAMESITE = "Lax"

if CSRF_COOKIE_HTTPONLY is None:
    CSRF_COOKIE_HTTPONLY = False

if not CSRF_TRUSTED_ORIGINS or CSRF_TRUSTED_ORIGINS == [""]:
    CSRF_TRUSTED_ORIGINS = ["http://localhost:8081", "http://localhost:3000",]

#email
# Email config fallback logic — only override if base.py left them empty
if not EMAIL_BACKEND:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

if not EMAIL_HOST:
    EMAIL_HOST = 'smtp.example.com'

if not EMAIL_PORT:
    EMAIL_PORT = 587

if EMAIL_USE_TLS is None:
    EMAIL_USE_TLS = True

if not EMAIL_HOST_USER:
    EMAIL_HOST_USER = ''

if not EMAIL_HOST_PASSWORD:
    EMAIL_HOST_PASSWORD = ''

if not DEFAULT_FROM_EMAIL:
    DEFAULT_FROM_EMAIL = 'noreply@example.com'

# S3 media storage - MODERN DJANGO 4.2+ SYNTAX
STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}

# Keep all your existing AWS settings
AWS_STORAGE_BUCKET_NAME = get_env("AWS_STORAGE_BUCKET_NAME", required=True)
AWS_S3_REGION_NAME = get_env("AWS_S3_REGION_NAME", default="eu-north-1")
AWS_S3_ADDRESSING_STYLE = "virtual"
AWS_S3_FILE_OVERWRITE = False
AWS_DEFAULT_ACL = None
AWS_QUERYSTRING_AUTH = False
AWS_S3_OBJECT_PARAMETERS = {
    'CacheControl': 'public, max-age=31536000, immutable',
}
MEDIA_URL = f"https://{AWS_STORAGE_BUCKET_NAME}.s3.{AWS_S3_REGION_NAME}.amazonaws.com/"

for var in ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_STORAGE_BUCKET_NAME"]:
    if not get_env(var):
        raise RuntimeError(f"{var} is required for S3 storage in production.")