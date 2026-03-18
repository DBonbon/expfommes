# src/main/pages/project_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from .base import BasePage

class ProjectIndexPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, help_text="Describe your page, briefly")
    description = RichTextField(blank=True, help_text="Describe your page in more detail")
    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
        FieldPanel('description'),
    ]
    
    parent_page_types = ['HomePage']
    subpage_types = ['ProjectPage']
    
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ProjectIndexPageSerializer"
    objects: PageManager
    
    class Meta:
        verbose_name = _("ProjectIndex")