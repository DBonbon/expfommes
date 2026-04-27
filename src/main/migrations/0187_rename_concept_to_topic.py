# main/migrations/0187_rename_concept_to_topic.py

from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        # Replace with your actual last migration:
        ('main', '0186_alter_articlepage_body_alter_conceptpage_body_and_more'),
    ]

    operations = [
        # 1. Rename the page model
        migrations.RenameModel(
            old_name='ConceptPage',
            new_name='TopicPage',
        ),

        # 2. Rename the relationship model
        migrations.RenameModel(
            old_name='ConceptRelationship',
            new_name='TopicRelationship',
        ),

        # 3. Rename FK fields on TopicRelationship
        migrations.RenameField(
            model_name='topicrelationship',
            old_name='from_concept',
            new_name='from_topic',
        ),
        migrations.RenameField(
            model_name='topicrelationship',
            old_name='to_concept',
            new_name='to_topic',
        ),

        # 4. Rename the unique constraint (drop old, add new)
        migrations.RemoveConstraint(
            model_name='topicrelationship',
            name='unique_concept_relationship',
        ),
        migrations.AddConstraint(
            model_name='topicrelationship',
            constraint=models.UniqueConstraint(
                fields=['from_topic', 'to_topic', 'relation_type'],
                name='unique_topic_relationship',
            ),
        ),

        # 5. Rename related_name on TaxonomyGroup FK
        # (no DB change needed — related_name is Python only)

        # 6. Add topic_type field to TopicPage
        migrations.AddField(
            model_name='topicpage',
            name='topic_type',
            field=models.CharField(
                max_length=20,
                choices=[
                    ('concept', 'Concept'),
                    ('application', 'Application'),
                    ('discussion', 'Discussion'),
                ],
                default='concept',
                blank=False,
                help_text='Type of topic: concept, application, or discussion.',
            ),
        ),

        # 7. Add topics M2M to each page model
        migrations.AddField(
            model_name='articlepage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='articlepage_set',
            ),
        ),
        migrations.AddField(
            model_name='sectionlandingpage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='sectionlandingpage_set',
            ),
        ),
        migrations.AddField(
            model_name='sectioncontentpage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='sectioncontentpage_set',
            ),
        ),
        migrations.AddField(
            model_name='toolpage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='toolpage_set',
            ),
        ),
        migrations.AddField(
            model_name='fictionarypage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='fictionarypage_set',
            ),
        ),
        migrations.AddField(
            model_name='fendapppage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='fendapppage_set',
            ),
        ),
        migrations.AddField(
            model_name='projectpage',
            name='topics',
            field=models.ManyToManyField(
                to='main.TopicPage',
                blank=True,
                related_name='projectpage_set',
            ),
        ),
    ]