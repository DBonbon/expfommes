from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel


@register_snippet
class RuleCategory(models.Model):
    label = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=10, help_text="Gap-based (10, 20, 30...) — determines the leading number, e.g. '1' in '1.3.2'")

    panels = [
        FieldPanel("label"),
        FieldPanel("slug"),
        FieldPanel("description"),
        FieldPanel("order"),
    ]

    class Meta:
        verbose_name_plural = "Rule Categories"
        ordering = ["order", "label"]

    def __str__(self):
        return self.label