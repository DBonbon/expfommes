from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel

from main.snippets.rule_category import RuleCategory


@register_snippet
class RuleSubsection(models.Model):
    category = models.ForeignKey(RuleCategory, on_delete=models.CASCADE, related_name="subsections")
    label = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=10, help_text="Gap-based — determines the middle number, e.g. '3' in '1.3.2'")

    panels = [
        FieldPanel("category"),
        FieldPanel("label"),
        FieldPanel("order"),
    ]

    class Meta:
        ordering = ["category__order", "order"]

    def __str__(self):
        return f"{self.category.label} — {self.label}"