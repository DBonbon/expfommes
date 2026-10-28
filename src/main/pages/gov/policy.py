# src/main/pages/gov/policy.py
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
from main.pages.base import PageKind
from main.pages.base import BasePage
from main.pages.gov.numbering import NumberedPageMixin
from main.snippets.sanction_rung import SanctionRung
from main.blocks.policy_blocks import CrossLinkBlock, RuleExampleBlock, PublicCommentPeriodBlock
from wagtail_footnotes.blocks import RichTextBlockWithFootnotes


TIER_CHOICES = [
    (0, "0 — Constitutive"),
    (1, "1 — Principle"),
    (2, "2 — Rule"),
]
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
    ("draft", "Draft"),
    ("published", "Published"),
    ("superseded", "Superseded"),
]
REVIEW_CYCLE_CHOICES = [("annual", "Annual"), ("on_trigger", "On Trigger"), ("none", "None")]


def default_applies_to():
    return ["all"]


def default_audience_scope():
    return ["all_users"]


def default_jurisdiction():
    return ["global"]


class PolicyTag(TaggedItemBase):
    content_object = ParentalKey("main.PolicyPage", on_delete=models.CASCADE, related_name="tagged_items")


class PolicyPage(NumberedPageMixin, HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "policy"
    parent_page_types = ["main.PolicyIndexPage", "main.DomainPage"]
    subpage_types = []

    # ----------------------------------------
    # Classification
    # ----------------------------------------
    display_order = models.PositiveIntegerField(
        default=10,
        help_text="Gap-based (10, 20, 30...) — determines this rule's citation number among its siblings "
                   "(e.g. the '4' in '1.2.4'). Independent of its position in the page tree/explorer."
    )
    tier = models.IntegerField(
        choices=TIER_CHOICES, default=2,
        help_text="Hierarchy level: 0 = Constitutive (highest authority), 1 = Principle, 2 = Rule. "
                   "0-indexed to match numbering used elsewhere in the system."
    )
    topic_tags = ClusterTaggableManager(through=PolicyTag, blank=True)
    bindingness = models.CharField(max_length=10, choices=BINDINGNESS_CHOICES, blank=True, default="must",
        help_text="How strictly this is enforced.")
    applies_to = models.JSONField(default=default_applies_to, blank=True,
        help_text="Which CONTENT TYPES this rule governs (e.g. articles, comments, images). "
                   "Distinct from audience_scope, which is about WHO the rule applies to, not what it applies to.")
    audience_scope = models.JSONField(default=default_audience_scope, blank=True,
        help_text="Which USER GROUPS this rule applies to (e.g. all users, verified authors, editors). "
                   "Distinct from applies_to, which is about WHAT CONTENT the rule governs, not who it applies to.")
    jurisdiction = models.JSONField(default=default_jurisdiction, blank=True,
        help_text="Geographic or organizational scope, if this rule is limited to one region or "
                   "sub-community. On a single online platform this is rarely needed — leave as "
                   "default ('global') unless there's a genuine regional/organizational limitation.")

    # ----------------------------------------
    # Relationships
    # ----------------------------------------
    legal_ref = models.ManyToManyField(
        "self", symmetrical=False, blank=True, related_name="grounds_norms",
        help_text="Norm(s) this derives its authority from. Required for Tier 1 Principles once published."
    )
    cross_links = StreamField([("cross_link", CrossLinkBlock())], blank=True, use_json_field=True)
    enforcement_ref = models.ForeignKey(
        SanctionRung, null=True, blank=True, on_delete=models.SET_NULL, related_name="policies",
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
    appealable = models.BooleanField(default=True,
        help_text="If checked, a sanction issued under this rule can be appealed by the sanctioned user. "
                   "Default (checked) reflects a general presumption of appeal rights.")
    auto_detectable = models.BooleanField(default=False,
        help_text="Whether violations of this rule are the kind an automated system could flag on its "
                   "own (e.g. a content filter), as opposed to requiring human review. Only meaningful "
                   "once/if automated moderation tooling exists.")

    # ----------------------------------------
    # Governance
    # ----------------------------------------
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="draft",
        help_text="Automatically derived — Draft while unpublished, Published once live, Superseded "
                   "when Superseded By is set below. Not directly editable.")
    superseded_by = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="supersedes",
        help_text="If this Rule has been replaced, the Rule that replaces it. Setting this "
                   "automatically marks this Rule's status as Superseded on save."
    )
    review_cycle = models.CharField(max_length=20, blank=True, choices=REVIEW_CYCLE_CHOICES, default="none",
        help_text="How often this rule should be reviewed")
    next_review_date = models.DateField(null=True, blank=True, help_text="Scheduled next review date")
    public_comment_period = StreamField([("period", PublicCommentPeriodBlock())], blank=True, use_json_field=True)

    objects: PageManager

    content_panels = BasePage.content_panels + [
        FieldPanel("display_order"),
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
        AutocompletePanel("legal_ref", target_model="main.PolicyPage"),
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
        AutocompletePanel("superseded_by", target_model="main.PolicyPage"),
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

    serializer_class = "main.pages.gov.policy_serializer.PolicyPageSerializer"

    class Meta:
        verbose_name = _("Policy Page")
        verbose_name_plural = _("Policy Pages")

    def clean(self):
        super().clean()
        if self.live and self.tier == 1:
            if not self._state.adding and not self.legal_ref.exists():
                raise ValidationError({
                    "legal_ref": _("Required once published for Tier 1 principles.")
                })

    def save(self, *args, **kwargs):
        if self.superseded_by_id:
            self.status = "superseded"
        elif self.live:
            self.status = "published"
        else:
            self.status = "draft"
        super().save(*args, **kwargs)


class PolicyChangelogEntry(models.Model):
    policy = ParentalKey(PolicyPage, on_delete=models.CASCADE, related_name="changelog_entries")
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
