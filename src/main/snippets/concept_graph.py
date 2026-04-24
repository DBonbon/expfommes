# src/main/concept_graph.py
from django.db import models
from django.utils.translation import gettext_lazy as _


RELATION_TYPES = [
    # Causal / Mechanistic
    ("causes",          _("Causes")),
    ("caused_by",       _("Caused by")),
    ("reinforces",      _("Reinforces")),
    ("reinforced_by",   _("Reinforced by")),
    ("enables",         _("Enables")),
    ("enabled_by",      _("Enabled by")),
    ("inhibits",        _("Inhibits")),
    ("inhibited_by",    _("Inhibited by")),
    # Logical / Argumentative
    ("supports",        _("Supports")),
    ("supported_by",    _("Supported by")),
    ("contradicts",     _("Contradicts")),
    ("contradicted_by", _("Contradicted by")),
    ("is_prerequisite_for", _("Is prerequisite for")),
    ("requires",        _("Requires")),
    ("is_example_of",   _("Is example of")),
    ("exemplified_by",  _("Exemplified by")),
    ("is_exception_to", _("Is exception to")),
    ("has_exception",   _("Has exception")),
    # Structural / Compositional
    ("part_of",         _("Part of")),
    ("contains",        _("Contains")),
    ("derived_from",    _("Derived from")),
    ("source_of",       _("Source of")),
    ("generalizes",     _("Generalizes")),
    ("specializes",     _("Specializes")),
    # Social / Systemic
    ("legitimizes",     _("Legitimizes")),
    ("legitimized_by",  _("Legitimized by")),
    ("normalizes",      _("Normalizes")),
    ("normalized_by",   _("Normalized by")),
    ("challenges",      _("Challenges")),
    ("challenged_by",   _("Challenged by")),
    # Symmetric
    ("similar_to",      _("Similar to")),
    ("contrasts_with",  _("Contrasts with")),
    ("co_occurs_with",  _("Co-occurs with")),
    ("modeled_by",      _("Modeled by")),
    ("models",          _("Models")),
]

SYMMETRIC_RELATIONS = {"similar_to", "contrasts_with", "co_occurs_with"}

INVERSE_RELATIONS = {
    "causes":               "caused_by",
    "caused_by":            "causes",
    "reinforces":           "reinforced_by",
    "reinforced_by":        "reinforces",
    "enables":              "enabled_by",
    "enabled_by":           "enables",
    "inhibits":             "inhibited_by",
    "inhibited_by":         "inhibits",
    "supports":             "supported_by",
    "supported_by":         "supports",
    "contradicts":          "contradicted_by",
    "contradicted_by":      "contradicts",
    "is_prerequisite_for":  "requires",
    "requires":             "is_prerequisite_for",
    "is_example_of":        "exemplified_by",
    "exemplified_by":       "is_example_of",
    "is_exception_to":      "has_exception",
    "has_exception":        "is_exception_to",
    "part_of":              "contains",
    "contains":             "part_of",
    "derived_from":         "source_of",
    "source_of":            "derived_from",
    "generalizes":          "specializes",
    "specializes":          "generalizes",
    "legitimizes":          "legitimized_by",
    "legitimized_by":       "legitimizes",
    "normalizes":           "normalized_by",
    "normalized_by":        "normalizes",
    "challenges":           "challenged_by",
    "challenged_by":        "challenges",
    "similar_to":           "similar_to",
    "contrasts_with":       "contrasts_with",
    "co_occurs_with":       "co_occurs_with",
    "modeled_by":           "models",
    "models":               "modeled_by",
}

CONFIDENCE_LEVELS = [
    ("established",       _("Established")),
    ("working_hypothesis", _("Working hypothesis")),
    ("speculative",       _("Speculative")),
]

SCOPE_DOMAINS = [
    ("legal",        _("Legal")),
    ("social",       _("Social")),
    ("psychological", _("Psychological")),
    ("economic",     _("Economic")),
    ("linguistic",   _("Linguistic")),
    ("cross_domain", _("Cross-domain")),
]


class RelationshipScope(models.Model):
    """
    Optional context boundary for a relationship.
    Example: 'French constitutional law', 'Anglophone feminist theory'
    """
    name = models.CharField(max_length=200, unique=True)
    domain = models.CharField(
        max_length=30,
        choices=SCOPE_DOMAINS,
        default="cross_domain",
    )
    description = models.TextField(blank=True)

    class Meta:
        ordering = ["domain", "name"]
        verbose_name = _("Relationship scope")
        verbose_name_plural = _("Relationship scopes")

    def __str__(self):
        return f"{self.get_domain_display()} — {self.name}"

class ConceptRelationship(models.Model):
    """
    A single directed claim: from_concept → [relation_type] → to_concept.
    Inverse direction is derived at query time using INVERSE_RELATIONS.
    Symmetric types are stored once and served in both directions.
    """
    from_concept = models.ForeignKey(
        "main.ConceptPage",
        on_delete=models.CASCADE,
        related_name="outgoing_relationships",
    )
    to_concept = models.ForeignKey(
        "main.ConceptPage",
        on_delete=models.CASCADE,
        related_name="incoming_relationships",
    )
    relation_type = models.CharField(
        max_length=30,
        choices=RELATION_TYPES,
    )
    confidence = models.CharField(
        max_length=20,
        choices=CONFIDENCE_LEVELS,
        default="established",
    )
    scope = models.ForeignKey(
        RelationshipScope,
        null=True, blank=True,
        on_delete=models.SET_NULL,
        related_name="relationships",
    )
    note = models.CharField(
        max_length=300,
        blank=True,
        help_text=_("Optional context: 'via Bourdieu', 'contested in French law', etc."),
    )
    is_user_hypothesis = models.BooleanField(
        default=False,
        help_text=_("Flag your own synthesis as distinct from mapped existing theory."),
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["from_concept", "to_concept", "relation_type"],
                name="unique_concept_relationship",
            )
        ]
        ordering = ["relation_type", "from_concept"]
        verbose_name = _("Concept relationship")
        verbose_name_plural = _("Concept relationships")

    def __str__(self):
        return (
            f"{self.from_concept.title} "
            f"—[{self.get_relation_type_display()}]→ "
            f"{self.to_concept.title}"
        )

    def clean(self):
        from django.core.exceptions import ValidationError
        if (
            self.from_concept_id
            and self.to_concept_id
            and self.from_concept_id == self.to_concept_id
        ):
            raise ValidationError(
                {"to_concept": _("A concept cannot be related to itself.")}
            )