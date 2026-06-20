# src/main/blocks/blocks.py
from django import forms
from wagtail import blocks
from wagtail.rich_text import expand_db_html

from main.pages.base import BasePage
from django.forms.utils import ErrorList
from django.core.exceptions import ValidationError
from wagtail.blocks.struct_block import StructBlockValidationError
from wagtail.images.api.fields import ImageRenditionField
from wagtail.images.blocks import ImageChooserBlock
from wagtail.snippets.blocks import SnippetChooserBlock
from wagtail.fields import RichTextField
import re
from wagtail.models import Page
###test block for blog page
from wagtail.blocks import (
    BooleanBlock,
    CharBlock,
    ChoiceBlock,
    DateTimeBlock,
    FieldBlock,
    IntegerBlock,
    ListBlock,
    DateBlock,
    PageChooserBlock,
    RawHTMLBlock,
    RichTextBlock,
    StreamBlock,
    StructBlock,
    StructValue,
    TextBlock,
    URLBlock,
)
from wagtailmedia.blocks import VideoChooserBlock
from wagtail.embeds.blocks import EmbedBlock
from django.utils.safestring import mark_safe

from markdown import markdown
from pygments import highlight
from pygments.formatters import get_formatter_by_name
from pygments.lexers import get_lexer_by_name
# to extend richtextblock
import wagtail.admin.rich_text.editors.draftail.features as draftail_features
from wagtail.admin.rich_text.converters.html_to_contentstate import InlineStyleElementHandler
from wagtail import hooks
from django.conf import settings

from wagtail_footnotes.blocks import RichTextBlockWithFootnotes
from wagtail_localize.fields import SynchronizedField
from wagtail.documents.blocks import DocumentChooserBlock
from decimal import Decimal
#from wagtail_footnotes.blocks import FootnoteBlock

"""for blocks to be collappsible collapse remove the icon from the meta section and add the collapsible

ex: class Meta:
        form_classname = "collapsible collapsed"
        label = "CTA"
 """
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

class MediaBlock(blocks.StructBlock):
    image = CustomImageChooserBlock(
        required=False,
        help_text="⚠️ Use this OR Diagram below — not both.",
    )
    diagram = DocumentChooserBlock(
        required=False,
        help_text="⚠️ Use this OR Diagram below — not both.",
    )
    caption = blocks.CharBlock(
        required=False,
        help_text="Optional caption.",
    )

    def clean(self, value):
        struct_value = super().clean(value)
        errors = {}

        image = value.get("image")
        diagram = value.get("diagram")

        if image and diagram:
            error = ErrorList([ValidationError("Please fill either Image or Diagram, not both.")])
            errors["image"] = error
            errors["diagram"] = error

        if errors:
            raise StructBlockValidationError(errors)

        return struct_value

    def get_api_representation(self, value, context=None):
        caption = value.get("caption", "")

        diagram = value.get("diagram")
        if diagram:
            return {
                "type": "diagram",
                "url": diagram.file.url,
                "title": diagram.title,
                "caption": caption,
            }

        image = value.get("image")
        if image:
            image_data = CustomImageChooserBlock().get_api_representation(image, context)
            if image_data:
                image_data["type"] = "image"
                image_data["caption"] = caption
            return image_data

        return None

    class Meta:
        icon = "image"
        label = "Media"
        form_classname = "collapsible collapsed"

# test block

class ConceptTaggedRichTextWithFootnotes(RichTextBlockWithFootnotes):
    def get_api_representation(self, value, context=None):
        raw = value.source
        html = expand_db_html(raw)

        page_ids = re.findall(r'linktype="page" id="(\d+)"', raw)
        if not page_ids:
            return html

        topic_urls = []
        for pid in set(page_ids):
            try:
                page = Page.objects.get(id=pid).specific
                if page.content_type.model == "topicpage" and page.url:
                    topic_urls.append((str(page.id), page.url))
            except Exception:
                pass

        if not topic_urls:
            return html

        for topic_id, url in topic_urls:
            html = html.replace(
                f'href="{url}"',
                f'href="{url}" data-topic-page="1" data-topic-id="{topic_id}"'
            )

        return html

    class Meta:
        icon = "doc-full"
        label = "Paragraph"

