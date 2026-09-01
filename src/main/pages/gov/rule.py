# src/main/pages/rules/rule.py
from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from modelcluster.fields import ParentalKey
from modelcluster.contrib.taggit import ClusterTaggableManager
from taggit.models import TaggedItemBase
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.fields import StreamField, RichTextField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel
from main.pages.base import BasePage
from main.snippets.sanction_rung import SanctionRung
from main.blocks.rule_blocks import CrossLinkBlock, RuleExampleBlock, PublicCommentPeriodBlock
from wagtail_footnotes.blocks import RichTextBlockWithFootnotes


TIER_CHOICES = [(0, "0 — Constitutive"), (1, "1 — Principle"), (2, "2 — Rule"), (3, "Rule (Legal Basis)"), (4, "4 — Guideline / Procedure")]
BINDINGNESS_CHOICES = [("must", "Must"), ("should", "Should"), ("may", "May")]
APPLIES_TO_CHOICES = [
    ("article", "Article"), ("comment", "Comment"), ("image", "Image"),
    ("title", "Title"), ("bio", "Bio"), ("monetized_post", "Monetized Post"), ("all", "All"),
]
AUDIENCE_SCOPE_CHOICES = [
    ("all_users", "All Users"), ("verified_authors", "Verified Authors"),
    ("editors", "Editors"), ("moderators", "Moderators"),
]
STATUS_CHOICES = [
    ("draft", "Draft"), ("internal_review", "Internal Review"),
    ("published", "Published"), ("deprecated", "Deprecated"), ("superseded", "Superseded"),
]
REVIEW_CYCLE_CHOICES = [("annual", "Annual"), ("on_trigger", "On Trigger"), ("none", "None")]
DISCLOSURE_STATE_CHOICES = [("collapsed", "Collapsed"), ("expanded", "Expanded")]


def default_applies_to():
    return ["all"]


def default_audience_scope():
    return ["all_users"]


def default_jurisdiction():
    return ["global"]


class RuleTag(TaggedItemBase):
    content_object = ParentalKey("main.RulePage", on_delete=models.CASCADE, related_name="tagged_items")


