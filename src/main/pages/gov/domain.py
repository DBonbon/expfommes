# src/main/pages/gov/domain.py
from django.db import models
from wagtail.admin.forms import WagtailAdminPageForm
from wagtail.admin.panels import FieldPanel
from wagtailautocomplete.edit_handlers import AutocompletePanel
from main.pages.base import PageKind
from main.pages.base import BasePage
from main.pages.gov.numbering import NumberedPageMixin


class DomainPageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("is_constitutional_level") and not cleaned_data.get("legal_ref"):
            self.add_error(
                "legal_ref",
                "Required unless this is an organizational folder."
            )
        return cleaned_data


class DomainPage(NumberedPageMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    number_kind = "domain"
    parent_page_types = ["main.GovUnitPage", "main.PolicyIndexPage", "main.DomainPage"]
    subpage_types = ["main.DomainPage", "main.PolicyPage", "main.DecisionPage", "main.MandatePage"]
    base_form_class = DomainPageForm

    intro = models.CharField(max_length=255, blank=True)
    is_constitutional_level = models.BooleanField(
        default=False,
        help_text="Organizational folder only (e.g. 'Constitution', 'Principles') — "
                   "exempt from requiring a legal reference. Leave off for real Domains/Subdomains. "
                   "Set once at creation for foundational containers — should rarely need changing "
                   "afterward, since constitutional-level items are already established."
    )
    display_order = models.PositiveIntegerField(
            default=10,
            help_text="Gap-based (10, 20, 30...) — determines this Domain's reference number among its "
                    "sibling Domains (e.g. the '2' in '3.2.4'). Independent of its position in the page "
                    "tree/explorer."
        )
    show_in_frontend = models.BooleanField(
        default=True,
        help_text="If off, this container is admin-only organisation and won't render on the public site."
    )
    legal_ref = models.ManyToManyField(
        "main.PolicyPage", blank=True, related_name="grounds_domains",
        limit_choices_to={"tier": 1},
        help_text="Principle(s) this Domain/Subdomain is grounded in. Required unless this is an organizational folder."
    )
    notes = models.TextField(
        blank=True,
        help_text="Freeform admin remarks about this Domain. Not published."
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("display_order"),
        FieldPanel("show_in_frontend"),
        AutocompletePanel("legal_ref", target_model="main.PolicyPage"),
        FieldPanel("notes"),
    ]

    settings_panels = BasePage.settings_panels + [
        FieldPanel("is_constitutional_level"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.domain_serializer.DomainPageSerializer"

    class Meta:
        verbose_name = "Domain Page"