## collapsible block for complex srtuct block:

##Blocks

class CTALinkStructValue(blocks.StructValue):
    def url(self):
        if cta_url := self.get("cta_url"):
            return cta_url

        if cta_page := self.get("cta_page"):
            return cta_page.url

        return ""

class CTALinkMixin(blocks.StructBlock):
    class Meta:
        value_class = CTALinkStructValue

    def clean(self, value):
        struct_value = super().clean(value)

        errors = {}
        url = value.get("cta_url")
        page = value.get("cta_page")
        if self.required and not page and not url:
            error = ErrorList(
                [ValidationError("You must specify CTA page or CTA URL.")]
            )
            errors["cta_url"] = errors["cta_page"] = error

        if page and url:
            error = ErrorList(
                [
                    ValidationError(
                        "You must specify CTA page or CTA URL. You can't use both."
                    )
                ]
            )
            errors["cta_url"] = errors["cta_page"] = error

        if not value.get("text") and (page or url):
            error = ErrorList([ValidationError("You must specify CTA text.")])
            errors["text"] = error

        if errors:
            raise StructBlockValidationError(errors)
        return struct_value

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        if value["cta_url"]:
            context["value"]["url"] = value["cta_url"]
        if value["cta_page"]:
            context["value"]["url"] = value["cta_page"].get_url
        return context


class CTABlock(CTALinkMixin):
    text = blocks.CharBlock(label="CTA text", max_length=255, required=False)
    cta_page = blocks.PageChooserBlock(label="CTA page", required=False)
    cta_url = blocks.URLBlock(label="CTA URL", required=False)

    @property
    def required(self):
        return True
    
    def get_api_representation(self, value, context=None):
        """
        Custom API representation that returns the actual URL instead of page ID
        """
        # Determine the final URL to use
        final_url = None
        
        if value.get('cta_url'):
            # External URL takes precedence
            final_url = value.get('cta_url')
        elif value.get('cta_page'):
            # Convert page to URL
            page = value.get('cta_page')
            try:
                final_url = page.get_url()
            except AttributeError:
                # Fallback if get_url() doesn't exist
                final_url = page.url if hasattr(page, 'url') else None
        
        return {
            'text': value.get('text', ''),
            'url': final_url,  # Single unified URL field
        }

    class Meta:
        form_classname = "collapsible collapsed"
        label = "CTA"


class OptionalCTABlock(CTABlock):
    @property
    def required(self):
        return False

class IconBlock(blocks.StructBlock):
    """Block to store icon data for frontend rendering."""
    
    icon_name = blocks.CharBlock(
        required=False,
        max_length=100,
        help_text=(
            'Find and copy the full icon name from: '
            '<a href="https://react-icons.github.io/react-icons/" target="_blank" rel="noopener noreferrer">'
            'React Icons Library</a> '
            '(e.g., FaRocket, HiHome, MdStar, AiFillHeart)'
        ),
        label="Icon Name"
    )
    
    class Meta:
        icon = "pick"
        override_translatable_fields = [
            SynchronizedField("icon_name"),
        ]
        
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

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Image with Text"

class CarouselSlide(StructBlock):
    image = CustomImageChooserBlock()
    heading = blocks.CharBlock(required=False)
    subtitle = blocks.CharBlock(required=False)

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Carousel Slide"


class CarouselBlock(StructBlock):
    slides = ListBlock(CarouselSlide())

PROJECT_TYPE_CHOICES = [
    ('app', 'Interactive Application'),
    ('game', 'Educational Game'), 
    ('quiz', 'Interactive Quiz'),
    ('tool', 'Development Tool'),
    ('media', 'Interactive Media'),
    ('tutorial', 'Learning Tutorial'),
    ('api', 'API/Service'),
    ('experiment', 'Creative Experiment'),
    ('art', 'Artistic Project'),
    ('sport', 'Sport Project'),
]