class RulePage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ["main.RuleIndexPage", "main.DomainPage"]
    subpage_types = []

    # ----------------------------------------
    # Classification
    # ----------------------------------------
    display_order = models.PositiveIntegerField(
        default=10,
        help_text="Gap-based (10, 20, 30...) — determines this rule's citation number among its siblings "
                   "(e.g. the '4' in '1.2.4'). Independent of its position in the page tree/explorer."
    )
    tier = models.IntegerField(choices=TIER_CHOICES, default=2, help_text="Normative level of this entry")
    topic_tags = ClusterTaggableManager(through=RuleTag, blank=True)
    bindingness = models.CharField(max_length=10, choices=BINDINGNESS_CHOICES, blank=True, default="must",
        help_text="How strictly this is enforced. Not applicable for Guidelines/Procedures (tier 4) — leave as default.")
    applies_to = models.JSONField(default=default_applies_to, blank=True,
        help_text="Content types this rule governs, e.g. articles, comments, images")
    audience_scope = models.JSONField(default=default_audience_scope, blank=True,
        help_text="Which user groups this rule applies to")
    jurisdiction = models.JSONField(default=default_jurisdiction, blank=True,
        help_text="Geographic or organizational scope, if limited")

    # ----------------------------------------
    # Relationships
    # ----------------------------------------
    legal_ref = models.ManyToManyField(
        "self", symmetrical=False, blank=True, related_name="grounds_norms",
        help_text="Norm(s) this derives its authority from. Required for Tier 1 Principles once published. "
                "For Guidelines/Procedures (tier 4): link the Rule this explains if it's a Procedure, "
                "or leave blank if it's general advisory content (Guideline)."
    )
    cross_links = StreamField([("cross_link", CrossLinkBlock())], blank=True, use_json_field=True)
    enforcement_ref = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="rules",
        help_text="Default sanction level if this rule is violated"
    )

    # ----------------------------------------
    # Content
    # ----------------------------------------
    content = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
        help_text="The rule itself — what it states."
    )
    body_why = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
        help_text="Answers: what purpose does this rule serve?"
    )
    body_how = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
        help_text="Answers: what does this look like in practice?"
    )
    examples = StreamField([("example", RuleExampleBlock())], blank=True, use_json_field=True)
    draft = RichTextField(
                blank=True,
                verbose_name="Draft",
                help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
            )

    # ----------------------------------------
    # Enforcement metadata
    # ----------------------------------------
    severity_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True,
        help_text="Relative severity score, used for scoring/prioritization if applicable")
    first_offense_action = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
        help_text="Sanction applied on first confirmed violation"
    )
    repeat_offense_action = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="++",
        help_text="Sanction applied on repeat violations"
    )
    appealable = models.BooleanField(default=True, help_text="Whether a sanction under this rule can be appealed")
    auto_detectable = models.BooleanField(default=False, help_text="Whether violations can be flagged automatically")

    # ----------------------------------------
    # Governance
    # ----------------------------------------
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft",
        help_text="Governance state — affects publish-time validation")
    superseded_by = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="supersedes",
        help_text="If deprecated, the rule that replaces this one"
    )
    change_reason = models.CharField(max_length=255, blank=True, help_text="Why this version was changed")
    review_cycle = models.CharField(max_length=20, blank=True, choices=REVIEW_CYCLE_CHOICES, default="none",
        help_text="How often this rule should be reviewed")
    next_review_date = models.DateField(null=True, blank=True, help_text="Scheduled next review date")
    public_comment_period = StreamField([("period", PublicCommentPeriodBlock())], blank=True, use_json_field=True)
    translated_from = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="translations"
    )

    # ----------------------------------------
    # Display
    # ----------------------------------------
    default_disclosure_state = models.CharField(
        max_length=10, blank=True, choices=DISCLOSURE_STATE_CHOICES, default="collapsed",
        help_text="Whether this rule is shown expanded or collapsed by default in listings"
    )

    objects: PageManager

    content_panels = BasePage.content_panels + [
        FieldPanel("display_order"),
        FieldPanel("default_disclosure_state"),
        FieldPanel("tier", heading=_("Normative Level")),
        FieldPanel("content", heading=_("Content")),
        FieldPanel("body_why", heading=_("Why (Rationale)")),
        FieldPanel("body_how", heading=_("How (Application)")),
        FieldPanel("examples"),
        InlinePanel("footnotes", label="Footnotes"),
        FieldPanel("draft", heading=_("Draft Notes")),
    ]

    classification_panels = [
        FieldPanel("topic_tags"),
        FieldPanel("bindingness"),
        FieldPanel("applies_to"),
        FieldPanel("audience_scope"),
        FieldPanel("jurisdiction"),
    ]

    relationships_panels = [
        AutocompletePanel("legal_ref", target_model="main.RulePage"),
        FieldPanel("cross_links"),
        FieldPanel("enforcement_ref"),
    ]

    enforcement_panels = [
        FieldPanel("severity_weight"),
        FieldPanel("first_offense_action"),
        FieldPanel("repeat_offense_action"),
        FieldPanel("appealable"),
        FieldPanel("auto_detectable"),
    ]

    governance_panels = [
        FieldPanel("status"),
        FieldPanel("superseded_by"),
        FieldPanel("change_reason"),
        FieldPanel("review_cycle"),
        FieldPanel("next_review_date"),
        FieldPanel("public_comment_period"),
        InlinePanel("changelog_entries", label="Changelog"),
    ]

    extra_panels = BasePage.extra_panels + [
        ("classification_panels", _("Classification")),
        ("relationships_panels", _("Relationships")),
        ("enforcement_panels", _("Enforcement")),
        ("governance_panels", _("Governance")),
    ]

    serializer_class = "main.pages.gov.rule_serializer.RulePageSerializer"

    class Meta:
        verbose_name = _("Rule")

    def clean(self):
        super().clean()
        if self.status != "draft" and self.tier == 1:
            if self.pk and not self.legal_ref.exists():
                raise ValidationError({
                    "legal_ref": _("Required once published for Tier 1 principles.")
                })


class RuleChangelogEntry(models.Model):
    rule = ParentalKey(RulePage, on_delete=models.CASCADE, related_name="changelog_entries")
    version = models.IntegerField()
    date = models.DateField(auto_now_add=True)
    editor = models.ForeignKey("customuser.User", null=True, on_delete=models.SET_NULL, related_name="+")
    change_reason = models.CharField(max_length=255)

    panels = [
        FieldPanel("version"),
        FieldPanel("change_reason"),
    ]

    class Meta:
        ordering = ["version"]