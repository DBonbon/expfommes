# src/main/pages/project.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from main.blocks.blocks import AppMetaBlock
from main.blocks.page_blocks import DevPageBlock
from django.db import models
from django.conf import settings
from .base import BasePage
from ..mixins import ProjectItemMixin  # ← Import the mixin

class ProjectPage(ProjectItemMixin, HeadlessPreviewMixin, BasePage):  # ← Add mixin FIRST
    intro = models.CharField(max_length=255, blank=True, null=True)
    body = StreamField(DevPageBlock(), use_json_field=True, default=list, blank=True)
    meta = StreamField(
        [("meta", AppMetaBlock())],
        use_json_field=True,
        blank=True,
        default=list,
        verbose_name="Meta info: language, release date, developers, status"
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="project_pages"
    )
    
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("meta"),
        FieldPanel("author"),
    ]
    
    parent_page_types = ['ProjectIndexPage']
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ProjectPageSerializer"
    objects: PageManager
    
    class Meta:
        verbose_name = _("Project")