class AppMetaBlock(StructBlock):
    start_date = DateBlock(required=False)
    release_date = DateBlock(required=False)
    technologies = ListBlock(CharBlock(), required=False)
    status = ChoiceBlock(choices=[
        ('in_the_pipeline', 'In The Pipeline'),
        ('in_development', 'In Development'),
        ('released', 'Released'),
        ('archived', 'Archived'),
    ], required=False)
    # If User is a snippet:
    # developers = ListBlock(SnippetChooserBlock(target_model='customuser.User'), required=False)
    # Otherwise:
    developers = ListBlock(CharBlock(label="Developer Name or Email"), required=False)
    project_type = ChoiceBlock(
        choices=PROJECT_TYPE_CHOICES,
        required=False,
        help_text="Type of project"
    )
    version = CharBlock(required=False)

    class Meta:
        form_classname = "collapsible collapsed"
        label = "App Meta"

class HeadlineBlock(blocks.StructBlock):
    heading_label = blocks.CharBlock(max_length=255, required=False)
    heading = blocks.CharBlock(max_length=255)
    sub_heading = blocks.TextBlock(required=False)
    intro = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"],
        help_text="Short descriptive text"
    )
    cta = OptionalCTABlock()
    icon = IconBlock(required=False)
    dark_background = blocks.BooleanBlock(required=False, default=False)

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Headline"

class HighlightBlock(blocks.StructBlock):
    """Block for highlighted sections with a heading and description."""
    heading_label = blocks.CharBlock(max_length=255, required=False)
    heading = blocks.CharBlock(required=True, help_text="Heading of the highlighted section")
    sub_heading = blocks.CharBlock(required=False, help_text="Heading of the highlighted section")
    intro = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"]
    )
    image = CustomImageChooserBlock(required=False, help_text="Optional teaser image")
    media = MediaBlock(required=False)
    image_on_right = blocks.BooleanBlock(required=False, default=False)
    cta = OptionalCTABlock(required=False)

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        if value["image_on_right"]:
            context["image_on_right"] = value["image_on_right"]
        return context

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Highlight"

class TeaserBlock(blocks.StructBlock):
    """Block for teaser content with a title, subtitle, and optional image."""
    heading = blocks.CharBlock(required=True, help_text="Teaser title")
    sub_heading = blocks.CharBlock(required=False, help_text="Teaser subtitle")
    image = CustomImageChooserBlock(required=False, help_text="Optional teaser image")
    link_page = blocks.PageChooserBlock(required=False, help_text="Internal page link")
    link_url = blocks.URLBlock(required=False, help_text="External URL link")

    def get_api_representation(self, value, context=None):
        """
        Custom API representation that returns the actual URL instead of page ID
        """
        final_link = None
        
        if value.get('link_url'):
            final_link = value.get('link_url')
        elif value.get('link_page'):
            page = value.get('link_page')
            try:
                final_link = page.get_url() if page else None
            except (AttributeError, TypeError):
                final_link = None
        
        # Handle image serialization properly
        image_data = None
        if value.get('image'):
            # Call CustomImageChooserBlock's get_api_representation directly
            image_block = CustomImageChooserBlock()
            image_data = image_block.get_api_representation(value.get('image'), context)
        
        return {
            'title': value.get('heading', ''),
            'subtitle': value.get('sub_heading', ''),
            'image': image_data,
            'link': final_link,
        }

    class Meta:
        form_classname = "collapsible collapsed"
        icon = "placeholder"
        label = "Teaser"

