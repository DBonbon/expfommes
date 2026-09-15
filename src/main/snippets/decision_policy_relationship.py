# src/main/snippets/decision_policy_relationship.py
from django.db import models
from django.utils.translation import gettext_lazy as _


RELATIONSHIP_TYPES = [
    ("adopts", _("Adopts")),
    ("approves", _("Approves")),
    ("amends", _("Amends")),
    ("repeals", _("Repeals")),
]


class DecisionPolicyRelationship(models.Model):
    decision = models.ForeignKey("main.DecisionPage", on_delete=models.CASCADE, related_name="affected_rules")
    policy = models.ForeignKey("main.PolicyPage", on_delete=models.CASCADE, related_name="affected_by_decisions")
    relationship_type = models.CharField(max_length=20, choices=RELATIONSHIP_TYPES)
    note = models.CharField(max_length=300, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["decision", "policy", "relationship_type"],
                name="unique_decision_policy_relationship",
            )
        ]
        verbose_name = _("Decision–policy relationship")
        verbose_name_plural = _("Decision–policy relationships")

    def __str__(self):
        return f"{self.decision.title} —[{self.get_relationship_type_display()}]→ {self.policy.title}"