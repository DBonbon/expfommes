# src/main/pages/gov/gov_unit.py
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.forms import WagtailAdminPageForm
from wagtail.admin.panels import FieldPanel
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtailautocomplete.edit_handlers import AutocompletePanel
from main.blocks.page_blocks import PillarBlock
from wagtail.fields import RichTextField, StreamField
from main.pages.base import PageKind
from main.pages.base import BasePage


class GovUnitPageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("is_constitutional_level") and not cleaned_data.get("legal_ref"):
            self.add_error(
                "legal_ref",
                _("Required — every non-constitutional Governmental Unit must reference its Delegation Act.")
            )
        return cleaned_data


class GovUnitPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    parent_page_types = ["main.GovUnitIndexPage", "main.GovUnitPage"]
    subpage_types = [
        "main.MandatePage",
        "main.DomainPage", "main.SectionContentPage",
        "main.SectionIndexPage", "main.GovUnitPage",
        "main.SpecificationIndexPage",
    ]
    base_form_class = GovUnitPageForm

    code = models.CharField(
        max_length=20,
        help_text=_(
            "Stable identifier used in decision references (e.g. MANAS, BOARD, DOC). "
            "Keep this fixed even if the unit's title changes later."
        ),
    )
    legal_ref = models.ForeignKey(
        "main.MandatePage", null=True, blank=True, on_delete=models.PROTECT,
        related_name="mandated_units",
        help_text=_(
            "The Delegation Act (Mandate) record that establishes this Governmental "
            "Unit. Required unless this is a constitutional body — see the "
            "'Is constitutional level' setting below."
        ),
    )
    is_active = models.BooleanField(
        default=True,
        help_text=_("Unchecked automatically if the Delegation/Mandate that created this unit is revoked."),
    )
    deactivated_by = models.ForeignKey(
        "main.MandatePage", null=True, blank=True, on_delete=models.SET_NULL,
        related_name="deactivated_units",
        help_text=_("The Mandate record whose revocation deactivated this unit, if any."),
    )
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(PillarBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    is_constitutional_level = models.BooleanField(
        default=False,
        help_text=_(
            "This unit is established directly by the Constitution/Supreme Charter "
            "itself — exempt from requiring a Delegation Act. Leave off for units "
            "created by delegation from an existing body. Set once at creation for "
            "the foundational bodies — should rarely need changing afterward."
        ),
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("code"),
        AutocompletePanel("legal_ref", target_model="main.MandatePage"),
        FieldPanel("is_active"),
        FieldPanel("deactivated_by"),
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("draft"),
    ]

    settings_panels = BasePage.settings_panels + [
        FieldPanel("is_constitutional_level"),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.gov.gov_unit_serializer.GovUnitPageSerializer"

    objects: PageManager

    def clean(self):
        super().clean()
        qs = GovUnitPage.objects.filter(code=self.code, locale=self.locale)
        if self.pk:
            qs = qs.exclude(pk=self.pk)
        if qs.exists():
            raise ValidationError(
                {"code": _("A Governmental Unit with this code already exists for this locale.")}
            )

    class Meta:
        verbose_name = _("Governmental Unit")