class ToolsShowcaseBlock(blocks.StructBlock):
    """Block for horizontal showcase of tool teasers with header"""
    heading = blocks.CharBlock(required=False, help_text="Main heading for tools section")
    sub_heading = blocks.CharBlock(required=False, help_text="Subheading for tools section")
    intro = blocks.TextBlock(required=False, help_text="Introductory text")
    tools = blocks.ListBlock(TeaserBlock(), help_text="List of tool teasers to showcase")

    class Meta:
        form_classname = "collapsible collapsed"
        icon = "grip"
        label = "Tools Showcase"

class HeroBlock(blocks.StructBlock):
    heading = blocks.CharBlock(required=False)
    sub_heading = blocks.CharBlock(required=False)
    intro = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"],
        help_text="Short descriptive text"
    )
    image = CustomImageChooserBlock(required=False, help_text="Hero image (desktop)")
    media = MediaBlock(required=False)
    mobile_image = MediaBlock(required=False, help_text="Hero image (mobile)")
    image_position = blocks.BooleanBlock(
        required=False,
        default=False,
        help_text="Tick to place image BELOW the text (default: image covers the full container as background)"
    )
    cta = CTABlock(required=False, group="Call to action")
    icon = IconBlock(required=False)
    
class CTAItemBlock(blocks.StructBlock):
    """A single CTA card used inside the dual-CTA layout."""
    heading = blocks.CharBlock(required=False, help_text="Heading for this CTA card")
    intro = blocks.TextBlock(required=False, help_text="Description for this CTA card")
    cta = CTABlock(required=False)
    button_style = blocks.ChoiceBlock(
        choices=[
            ("primary", "Primary Button"),
            ("secondary", "Secondary Button"),
            ("outline", "Outline Button"),
        ],
        default="primary",
        required=False,
        help_text="Style of the CTA button",
    )

    class Meta:
        form_classname = "collapsible collapsed"
        label = "CTA Card"


class StandaloneCTABlock(blocks.StructBlock):

    heading = blocks.CharBlock(required=False)
    sub_heading = blocks.CharBlock(required=False)
    intro = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"],
        help_text="Short descriptive text"
    )
    # Used only when cta_items is empty (single-CTA case)
    cta = OptionalCTABlock(group="Call to action")
    button_style = blocks.ChoiceBlock(
        choices=[
            ("primary", "Primary Button"),
            ("secondary", "Secondary Button"),
            ("outline", "Outline Button"),
        ],
        default="primary",
        required=False,
        help_text="Style of the CTA button — used only when no CTA cards are added below",
    )
    # Dual-CTA case: must be exactly 0 or 2 items
    cta_items = blocks.ListBlock(
        CTAItemBlock(),
        required=False,
        help_text="Add exactly 2 CTA cards for a dual-CTA layout, or leave empty to use the single CTA above.",
    )

    def clean(self, value):
        cleaned = super().clean(value)
        items = cleaned.get("cta_items") or []
        if len(items) == 1:
            raise StructBlockValidationError(
                block_errors={},
                non_block_errors=ErrorList([
                    ValidationError("CTA cards: add either 0 (single CTA) or 2 cards. Exactly 1 is not allowed.")
                ]),
            )
        return cleaned

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Standalone CTA"

class CodeBlock(StructBlock):
    """
    Code Highlighting Block
    """

    LANGUAGE_CHOICES = (
        ("bash", "Bash/Shell"),
        ("css", "CSS"),
        ("django", "Django templating language"),
        ("html", "HTML"),
        ("javascript", "Javascript"),
        ("python", "Python"),
        ("scss", "SCSS"),
    )

    language = ChoiceBlock(choices=LANGUAGE_CHOICES)
    code = TextBlock()

    class Meta:
        icon = "code"
        template = None

    def render_markup(self, value, context=None):
        src = value["code"].strip("\n")
        lang = value["language"]

        lexer = get_lexer_by_name(lang)
        formatter = get_formatter_by_name(
            "html",
            linenos=None,
            cssclass="codehilite",
            style="default",
            noclasses=False,
        )
        return mark_safe(highlight(src, lexer, formatter))  # noqa: S308

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        context["code"] = self.render_markup(context["value"])
        return context


