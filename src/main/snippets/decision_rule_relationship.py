from django.db import models
from django.utils.translation import gettext_lazy as _


RELATIONSHIP_TYPES = [
    ("adopts", _("Adopts")),
    ("approves", _("Approves")),
    ("amends", _("Amends")),
    ("repeals", _("Repeals")),
]


class DecisionRuleRelationship(models.Model):
    decision = models.ForeignKey("main.DecisionPage", on_delete=models.CASCADE, related_name="affected_rules")
    rule = models.ForeignKey("main.RulePage", on_delete=models.CASCADE, related_name="affected_by_decisions")
    relationship_type = models.CharField(max_length=20, choices=RELATIONSHIP_TYPES)
    note = models.CharField(max_length=300, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["decision", "rule", "relationship_type"],
                name="unique_decision_rule_relationship",
            )
        ]
        verbose_name = _("Decision–rule relationship")
        verbose_name_plural = _("Decision–rule relationships")

    def __str__(self):
        return f"{self.decision.title} —[{self.get_relationship_type_display()}]→ {self.rule.title}"