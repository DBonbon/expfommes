# src/teki/management/commands/export_manifest.py
"""
Export a JSON manifest of every page type's exposed fields and every
StreamField block's declared fields, for the frontend-sync pipeline.

This command only describes backend truth — it has no knowledge of what
the frontend already consumes. Diffing against LazyContainers.js /
StreamField.js happens as a separate step, elsewhere.

Usage:
    manage.py export_manifest
    manage.py export_manifest --out=meta/upload/backend-manifest.json
"""
import inspect
import json
import os
from datetime import datetime, timezone

from django.core.management.base import BaseCommand
from django.utils.module_loading import import_string
from rest_framework import serializers as drf_serializers
from wagtail.fields import StreamField
from wagtail.models import Page, get_page_models

BASE_SERIALIZER_PATH = "main.pages.base_serializer.BasePageSerializer"


class Command(BaseCommand):
    help = "Export a JSON manifest of all page/block fields for the frontend-sync pipeline."

    def add_arguments(self, parser):
        parser.add_argument("--out", default="meta/upload/backend-manifest.json")

    def handle(self, *args, **options):
        base_serializer_cls = import_string(BASE_SERIALIZER_PATH)
        base_fields = list(base_serializer_cls.Meta.fields)

        pages = []
        seen_blocks = {}  # class name -> block instance, deduped across all pages

        for page_cls in get_page_models():
            if not getattr(page_cls, "is_creatable", True):
                # Excludes BasePage itself and any other abstract-ish base
                continue

            serializer_path = getattr(page_cls, "serializer_class", None)
            if not serializer_path:
                self.stderr.write(f"Skipping {page_cls.__name__}: no serializer_class")
                continue

            try:
                serializer_cls = import_string(serializer_path)
            except Exception as e:
                self.stderr.write(f"Could not import serializer for {page_cls.__name__}: {e}")
                continue

            fields_meta = list(getattr(serializer_cls.Meta, "fields", []))
            tail_fields = [f for f in fields_meta if f not in base_fields]
            declared = getattr(serializer_cls, "_declared_fields", {})

            page_entry = {
                "model": page_cls.__name__,
                "app_path": f"{page_cls.__module__}.{page_cls.__name__}",
                "serializer_path": serializer_path,
                "fields": [
                    self.describe_field(page_cls, serializer_cls, declared, name, seen_blocks)
                    for name in tail_fields
                ],
            }
            pages.append(page_entry)

        manifest = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "base_fields": base_fields,
            "pages": sorted(pages, key=lambda p: p["model"]),
            "blocks": [
                self.describe_block(cls_name, instance)
                for cls_name, instance in sorted(seen_blocks.items())
            ],
        }

        out_path = options["out"]
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, default=str)

        self.stdout.write(self.style.SUCCESS(
            f"Wrote manifest: {len(pages)} page types, {len(seen_blocks)} distinct blocks -> {out_path}"
        ))
        self.stdout.write(
            "Page component names (compare against frontend LazyContainers.js keys yourself, "
            "or upload this file for that diff):"
        )
        for p in manifest["pages"]:
            self.stdout.write(f"  - {p['model']}")

    # ------------------------------------------------------------------
    # Field description
    # ------------------------------------------------------------------

    def describe_field(self, page_cls, serializer_cls, declared, field_name, seen_blocks):
        if field_name in declared:
            drf_field = declared[field_name]

            if isinstance(drf_field, drf_serializers.SerializerMethodField):
                method = getattr(serializer_cls, f"get_{field_name}", None)
                return {
                    "name": field_name,
                    "kind": "method",
                    "note": self.summarize_method(method) if method else None,
                }

            # Explicitly declared but not a SerializerMethodField: either a
            # real model field re-declared for clarity, or a @property.
            model_field = self.get_model_field(page_cls, field_name)
            if model_field is not None:
                return self.describe_model_field(field_name, model_field, seen_blocks)
            return {
                "name": field_name,
                "kind": "computed",
                "note": f"declared as {drf_field.__class__.__name__}, no matching model field — likely a @property",
            }

        # Not declared on the serializer at all -> DRF auto-generates from the model field
        model_field = self.get_model_field(page_cls, field_name)
        if model_field is not None:
            return self.describe_model_field(field_name, model_field, seen_blocks)

        return {"name": field_name, "kind": "unknown", "note": "not found on serializer or model — verify manually"}

    def get_model_field(self, page_cls, field_name):
        try:
            return page_cls._meta.get_field(field_name)
        except Exception:
            return None

    def describe_model_field(self, field_name, model_field, seen_blocks):
        entry = {"name": field_name, "kind": "stored", "type": model_field.__class__.__name__}

        if isinstance(model_field, StreamField):
            child_blocks = getattr(model_field.stream_block, "child_blocks", {})
            entry["blocks"] = list(child_blocks.keys())
            for block_name, block_instance in child_blocks.items():
                seen_blocks.setdefault(block_instance.__class__.__name__, block_instance)
        elif getattr(model_field, "related_model", None) is not None:
            entry["related_model"] = model_field.related_model.__name__

        return entry

    def summarize_method(self, method):
        """First `return ...` line of a get_x() method — enough to spot the
        shape without dumping the whole method body into the manifest."""
        try:
            src = inspect.getsource(method)
        except (OSError, TypeError):
            return None
        for line in src.splitlines():
            stripped = line.strip()
            if stripped.startswith("return "):
                return stripped[:200]
        return None

    # ------------------------------------------------------------------
    # Block description
    # ------------------------------------------------------------------

    def describe_block(self, cls_name, block_instance):
        cls = block_instance.__class__
        override = "get_api_representation" in cls.__dict__

        entry = {"name": cls_name, "api_shape_override": override}

        child_blocks = getattr(block_instance, "child_blocks", None)
        if child_blocks:
            entry["fields"] = [
                {"name": cname, "type": cinst.__class__.__name__}
                for cname, cinst in child_blocks.items()
            ]

        return entry