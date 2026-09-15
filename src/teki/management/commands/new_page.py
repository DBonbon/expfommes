# src/teki/management/commands/new_page.py
import os
import re

from django.core.management.base import BaseCommand
from django.template.loader import render_to_string


class Command(BaseCommand):
    """
    Create a stub page with a page model, serializer, test and factory.

    Examples:

        manage.py new_page --name=News
        manage.py new_page --name=MemberHome --dir=member_section
    """

    def add_arguments(self, parser):
        parser.add_argument("--name", required=True)
        parser.add_argument("--dir", required=False)

    def handle(self, *args, **options):
        name = options["name"]
        subdir = options.get("dir")

        if name.endswith("Page"):
            name = name[:-4]

        file_name = get_snake_from_pascal_case(name)

        module_path = f".{subdir}" if subdir else ""

        context = {
            "name": name,
            "file_name": file_name,
            "module_path": module_path,
        }

        self.add_page(context, subdir=subdir)
        self.add_serializer(context, subdir=subdir)
        self.add_test(file_name)
        self.add_factory(file_name)

    # --------------------------------------------------
    # PAGE
    # --------------------------------------------------

    def add_page(self, context, to_app="main", subdir=None):
        pages_path = os.path.join(to_app, "pages")
        if subdir:
            pages_path = os.path.join(pages_path, subdir)

        os.makedirs(pages_path, exist_ok=True)

        page_file = os.path.join(
            pages_path,
            f"{context['file_name']}.py"
        )

        init_file = os.path.join(pages_path, "__init__.py")

        if os.path.exists(page_file):
            self.stdout.write(f"Did not create {page_file} (already exists)")
            return False

        if not os.path.exists(init_file):
            open(init_file, "a").close()

        with open(init_file, "a") as f:
            f.write(f"from .{context['file_name']} import *  # NOQA\n")
            f.write(f"from .{context['file_name']}_serializer import *  # NOQA\n")

        self.create_file(
            page_file,
            "commands/new_page/page.py.tpl",
            context,
        )

    # --------------------------------------------------
    # SERIALIZER
    # --------------------------------------------------

    def add_serializer(self, context, to_app="main", subdir=None):
        serializer_path = os.path.join(to_app, "pages")
        if subdir:
            serializer_path = os.path.join(serializer_path, subdir)

        os.makedirs(serializer_path, exist_ok=True)

        serializer_file = os.path.join(
            serializer_path,
            f"{context['file_name']}_serializer.py"
        )

        if os.path.exists(serializer_file):
            self.stdout.write(f"Did not create {serializer_file} (already exists)")
            return False

        self.create_file(
            serializer_file,
            "commands/new_page/serializer.py.tpl",
            context,
        )

    # --------------------------------------------------
    # TEST
    # --------------------------------------------------

    def add_test(self, file_name, to_app="main"):
        test_path = os.path.join(to_app, "tests")
        os.makedirs(test_path, exist_ok=True)

        test_file = os.path.join(
            test_path,
            f"test_{file_name}_page.py"
        )

        if os.path.exists(test_file):
            self.stdout.write(f"Did not create {test_file} (already exists)")
            return False

        self.create_file(
            test_file,
            "commands/new_page/test.py.tpl",
            {"name": file_name},
        )

    # --------------------------------------------------
    # FACTORY
    # --------------------------------------------------

    def add_factory(self, file_name, to_app="main"):
        factory_path = os.path.join(to_app, "factories")
        os.makedirs(factory_path, exist_ok=True)

        factory_file = os.path.join(
            factory_path,
            f"{file_name}_page.py"
        )

        if os.path.exists(factory_file):
            self.stdout.write(f"Did not create {factory_file} (already exists)")
            return False

        self.create_file(
            factory_file,
            "commands/new_page/factory.py.tpl",
            {"name": file_name},
        )

    # --------------------------------------------------
    # FILE CREATION
    # --------------------------------------------------

    def create_file(self, file_path, template, context):
        with open(file_path, "w") as f:
            content = render_to_string(template, context)
            f.write(content)

        self.stdout.write(f"Created {file_path}")


def get_snake_from_pascal_case(pascal_string: str) -> str:
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", pascal_string).lower()