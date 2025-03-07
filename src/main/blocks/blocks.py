from django import forms
from wagtail import blocks
from wagtail.rich_text import expand_db_html

from main.pages.base import BasePage

from wagtail.images.api.fields import ImageRenditionField
from wagtail.images.blocks import ImageChooserBlock
from wagtail.snippets.blocks import SnippetChooserBlock
from wagtail.fields import RichTextField
###test block for blog page
from wagtail.blocks import (
    BooleanBlock,
    CharBlock,
    ChoiceBlock,
    DateTimeBlock,
    FieldBlock,
    IntegerBlock,
    ListBlock,
    PageChooserBlock,
    RawHTMLBlock,
    RichTextBlock,
    StreamBlock,
    StructBlock,
    StructValue,
    TextBlock,
    URLBlock,
)


# to extend richtextblock
import wagtail.admin.rich_text.editors.draftail.features as draftail_features
from wagtail.admin.rich_text.converters.html_to_contentstate import InlineStyleElementHandler
from wagtail import hooks

from wagtail_footnotes.blocks import RichTextBlockWithFootnotes
#from wagtail_footnotes.blocks import FootnoteBlock

# 1. Use the register_rich_text_features hook.

class CustomRichTextBlock(RichTextBlock):
    """
    A custom RichTextBlock that can be further extended.
    Currently behaves like the default RichTextBlock but provides flexibility for future features.
    """
    def get_api_representation(self, value, context=None):
        # Ensure the value is returned as expanded HTML for serialization
        return expand_db_html(value.source)

    class Meta:
        icon = "doc-full"  # Use an icon that represents rich text
        label = "Custom Rich Text"

"""class CustomRichTextBlock(blocks.RichTextBlock):
    def get_api_representation(self, value, context=None):
        return expand_db_html(value.source)"""

class CustomImageChooserBlock(ImageChooserBlock):
    def get_api_representation(self, value, context=None):
        if value:
            return {
                "id": value.id,
                "title": value.title,
                "full_url": value.get_rendition("original").full_url,  # Use full URL for original
                "original": {**value.get_rendition("original").attrs_dict, "full_url": value.get_rendition("original").full_url},  # Added full_url to original
                "thumbnail": {**value.get_rendition("fill-120x120").attrs_dict, "full_url": value.get_rendition("fill-120x120").full_url},  # Added full_url to thumbnail
                "srcset": {
                    "small": {**value.get_rendition("width-480").attrs_dict, "full_url": value.get_rendition("width-480").full_url},  # Added full_url to small
                    "medium": {**value.get_rendition("width-768").attrs_dict, "full_url": value.get_rendition("width-768").full_url},  # Added full_url to medium
                    "large": {**value.get_rendition("width-1024").attrs_dict, "full_url": value.get_rendition("width-1024").full_url},  # Added full_url to large
                    "extra_large": {**value.get_rendition("width-1200").attrs_dict, "full_url": value.get_rendition("width-1200").full_url},  # Added full_url to extra_large
                },
                "srcset_webp": {
                    "small": {**value.get_rendition("width-480|format-webp").attrs_dict, "full_url": value.get_rendition("width-480|format-webp").full_url},  # Added full_url to webp small
                    "medium": {**value.get_rendition("width-768|format-webp").attrs_dict, "full_url": value.get_rendition("width-768|format-webp").full_url},  # Added full_url to webp medium
                    "large": {**value.get_rendition("width-1024|format-webp").attrs_dict, "full_url": value.get_rendition("width-1024|format-webp").full_url},  # Added full_url to webp large
                    "extra_large": {**value.get_rendition("width-1200|format-webp").attrs_dict, "full_url": value.get_rendition("width-1200|format-webp").full_url},  # Added full_url to webp extra_large
                },
                "focal_point": {
                    "x": value.focal_point_x,
                    "y": value.focal_point_y,
                    "width": value.focal_point_width,
                    "height": value.focal_point_height,
                } if value.has_focal_point() else None
            }


##Blocks

SPEECH_TYPES = (
        ('verb', 'Verb'),
        ('noun', 'Noun'),
        ('adjective', 'Adjective'),
        ('adverb', 'Adverb'),
        ('pronoun', 'Pronoun'),
        ('preposition', 'Preposition'),
        ('conjunction', 'Conjunction'),
        ('interjection', 'Interjection'),
        ('determiner', 'Determiner'),
    )

class CardBlock(blocks.StructBlock):
    """Basic game block that contains exactly 4 cards"""
    image = CustomImageChooserBlock(required=False, null=True, blank=True, label="image")
    card_title = blocks.CharBlock(label="Card Title", required=True)
    card_hint = blocks.CharBlock(label="Card Hint", required=False, help_text="another text string can be used as hint, En translation, etc'")

    class Meta:
        min_num = 4
        max_num = 4

class ImageText(StructBlock):
    reverse = BooleanBlock(required=False)
    text = RichTextBlock()
    image = CustomImageChooserBlock()

class FeatureBlock(StructBlock):
    title = CharBlock(required=True, help_text="Title of the feature section")
    description = TextBlock(required=False, help_text="Short description")
    image = CustomImageChooserBlock(required=False, help_text="Feature image")
    
    # Button settings
    button_text = CharBlock(required=False, help_text="Text for the button")
    button_url = URLBlock(required=False, help_text="Link for the button")

    # Design customization options
    background_color = ChoiceBlock(
        choices=[
            ("white", "White"),
            ("gray", "Gray"),
            ("blue", "Blue"),
            ("custom", "Custom"),
        ],
        default="white",
        help_text="Choose a background color",
        required=False,
    )
    custom_bg_color = CharBlock(
        required=False, 
        help_text="Enter a custom hex color (e.g., #ff5733) if 'Custom' is selected"
    )
    
    text_alignment = ChoiceBlock(
        choices=[
            ("left", "Left"),
            ("center", "Center"),
            ("right", "Right"),
        ],
        default="left",
        required=False,
        help_text="Choose text alignment"
    )

    button_position = ChoiceBlock(
        choices=[
            ("inline", "Inline with text"),
            ("below", "Below text"),
        ],
        default="inline",
        required=False,
        help_text="Choose button placement"
    )

    class Meta:
        template = "blocks/feature_block.html"
        icon = "placeholder"
        label = "Feature Block"


class BodyBlock(StreamBlock):
    h1 = CharBlock()
    h2 = CharBlock()
    paragraph = RichTextBlockWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'footnotes'])
    image_text = ImageText()
    image_carousel = ListBlock(CustomImageChooserBlock())
    thumbnail_gallery = ListBlock(CustomImageChooserBlock())
    feature_section = FeatureBlock()