from django.db import models
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.page_blocks import PillarBlock
from wagtail.fields import RichTextField, StreamField
from main.pages.base import BasePage


class GovUnitPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ["main.GovUnitIndexPage", "main.GovUnitPage"]
    subpage_types = [
        "main.DomainPage", "main.SectionContentPage", 
        "main.SectionIndexPage", "main.GovUnitPage",
    ]
    code = models.CharField(
        max_length=20,
        help_text=_(
            "Stable identifier used in decision references (e.g. MANAS, BOARD, DOC). "
            "Keep this fixed even if the unit's title changes later."
        ),
    )
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(PillarBlock(), use_json_field=True, default=list, blank=True, collapsed=True)
    draft = RichTextField(
            blank=True,
            verbose_name="Draft",
            help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
        )

    content_panels = BasePage.content_panels + [
        FieldPanel("code"),
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("draft"),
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