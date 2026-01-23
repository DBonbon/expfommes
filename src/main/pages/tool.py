# ./src/main/pages/Tool.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField, StreamField
from wagtail.admin.panels import FieldPanel
from main.blocks.blocks import AppMetaBlock
from main.blocks.page_blocks import DevPageBlock
from django.db import models
# Assuming you have an Author model, otherwise use get_parent or a CharField for author name
from django.conf import settings
from django.contrib.auth import get_user_model
from modelcluster.fields import ParentalKey

from .base import BasePage

class ToolPage(HeadlessPreviewMixin, BasePage):
    intro = models.CharField(max_length=255, blank=True, null=True)
    body = StreamField(DevPageBlock(), use_json_field=True, default=list, blank=True)
    meta = StreamField(
        [("meta", AppMetaBlock())],
        use_json_field=True,
        blank=True,
        default=list,
        verbose_name="Meta info: language, release date, Toolelopers, status"
    )
    # Author: ForeignKey to user, or to a custom Author model if you have one
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="Tool_pages"
    )

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("meta"),
        FieldPanel("author"),
    ]
    def get_first_image(self):
        for block in getattr(self, 'body', []):
            if block.block_type == 'image_text':
                image = block.value.get('image')
                if image:
                    return image
            elif block.block_type in ['image_carousel', 'thumbnail_gallery']:
                if block.value and len(block.value) > 0:
                    image = block.value[0]
                    if image:
                        return image
            elif block.block_type == 'feature_block':
                image = block.value.get('image')
                if image:
                    return image
        return None
    
    parent_page_types = ['ToolIndexPage']

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ToolPageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Tool")
