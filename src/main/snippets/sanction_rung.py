# src/main/snippets/sanction_rung.py
from django.db import models
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel


@register_snippet
class SanctionRung(models.Model):
    order = models.PositiveIntegerField(help_text="Position on the ladder, lowest = least severe")
    label = models.CharField(max_length=100, help_text="e.g. warning, posting_restriction")
    description = models.TextField(blank=True, help_text="Fill in when Enforcement & Appeals is drafted")

    panels = [
        FieldPanel("order"),
        FieldPanel("label"),
        FieldPanel("description"),
    ]

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.order}. {self.label}"