from django.db import migrations
from django.db.models import Q

STEP = 4  # treebeard path segment length (Wagtail Page.steplen)


def backfill(apps, schema_editor):
    """Number every Domain/Policy that is live or was ever published, per parent,
    in the same order the old derived numbering used: (display_order, pk).
    Constitutional-level Domains (folders) get no number. Translations of a page
    take the number of their source (lowest pk in the translation family)."""
    Page = apps.get_model("wagtailcore", "Page")
    Counter = apps.get_model("main", "ReferenceCounter")
    parent_pk_by_path = dict(Page.objects.values_list("path", "pk"))
    translation_key = dict(Page.objects.values_list("pk", "translation_key"))

    for kind, model_name, skip_folders in (
        ("domain", "DomainPage", True),
        ("policy", "PolicyPage", False),
    ):
        Model = apps.get_model("main", model_name)
        rows = Model.objects.filter(
            Q(live=True) | Q(first_published_at__isnull=False)
        ).order_by("display_order", "pk")

        counts, numbers, parents = {}, {}, {}
        for row in rows:
            if skip_folders and row.is_constitutional_level:
                continue
            parent_pk = parent_pk_by_path.get(row.path[:-STEP], 0)
            counts[parent_pk] = counts.get(parent_pk, 0) + 1
            numbers[row.pk] = counts[parent_pk]
            parents[row.pk] = parent_pk

        canonical = {}
        for pk in sorted(numbers):
            canonical.setdefault(translation_key[pk], pk)
        for pk in list(numbers):
            numbers[pk] = numbers[canonical[translation_key[pk]]]

        for pk, n in numbers.items():
            Model.objects.filter(pk=pk).update(number=n)

        highest = {}
        for pk, n in numbers.items():
            highest[parents[pk]] = max(highest.get(parents[pk], 0), n)
        for parent_pk, last in highest.items():
            Counter.objects.update_or_create(
                scope=f"{kind}:{parent_pk}", defaults={"last_value": last}
            )


class Migration(migrations.Migration):

    dependencies = [
        ("main", "0239_stored_numbers"),
    ]

    operations = [
        migrations.RunPython(backfill, migrations.RunPython.noop),
    ]
