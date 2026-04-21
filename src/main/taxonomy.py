from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel, PageChooserPanel
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet, SnippetViewSetGroup
from django_extensions.db.fields import AutoSlugField
from wagtail.snippets.models import register_snippet
from wagtail.fields import RichTextField

class TaxonomyGroup(models.Model):
    name = models.CharField(max_length=100)
    slug = AutoSlugField(populate_from='name', editable=True)
    description = RichTextField(blank=True)

    panels = [FieldPanel('name'), FieldPanel('slug'), FieldPanel('description')]

    class Meta:
        ordering = ['name']
        verbose_name = _("Taxonomy Group")
        verbose_name_plural = _("Taxonomy Groups")

    def __str__(self):
        return self.name


class TaxonomyItem(models.Model):
    group = models.ForeignKey(
        TaxonomyGroup,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='items'
    )
    name = models.CharField(max_length=100)
    slug = AutoSlugField(populate_from='name', editable=True)
    icon = models.CharField(max_length=100, blank=True)
    description = RichTextField(blank=True)
    color = models.CharField(max_length=20, blank=True)
    hub_page = models.ForeignKey(
        'wagtailcore.Page',
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name='+'
    )

    panels = [
        FieldPanel('group'),
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('icon'),
        FieldPanel('description'),
        FieldPanel('color'),
        PageChooserPanel('hub_page'),
    ]

    class Meta:
        ordering = ['group__name', 'name']
        unique_together = [('group', 'slug')]
        verbose_name = _("Taxonomy Item")
        verbose_name_plural = _("Taxonomy Items")

    def __str__(self):
        return f"{self.group.name} / {self.name}" if self.group else self.name


# Wagtail admin registration
class TaxonomyGroupViewSet(SnippetViewSet):
    model = TaxonomyGroup
    icon = "folder-open-inverse"
    list_display = ['name', 'slug']

class TaxonomyItemViewSet(SnippetViewSet):
    model = TaxonomyItem
    icon = "tag"
    list_display = ['name', 'group', 'slug']
    list_filter = ['group']

class TaxonomyViewSetGroup(SnippetViewSetGroup):
    items = (TaxonomyGroupViewSet, TaxonomyItemViewSet)
    menu_label = "Taxonomy"
    menu_icon = "tag"
    menu_order = 300

register_snippet(TaxonomyViewSetGroup)