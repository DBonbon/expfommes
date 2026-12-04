# src/teki/management/commands/export_manifest.py
"""
Export a JSON manifest of every page type's exposed fields and every
StreamField block's declared fields, for the frontend-sync pipeline.

This command only describes backend truth — it has no knowledge of what
the frontend already consumes. Diffing against LazyContainers.js /
StreamField.js happens as a separate step, elsewhere.

Usage:
    manage.py export_manifest           # write src/meta/upload/backend-manifest.json
    manage.py export_manifest --check   # fail if that file no longer matches the code
    manage.py export_manifest --out=PATH

The file is only rewritten when its content changes (generated_at alone does
not count), so re-running the sync does not create noise in git.
"""
import inspect
import json
from datetime import datetime, timezone

from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.utils.module_loading import import_string
from rest_framework import serializers as drf_serializers
from wagtail.fields import StreamField
from wagtail.models import Page, get_page_models

BASE_SERIALIZER_PATH = "main.pages.base_serializer.BasePageSerializer"
# src/ : commands -> management -> teki -> src
SRC_DIR = Path(__file__).resolve().parents[3]
DEFAULT_OUT = SRC_DIR / "meta" / "upload" / "backend-manifest.json"


class Command(BaseCommand):
    help = "Export a JSON manifest of all page/block fields for the frontend-sync pipeline."

    def add_arguments(self, parser):
        parser.add_argument("--out", default=str(DEFAULT_OUT))
        parser.add_argument(
            "--check", action="store_true",
            help="Write nothing; exit with an error if the saved manifest differs from the code.",
        )

    def handle(self, *args, **options):
        manifest = self.build_manifest()
        out_path = Path(options["out"])
        saved = self.read_saved(out_path)
        unchanged = saved is not None and self.comparable(saved) == self.comparable(manifest)

        if options["check"]:
            if unchanged:
                self.stdout.write(self.style.SUCCESS(f"Manifest up to date: {out_path}"))
                return
            raise CommandError(
                f"Backend manifest is out of date ({out_path}). "
                f"{self.describe_drift(saved, manifest)} "
                "Run src/scripts/sync-backend-context.sh (WSL) or .ps1, then run "
                "`npm run parity` in frontend/."
            )

        if unchanged:
            self.stdout.write(self.style.SUCCESS(f"Manifest unchanged: {out_path}"))
        else:
            out_path.parent.mkdir(parents=True, exist_ok=True)
            with open(out_path, "w", encoding="utf-8") as f:
                json.dump(manifest, f, indent=2, default=str)
                f.write("\n")
            self.stdout.write(self.style.SUCCESS(
                f"Wrote manifest: {len(manifest['pages'])} page types, "
                f"{len(manifest['blocks'])} distinct blocks -> {out_path}"
            ))

    # ------------------------------------------------------------------
    # Saved file comparison
    # ------------------------------------------------------------------

    @staticmethod
    def read_saved(path):
        if not path.exists():
            return None
        try:
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        except ValueError:
            return None

    @staticmethod
    def comparable(manifest):
        """The manifest without its timestamp, normalised through JSON."""
        data = {k: v for k, v in manifest.items() if k != "generated_at"}
        return json.loads(json.dumps(data, default=str))

    def describe_drift(self, saved, manifest):
        if saved is None:
            return "No saved manifest found."
        old = {p["model"]: p for p in self.comparable(saved).get("pages", [])}
        new = {p["model"]: p for p in self.comparable(manifest)["pages"]}
        parts = []
        added, removed = sorted(new.keys() - old.keys()), sorted(old.keys() - new.keys())
        changed = sorted(m for m in new.keys() & old.keys() if new[m] != old[m])
        if added:
            parts.append("New page types: " + ", ".join(added) + ".")
        if removed:
            parts.append("Removed page types: " + ", ".join(removed) + ".")
        if changed:
            parts.append("Changed page types: " + ", ".join(changed) + ".")
        if self.comparable(saved).get("blocks") != self.comparable(manifest)["blocks"]:
            parts.append("Blocks changed.")
        if self.comparable(saved).get("base_fields") != self.comparable(manifest)["base_fields"]:
            parts.append("Base fields changed.")
        return " ".join(parts) or "Format changed."

    # ------------------------------------------------------------------
    # Manifest construction
    # ------------------------------------------------------------------

    def build_manifest(self):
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
                # D-071: set in code; "" means no kind (DirectoryPage, nav-only).
                "page_kind": str(getattr(page_cls, "PAGE_KIND", "") or ""),
                "app_path": f"{page_cls.__module__}.{page_cls.__name__}",
                "serializer_path": serializer_path,
                "fields": [
                    self.describe_field(page_cls, serializer_cls, declared, name, seen_blocks)
                    for name in tail_fields
                ],
            }
            pages.append(page_entry)

        return {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "base_fields": base_fields,
            "pages": sorted(pages, key=lambda p: p["model"]),
            "blocks": [
                self.describe_block(cls_name, instance)
                for cls_name, instance in sorted(seen_blocks.items())
            ],
        }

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
            # block name as sent in the API ("cta") -> block class ("CTABlock")
            entry["block_classes"] = {
                name: inst.__class__.__name__ for name, inst in child_blocks.items()
            }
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