class MarkDown(TextBlock):
    """MarkDown Block"""

    class Meta:
        icon = "code"

    def render_markup(self, value, context=None):
        md = markdown(
            value, extensions=["markdown.extensions.fenced_code", "codehilite"]
        )
        return mark_safe(md)  # noqa: S308

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        context["code"] = self.render_markup(context["value"])
        return context

class VideoBlock(blocks.StructBlock):
    heading = blocks.CharBlock(required=False)
    sub_heading = blocks.TextBlock(required=False)
    video = VideoChooserBlock(required=False)
    #embed = EmbedBlock(required=False) - this doesn't work properly with empty values and bugs

    def get_api_representation(self, value, context=None):
        """
        Custom API representation that returns the actual video data instead of just the ID
        """
        result = {}
        
        # Add heading if present
        if value.get('heading'):
            result['heading'] = value.get('heading')

        # Add sub-heading if present
        if value.get('sub_heading'):
            result['sub_heading'] = value.get('sub_heading')

        # Handle video data
        if video := value.get('video'):
            try:
                result['video'] = {
                    'id': video.id,
                    'title': video.title,
                    'url': video.file.url if video.file else None,
                    'content_type': getattr(video.file, 'content_type', 'video/mp4') if video.file else 'video/mp4',
                    'file_size': video.file.size if video.file and video.file.storage.exists(video.file.name) else None,
                    'duration': getattr(video, 'duration', None),  # If wagtailmedia tracks duration
                    'width': getattr(video, 'width', None),
                    'height': getattr(video, 'height', None),
                }
            except AttributeError:
                # Fallback if video object doesn't have expected attributes
                result['video'] = {
                    'id': video.id if hasattr(video, 'id') else None,
                    'title': getattr(video, 'title', ''),
                    'url': None,
                    'content_type': 'video/mp4',
                }
        
        # Handle embed if present (though commented out in your block)
        if embed := value.get('embed'):
            result['embed'] = {
                'html': embed.html if hasattr(embed, 'html') else str(embed),
            }
        
        return result

    class Meta:
        icon = "media"

class LogoBlock(blocks.StructBlock):
    heading = blocks.CharBlock(required=False)
    logos = blocks.ListBlock(
        ImageChooserBlock(),
    )

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Logos"
        
    
class LogoGridBlock(blocks.StructBlock):
    heading = blocks.CharBlock(required=False)
    logos = blocks.ListBlock(
        CustomImageChooserBlock(),  # or ImageChooserBlock()
        help_text="List of logos to display"
    )

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Logos"
        

class IconBulletBlock(blocks.StructBlock):
    icon = IconBlock()
    heading_label = blocks.CharBlock(max_length=255, required=False)
    heading = blocks.CharBlock(max_length=255)
    description = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"]
    )
    cta = OptionalCTABlock()

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Icon bullet"
        

class IconBulletsBlock(blocks.StructBlock):
    heading_label = blocks.CharBlock(max_length=255, required=False)
    heading = blocks.CharBlock(max_length=255)
    sub_heading = blocks.TextBlock(required=False)
    intro = blocks.RichTextBlock(
        required=False,
        features=["bold", "italic", "link", "ul", "ol"],
        help_text="Short descriptive text"
    )
    icon_bullets = blocks.ListBlock(IconBulletBlock())
    horizontal_layout = blocks.BooleanBlock(
        required=False,
        default=False,
        help_text="Tick to display icon bullets horizontally (default: vertical)"
    )

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Icon bullets"
        
class MultipleQuoteBlock(blocks.StructBlock):
    """Block to display multiple testimonials or quotes."""
    quotes = blocks.ListBlock(
        blocks.StructBlock([
            ("quote", blocks.TextBlock(required=True, help_text="The quote text")),
            ("author", blocks.CharBlock(required=False, help_text="Author of the quote")),
            ("image", CustomImageChooserBlock(required=False, help_text="Optional author image")),
        ])
    )

    class Meta:
        form_classname = "collapsible collapsed"
        label = "Multiple Quotes"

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
        form_classname = "collapsible collapsed"
        template = "blocks/feature_block.html"
        label = "Feature Block"

