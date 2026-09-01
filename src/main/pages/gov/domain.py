from django.db import models
from django.core.exceptions import ValidationError
from wagtail.admin.panels import FieldPanel
from wagtailautocomplete.edit_handlers import AutocompletePanel
from main.pages.base import BasePage


class DomainPage(BasePage):
    parent_page_types = ["main.GovUnitPage", "main.RuleIndexPage", "main.DomainPage"]
    subpage_types = ["main.DomainPage", "main.RulePage", "main.DecisionPage"]

    subtitle = models.CharField(max_length=255, blank=True)
    is_folder = models.BooleanField(
        default=False,
        help_text="Organizational folder only (e.g. 'Constitution', 'Principles') — "
                   "exempt from requiring a legal reference. Leave off for real Domains/Subdomains."
    )
    show_in_frontend = models.BooleanField(
        default=True,
        help_text="If off, this container is admin-only organisation and won't render on the public site."
    )
    legal_ref = models.ManyToManyField(
        "main.RulePage", blank=True, related_name="grounds_domains",
        limit_choices_to={"tier": 1},
        help_text="Principle(s) this Domain/Subdomain is grounded in. Required unless this is an organizational folder."
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("subtitle"),
        FieldPanel("is_folder"),
        FieldPanel("show_in_frontend"),
        AutocompletePanel("legal_ref", target_model="main.RulePage"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.domain_serializer.DomainPageSerializer"

    class Meta:
        verbose_name = "Domain Page"

    def clean(self):
        super().clean()
        if not self.is_folder and self.pk and not self.legal_ref.exists():
            raise ValidationError({"legal_ref": "Required unless this is an organizational folder."})