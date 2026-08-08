# src/main/pages/rules/rule.py
from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from modelcluster.fields import ParentalKey
from modelcluster.contrib.taggit import ClusterTaggableManager
from taggit.models import TaggedItemBase
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.fields import StreamField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.snippets.rule_subsection import RuleSubsection
from main.pages.base import BasePage
from main.snippets.rule_category import RuleCategory
from main.snippets.sanction_rung import SanctionRung
from main.blocks.rule_blocks import CrossLinkBlock, RuleExampleBlock, PublicCommentPeriodBlock
from wagtail_footnotes.blocks import RichTextBlockWithFootnotes


TIER_CHOICES = [(1, "1 — Principle"), (2, "2 — Operational"), (3, "3 — Legal/Binding")]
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


# ----------------------------------------
# Default factories (must be module-level, named functions —
# migrations can't serialize lambdas)
# ----------------------------------------

def default_applies_to():
    return ["all"]


def default_audience_scope():
    return ["all_users"]


def default_jurisdiction():
    return ["global"]


class RuleTag(TaggedItemBase):
    content_object = ParentalKey("main.RulePage", on_delete=models.CASCADE, related_name="tagged_items")


class RulePage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ["main.RuleIndexPage"]
    subpage_types = []

    # ----------------------------------------
    # Classification
    # ----------------------------------------
    subsection_ref = models.ForeignKey(
        RuleSubsection, null=True, blank=True, on_delete=models.SET_NULL, related_name="rules"
    )
    display_order = models.PositiveIntegerField(
        default=10, help_text="Gap-based (10, 20, 30...) — determines the trailing number, e.g. '2' in '1.3.2'"
    )
    tier = models.IntegerField(choices=TIER_CHOICES, default=2)
    category = models.ForeignKey(
        RuleCategory, null=True, blank=True, on_delete=models.SET_NULL, related_name="rules"
    )
    topic_tags = ClusterTaggableManager(through=RuleTag, blank=True)
    bindingness = models.CharField(max_length=10, choices=BINDINGNESS_CHOICES, blank=True, default="must")
    applies_to = models.JSONField(default=default_applies_to, blank=True)
    audience_scope = models.JSONField(default=default_audience_scope, blank=True)
    jurisdiction = models.JSONField(default=default_jurisdiction, blank=True)

    # ----------------------------------------
    # Relationships
    # ----------------------------------------
    principle_refs = models.ManyToManyField(
        "self", symmetrical=False, blank=True, related_name="ruled_by", limit_choices_to={"tier": 1}
    )
    legal_ref = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+", limit_choices_to={"tier": 3}
    )
    cross_links = StreamField([("cross_link", CrossLinkBlock())], blank=True, use_json_field=True)
    enforcement_ref = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="rules"
    )

    # ----------------------------------------
    # Content
    # ----------------------------------------
    summary_short = models.CharField(max_length=140, blank=True)
    body_what = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
    )
    body_why = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
    )
    body_how = StreamField(
        [("text", RichTextBlockWithFootnotes(features=["bold", "italic", "link", "ul", "ol", "footnotes"]))],
        blank=True, use_json_field=True,
    )
    examples = StreamField([("example", RuleExampleBlock())], blank=True, use_json_field=True)

    # ----------------------------------------
    # Enforcement metadata
    # ----------------------------------------
    severity_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    first_offense_action = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="+"
    )
    repeat_offense_action = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="++"
    )
    appealable = models.BooleanField(default=True)
    auto_detectable = models.BooleanField(default=False)

    # ----------------------------------------
    # Governance
    # ----------------------------------------
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft")
    superseded_by = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="supersedes"
    )
    change_reason = models.CharField(max_length=255, blank=True)
    review_cycle = models.CharField(max_length=20, blank=True, choices=REVIEW_CYCLE_CHOICES, default="none")
    next_review_date = models.DateField(null=True, blank=True)
    public_comment_period = StreamField([("period", PublicCommentPeriodBlock())], blank=True, use_json_field=True)
    translated_from = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="translations"
    )

    # ----------------------------------------
    # Display
    # ----------------------------------------
    default_disclosure_state = models.CharField(
        max_length=10, blank=True, choices=DISCLOSURE_STATE_CHOICES, default="collapsed"
    )

    objects: PageManager

    # ----------------------------------------
    # Panels — "Content" tab (main tab, always shown)
    # ----------------------------------------
    content_panels = BasePage.content_panels + [
        FieldPanel("subsection_ref"),
        FieldPanel("display_order"),
        FieldPanel("default_disclosure_state"),
        FieldPanel("tier"),
        FieldPanel("summary_short"),
        FieldPanel("body_what"),
        FieldPanel("body_why"),
        FieldPanel("body_how"),
        FieldPanel("examples"),
        InlinePanel("footnotes", label="Footnotes"),
    ]

    # ----------------------------------------
    # Panels — extra tabs, via extra_panels mechanism
    # ----------------------------------------
    classification_panels = [
        FieldPanel("category"),
        FieldPanel("topic_tags"),
        FieldPanel("bindingness"),
        FieldPanel("applies_to"),
        FieldPanel("audience_scope"),
        FieldPanel("jurisdiction"),
    ]

    relationships_panels = [
        FieldPanel("principle_refs"),
        FieldPanel("legal_ref"),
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

    serializer_class = "main.pages.rules.rule_serializer.RulePageSerializer"

    class Meta:
        verbose_name = _("Rule")

    def clean(self):
        super().clean()
        if self.status != "draft" and self.tier in (2, 3):
            errors = {}
            if self.pk and not self.principle_refs.exists():
                errors["principle_refs"] = _("Required once published for Tier 2/3 rules.")
            if self.tier == 2 and not self.legal_ref:
                errors["legal_ref"] = _("Required once published for Tier 2 rules.")
            if errors:
                raise ValidationError(errors)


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