# src/main/blocks/page_blocks.py
from wagtail.blocks import (
    RichTextBlock,
    CharBlock,
    ChoiceBlock,
    StructBlock,
    ListBlock,
    TextBlock,
)
from wagtail.blocks import StreamBlock
from .blocks import (  # Import all the component blocks you need
    HeroBlock,
    HeadlineBlock,
    HighlightBlock,
    TeaserBlock,
    StandaloneCTABlock,
    IconBulletsBlock,
    ToolsShowcaseBlock,
    LogoGridBlock,
    VideoBlock,
    FAQItemsBlock,
    CTABlock,
    ImageText,
    CarouselBlock,
    FeatureBlock,
    RichTextBlockWithFootnotes,
    CodeBlock,
    CustomImageChooserBlock,
    ManualTableBlock,
    SpreadsheetBlock,
    ConceptTaggedRichTextWithFootnotes,
    DiagramBlock,
    # ... etc
)
from wagtail.embeds.blocks import EmbedBlock
from django.conf import settings


class ArticleBlock(StreamBlock):
    h1 = CharBlock(group="Text")
    h2 = CharBlock(group="Text")
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes', 'superscript', 'subscript', 'superscript', 'subscript'], group="Text")
    image_text = ImageText(group="Media")
    carousel_image = CarouselBlock(group="Media")
    thumbnail_gallery = ListBlock(CustomImageChooserBlock(), group="Media")
    diagram = DiagramBlock(required=False, group="Media")
    code = CodeBlock(required=False, group="Data")
    manual_table = ManualTableBlock(group="Data")
    spreadsheet = SpreadsheetBlock(group="Data")

class PillarBlock(StreamBlock):
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes', 'superscript', 'subscript'], group="Text")
    headline = HeadlineBlock(group="Text")
    highlight = HighlightBlock(group="Text")
    teaser = TeaserBlock(group="Components")
    icon_bullets = IconBulletsBlock(icon="rectangle-list", group="Components")
    FAQ = FAQItemsBlock(required=False, group="Components")
    cta = CTABlock(group="Call to action")
    standalone_cta = StandaloneCTABlock(group="Call to action")
    video = VideoBlock(group="Media")
    diagram = DiagramBlock(required=False, group="Media")
    manual_table = ManualTableBlock(group="Data")
    spreadsheet = SpreadsheetBlock(group="Data")

class HomePageStoryBlock(StreamBlock):
    hero = HeroBlock(required=False, group="Text")
    headline = HeadlineBlock(required=False, group="Text")
    highlight = HighlightBlock(required=False, group="Text")
    teaser = TeaserBlock(required=False, group="Components")
    icon_bullets = IconBulletsBlock(required=False, group="Components")
    tools_showcase = ToolsShowcaseBlock(required=False, group="Components")
    FAQ = FAQItemsBlock(required=False, group="Components")
    standalone_cta = StandaloneCTABlock(required=False, group="Call to action")
    logos = LogoGridBlock(required=False, group="Media")
    video = VideoBlock(required=False, group="Media")
    embed = EmbedBlock(required=False, group="Media")

    class Meta:
        block_counts={
            'hero': {'max_num': 1},
            'teaser': {'max_num': 6},
            'join_us': {'max_num': 1},
        }

class DevPageBlock(StreamBlock):
    hero = HeroBlock(required=False, group="Text")
    headline = HeadlineBlock(required=False, group="Text")
    highlight = HighlightBlock(required=False, group="Text")
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes'], group="Text")
    carousel_image = CarouselBlock(required=False, group="Media")
    icon_bullets = IconBulletsBlock(required=False, group="Components")
    tools_showcase = ToolsShowcaseBlock(required=False, group="Components")
    logos = LogoGridBlock(required=False, group="Media")
    video = VideoBlock(required=False, group="Media")
    embed = EmbedBlock(required=False, group="Media")

    class Meta:
        block_counts={
            'hero': {'max_num': 1},
        }

class AboutBlock(StreamBlock):
    headline = HeadlineBlock(required=False, group="Text")
    highlight = HighlightBlock(required=False, group="Text")
    standalone_cta = StandaloneCTABlock(required=False, group="Call to action")

    class Meta:
        block_counts={}