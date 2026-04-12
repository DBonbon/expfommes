from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.mixins import ToolItemMixin  # ← Import the mixin
from wagtail.fields import RichTextField
from .base import BasePage
from main.blocks.blocks_app import FendAppStreamBlock


class FendAppPage(ToolItemMixin, HeadlessPreviewMixin, BasePage):
    parent_page_types = ['ToolIndexPage']
    # Add the StreamField
    body = StreamField(
        FendAppStreamBlock,
        blank=True,
        use_json_field=True,  # Modern Wagtail uses JSON fields
        help_text="Add interactive applications (quizzes, tools, etc.)"
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    
    # Add to content_panels so it appears in admin
    content_panels = BasePage.content_panels + [
        FieldPanel('body'),
    ]
    
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.FendAppPageSerializer"
    objects: PageManager
    
    class Meta:
        verbose_name = _("FendApp")