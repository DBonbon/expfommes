# src/customuser/apps.py
from django.apps import AppConfig


class CustomuserConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'customuser'
    verbose_name = 'Custom User'

    def ready(self):
        """Import signals when the app is ready."""
        import customuser.signals  # noqa