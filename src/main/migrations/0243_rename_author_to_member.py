# src/main/migrations/0243_rename_author_to_member.py
# Step 1 of member-governance: rename AuthorPage -> MemberPage, AuthorsPage -> MembersIndexPage,
# AuthorPageCategory -> MemberPageCategory. Table/rows/content types are preserved by RenameModel.
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("main", "0242_backfill_record_numbers"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RenameModel(old_name="AuthorsPage", new_name="MembersIndexPage"),
        migrations.RenameModel(old_name="AuthorPage", new_name="MemberPage"),
        migrations.RenameModel(old_name="AuthorPageCategory", new_name="MemberPageCategory"),
        migrations.AlterModelOptions(
            name="memberpage",
            options={"verbose_name": "Member"},
        ),
        migrations.AlterModelOptions(
            name="membersindexpage",
            options={"verbose_name": "Members"},
        ),
        migrations.AlterField(
            model_name="memberpage",
            name="user",
            field=models.ForeignKey(
                blank=True,
                help_text="Link this member page to a user account",
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="member_pages",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AlterField(
            model_name="memberpagecategory",
            name="category",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="member_pages",
                to="main.category",
            ),
        ),
    ]