class ContentStoryBlock(blocks.StreamBlock):
    rich_text = RichTextBlock()
    #text_and_media = TextAndMediaBlock()
    headline = HeadlineBlock()
    highlight = HighlightBlock()
    teaser = TeaserBlock()
    icon_bullets = IconBulletsBlock(icon="rectangle-list")
    #cards = CardsBlock(icon="table-list", group="Cards")
    #logo_cards = LogoCardsBlock(icon="images", group="Cards")
    cta = CTABlock(group="Call to action")
    standalone_cta = StandaloneCTABlock(group="Call to action")
    #standalone_quote = StandaloneQuoteBlock(group="Quotes")
    #multiple_quotes = MultipleQuoteBlock(group="Quotes")
    video = VideoBlock()
    """get_started_block = SnippetChooserBlock(
        "core.GetStartedSnippet",
        icon="table-list",
        template="patterns/components/streamfields/get_started_block/get_started_block.html",
    )
    sign_up_form = SnippetChooserBlock(
        "core.SignupFormSnippet",
        icon="envelope-open-text",
        template="patterns/components/streamfields/sign_up_form_block/sign_up_form_block.html",
    )"""
    #comparison_table = ComparisonTableBlock()
    #logos = LogoBlock(group="Logos")

class FAQItemsBlock(blocks.StructBlock):
    heading = blocks.CharBlock(
        required=False,
        help_text="Section heading"
    )
    sub_heading = blocks.CharBlock(
        required=False,
        help_text="Section subheading"
    )
    faqs = blocks.ListBlock(
        blocks.StructBlock([
            ("question", blocks.CharBlock(max_length=255, help_text="FAQ question")),
            ("answer", blocks.TextBlock(help_text="FAQ answer")),
        ]),
        help_text="Frequently asked questions and answers"
    )

    class Meta:
        icon = "help"
        label = "FAQ Items"
    
class FictionaryItemBlock(blocks.StructBlock):
    pos = blocks.ChoiceBlock(
        choices=[
            ('noun', 'Noun'),
            ('verb', 'Verb'),
            ('adj', 'Adjective'),
            ('adv', 'Adverb'),
            ('nm', 'Still life'),
            ('ot', 'Other'),
        ],
        label="Part of Speech"
    )
    language = blocks.ChoiceBlock(
        choices=settings.LANGUAGES,
        label="Language"
    )
    title = blocks.CharBlock(required=True, max_length=255)
    definition = blocks.TextBlock(required=True, max_length=1000)
    motivation = blocks.TextBlock(required=False, max_length=5000)
    example = blocks.TextBlock(required=False, max_length=5000)
    synonyms = blocks.ListBlock(blocks.CharBlock(label="Synonym", required=False), required=False)

    class Meta:
        label = "Fictionary Item"
        icon = "doc-full"

class TableRowTagBlock(blocks.StructBlock):
    label = blocks.CharBlock(max_length=50, required=False)
    importance = blocks.ChoiceBlock(
        choices=[
            ('high', 'High'),
            ('medium', 'Medium'),
            ('low', 'Low'),
        ],
        default='medium',
    )

    class Meta:
        icon = "tag"
        label = "Tag"


class TableRowBlock(blocks.StructBlock):
    title = blocks.CharBlock()
    description = blocks.RichTextBlock(required=False)
    type = blocks.ChoiceBlock(choices=[
        ('currency', 'Currency'),
        ('price_range', 'Price Range'),
        ('percentage', 'Percentage'),
        ('integer', 'Integer'),
        ('text', 'Text'),
    ], required=False)
    currency_sign = blocks.CharBlock(
        required=False,
        max_length=5,
        help_text="e.g. €, $, £, CHF — used for Currency and Price Range types"
    )
    number = blocks.DecimalBlock(required=False, help_text="Value — or lower bound for Price Range")
    number_to = blocks.DecimalBlock(required=False, help_text="Upper bound — only for Price Range")
    remark = blocks.CharBlock(required=False)
    tags = blocks.ListBlock(
        TableRowTagBlock(),
        min_num=0,
        max_num=5,
        required=False,
        help_text="Up to 5 tags"
    )

    class Meta:
        icon = "list-ul"
        label = "Table Row"

