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
    JoinUsBlock,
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
    h1 = CharBlock()
    h2 = CharBlock()
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes', 'superscript', 'subscript', 'superscript', 'subscript'])
    image_text = ImageText()
    #image_carousel = CarouselBlock()
    carousel_image = CarouselBlock()
    thumbnail_gallery = ListBlock(CustomImageChooserBlock())
    code = CodeBlock(required=False)
    manual_table = ManualTableBlock()        # ← add
    spreadsheet = SpreadsheetBlock()
    diagram = DiagramBlock(required=False)

class PillarBlock(StreamBlock):
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes', 'superscript', 'subscript'])
    headline = HeadlineBlock()
    highlight = HighlightBlock()
    teaser = TeaserBlock()
    icon_bullets = IconBulletsBlock(icon="rectangle-list")
    cta = CTABlock(group="Call to action")
    standalone_cta = StandaloneCTABlock(group="Call to action")
    #standalone_quote = StandaloneQuoteBlock(group="Quotes")
    #multiple_quotes = MultipleQuoteBlock(group="Quotes")
    video = VideoBlock()
    manual_table = ManualTableBlock()        # ← add
    spreadsheet = SpreadsheetBlock()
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
    diagram = DiagramBlock(required=False)
      
# ✅ Special HomePage StreamBlock (Includes Wagtail.io Blocks)
class HomePageStoryBlock(StreamBlock):
    """StreamBlock for the homepage, including various featured sections."""
    hero = HeroBlock(required=False)
    headline = HeadlineBlock(required=False)
    highlight = HighlightBlock(required=False)
    teaser = TeaserBlock(required=False)
    standalone_cta = StandaloneCTABlock(required=False)
    icon_bullets = IconBulletsBlock(required=False)
    tools_showcase = ToolsShowcaseBlock(required=False)     
    logos = LogoGridBlock(required=False)
    video = VideoBlock(required=False)      # Uploaded videos only
    embed = EmbedBlock(required=False)      # Add this line for YouTube/Vimeo  
    join_us = JoinUsBlock(required=False)   # Add Join Us section
    # MultipleQuoteBlock is included but commented out for later use
    # multiple_quotes = MultipleQuoteBlock()

    class Meta:
        block_counts={
            'hero': {'max_num': 1},
            'teaser': {'max_num': 6},
            'join_us': {'max_num': 1},  # Only one Join Us section per page
        }


class DevPageBlock(StreamBlock):
    """StreamBlock for the homepage, including various featured sections."""
    hero = HeroBlock(required=False)
    headline = HeadlineBlock(required=False)
    highlight = HighlightBlock(required=False)
    paragraph = ConceptTaggedRichTextWithFootnotes(features=['h1', 'h2', 'h3', 'h4', 'bold', 'underscore', 'italic', 'link', 'ul', 'ol', 'footnotes'])
    carousel_image = CarouselBlock(required=False) 
    #standalone_cta = StandaloneCTABlock(required=False)
    icon_bullets = IconBulletsBlock(required=False)
    tools_showcase = ToolsShowcaseBlock(required=False)     
    logos = LogoGridBlock(required=False)
    video = VideoBlock(required=False)      # Uploaded videos only
    embed = EmbedBlock(required=False)      # Add this line for YouTube/Vimeo  
    #join_us = JoinUsBlock(required=False)   # Add Join Us section
    # MultipleQuoteBlock is included but commented out for later use
    # multiple_quotes = MultipleQuoteBlock()

    class Meta:
        block_counts={
            'hero': {'max_num': 1},
             # Only one Join Us section per page
        }

class FictionaryItemBlock(StructBlock):
    pos = ChoiceBlock(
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
    language = ChoiceBlock(
        choices=settings.LANGUAGES,
        label="Language"
    )
    title = CharBlock(required=True, max_length=255)
    definition = TextBlock(required=True, max_length=1000)
    motivation = TextBlock(required=False, max_length=5000)
    example = TextBlock(required=False, max_length=5000)
    synonyms = ListBlock(CharBlock(label="Synonym", required=False), required=False)

    class Meta:
        label = "Fictionary Item"
        icon = "doc-full"

class AboutBlock(StreamBlock):
    """StreamBlock for the homepage, including various featured sections."""
    headline = HeadlineBlock(required=False)
    highlight = HighlightBlock(required=False)
    standalone_cta = StandaloneCTABlock(required=False)
    

    class Meta:
        block_counts={
         # Only one Join Us section per page
        }