from django.db import migrations
from django.db.models import F, Q

STEP = 4  # treebeard path segment length (Wagtail Page.steplen)


def backfill(apps, schema_editor):
    """Number every Decision/Mandate/Specification (per body) and Initiative (per
    specification) that is live or was ever published. Decisions are ordered by
    decision_date then pk; the others by pk (creation order). Translations share the
    number of their source (lowest pk in the translation family)."""
    Page = apps.get_model("wagtailcore", "Page")
    Unit = apps.get_model("main", "GovUnitPage")
    Counter = apps.get_model("main", "ReferenceCounter")
    pk_by_path = dict(Page.objects.values_list("path", "pk"))
    unit_pk_by_path = dict(Unit.objects.values_list("path", "pk"))
    translation_key = dict(Page.objects.values_list("pk", "translation_key"))

    def body_pk(path):
        # nearest GovUnitPage ancestor (0 = no body)
        for k in range(len(path) // STEP - 1, 0, -1):
            pk = unit_pk_by_path.get(path[: k * STEP])
            if pk:
                return pk
        return 0

    def parent_pk(path):
        return pk_by_path.get(path[:-STEP], 0)

    for kind, model_name, scope_of, order in (
        ("decision", "DecisionPage", body_pk, (F("decision_date").asc(nulls_last=True), "pk")),
        ("mandate", "MandatePage", body_pk, ("pk",)),
        ("specification", "SpecificationPage", body_pk, ("pk",)),
        ("initiative", "InitiativePage", parent_pk, ("pk",)),
    ):
        Model = apps.get_model("main", model_name)
        rows = Model.objects.filter(
            Q(live=True) | Q(first_published_at__isnull=False)
        ).order_by(*order)

        counts, numbers, scopes = {}, {}, {}
        for row in rows:
            scope = scope_of(row.path)
            counts[scope] = counts.get(scope, 0) + 1
            numbers[row.pk] = counts[scope]
            scopes[row.pk] = scope

        canonical = {}
        for pk in sorted(numbers):
            canonical.setdefault(translation_key[pk], pk)
        for pk in list(numbers):
            numbers[pk] = numbers[canonical[translation_key[pk]]]

        for pk, n in numbers.items():
            Model.objects.filter(pk=pk).update(number=n)

        highest = {}
        for pk, n in numbers.items():
            highest[scopes[pk]] = max(highest.get(scopes[pk], 0), n)
        for scope, last in highest.items():
            Counter.objects.update_or_create(
                scope=f"{kind}:{scope}", defaults={"last_value": last}
            )


class Migration(migrations.Migration):

    dependencies = [
        ("main", "0241_stored_numbers_records"),
    ]

    operations = [
        migrations.RunPython(backfill, migrations.RunPython.noop),
    ]