class ManualTableBlock(blocks.StructBlock):
    caption = blocks.CharBlock(required=False)
    rows = blocks.ListBlock(TableRowBlock())

    class Meta:
        icon = "table"
        label = "Manual Table"
        form_classname = "collapsible collapsed"

class SpreadsheetBlock(blocks.StructBlock):
    caption = blocks.CharBlock(required=False)
    file = DocumentChooserBlock(
        help_text="Upload a .csv or .xlsx file via the Documents section first"
    )
    sheet_name = blocks.CharBlock(
        required=False,
        help_text="Sheet/tab name to display (leave empty for first sheet)"
    )
    headers = blocks.ListBlock(
        blocks.CharBlock(label="Column header"),
        help_text="Enter column headers — these define the columns shown to the frontend"
    )
    data_start_row = blocks.IntegerBlock(
        default=1,
        help_text="Row number where data begins (1 = first row of the file, 2 = second, etc.)"
    )

    def get_api_representation(self, value, context=None):
        import csv
        import io

        doc = value.get('file')
        caption = value.get('caption', '')
        custom_headers = list(value.get('headers') or [])
        data_start = int(value.get('data_start_row') or 1) - 1
        sheet = value.get('sheet_name') or None

        if not doc:
            return {'caption': caption, 'headers': custom_headers, 'rows': []}

        file_name = doc.file.name
        all_rows = []

        try:
            try:
                path = doc.file.path
                if file_name.endswith('.csv'):
                    with open(path, newline='', encoding='utf-8') as f:
                        all_rows = list(csv.reader(f))
                elif file_name.endswith('.xlsx'):
                    import openpyxl
                    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
                    ws = wb[sheet] if sheet and sheet in wb.sheetnames else wb.active
                    all_rows = [
                        [str(c) if c is not None else '' for c in row]
                        for row in ws.iter_rows(values_only=True)
                    ]
            except NotImplementedError:
                with doc.file.open('rb') as f:
                    raw = f.read()
                if file_name.endswith('.csv'):
                    all_rows = list(csv.reader(io.StringIO(raw.decode('utf-8'))))
                elif file_name.endswith('.xlsx'):
                    import openpyxl
                    wb = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
                    ws = wb[sheet] if sheet and sheet in wb.sheetnames else wb.active
                    all_rows = [
                        [str(c) if c is not None else '' for c in row]
                        for row in ws.iter_rows(values_only=True)
                    ]

        except Exception as e:
            return {'caption': caption, 'headers': custom_headers, 'rows': [], 'error': str(e)}

        return {
            'caption': caption,
            'headers': custom_headers,
            'rows': all_rows[data_start:],
        }

    class Meta:
        icon = "doc-full"
        label = "Spreadsheet Upload"
        form_classname = "collapsible collapsed"

class DiagramBlock(StructBlock):
    """
    Inline SVG diagram block. Upload the SVG via Documents, then reference it here.
    Exposes { url, title, caption } to the frontend.
    """
    diagram = DocumentChooserBlock(
        help_text="Upload an SVG file via Documents, then select it here."
    )
    caption = CharBlock(required=False, help_text="Optional caption shown below the diagram.")

    def get_api_representation(self, value, context=None):
        doc = value.get('diagram')
        if not doc:
            return None
        return {
            'url': doc.file.url,
            'title': doc.title,
            'caption': value.get('caption', ''),
        }

    class Meta:
        icon = "image"
        label = "Diagram"
        form_classname = "collapsible collapsed"