# src/documentation/apps.py
from django.apps import AppConfig


class DocumentationConfig(AppConfig):
    """Backend documentation tooling. No models, URLs or migrations."""

    name = "documentation"
    verbose_name = "Documentation"