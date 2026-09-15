# src/main/snippets/footer.py
from django.db import models
from wagtail.models import TranslatableMixin
from wagtail.snippets.models import register_snippet
from wagtail.admin.panels import FieldPanel, InlinePanel
from wagtail.fields import StreamField
from wagtail.blocks import (
    CharBlock,
    PageChooserBlock,
    StreamBlock,
    StructBlock,
    URLBlock,
)


class FooterLinkBlock(StructBlock):
    label = CharBlock(max_length=100)
    page = PageChooserBlock(required=False)
    url = URLBlock(required=False, help_text="Use for external links or if no page exists")
    icon = CharBlock(
        required=False,
        max_length=100,
        help_text=(
            'React icon name for external links (e.g. FaFacebook, FaGithub). '
            'Find names at https://react-icons.github.io/react-icons/'
        )
    )

    def get_api_representation(self, value, context=None):
        final_url = None
        if value.get("url"):
            final_url = value["url"]
        elif value.get("page"):
            try:
                final_url = value["page"].get_url()
            except Exception:
                pass
        return {
            "label": value.get("label", ""),
            "url": final_url,
            "icon": value.get("icon") or None,
        }

    class Meta:
        icon = "link"
        label = "Link"

class FooterColumnBlock(StructBlock):
    heading = CharBlock(max_length=100)
    links = StreamBlock([("link", FooterLinkBlock())])

    class Meta:
        icon = "list-ul"
        label = "Column"


class FooterMenu(models.Model):
    name = models.CharField(
        max_length=100,
        default="Main Footer",
        help_text="Internal name — not shown on frontend"
    )
    copyright = models.CharField(
        max_length=255,
        blank=True,
        default="© 2024 Fommes",
        help_text="Copyright notice shown at the bottom of the footer"
    )
    columns = StreamField(
        [("column", FooterColumnBlock())],
        use_json_field=True,
        blank=True,
    )

    panels = [
        FieldPanel("name"),
        FieldPanel("columns"),
        FieldPanel("copyright"),
    ]

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Footer Menu"
        verbose_name_plural = "Footer Menus"