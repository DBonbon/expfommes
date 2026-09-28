"""
src/documentation/management/commands/ensure_documentation_collection.py

Idempotent — creates the "Documentation" image collection if it doesn't
already exist, does nothing if it does. Safe to run repeatedly, in any
environment (local or prod), same as any other one-off script in this
project's Render workflow.

Usage:
    python manage.py ensure_documentation_collection
"""
from django.core.management.base import BaseCommand
from wagtail.models import Collection


class Command(BaseCommand):
    help = "Ensures the 'Documentation' image collection exists (idempotent)."

    COLLECTION_NAME = "Documentation"

    def handle(self, *args, **options):
        if Collection.objects.filter(name=self.COLLECTION_NAME).exists():
            self.stdout.write(f'"{self.COLLECTION_NAME}" collection already exists — nothing to do.')
            return
        root = Collection.get_first_root_node()
        root.add_child(name=self.COLLECTION_NAME)
        self.stdout.write(self.style.SUCCESS(f'Created "{self.COLLECTION_NAME}" collection.'))
