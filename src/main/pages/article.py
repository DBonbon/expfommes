# src/main/pages/article.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from wagtail.fields import RichTextField, StreamField
from wagtail.images import get_image_model
from wagtail.images.models import Image
from main.blocks.page_blocks import ArticleBlock
from main.pages.base import PageKind
from .base import BasePage
from django.db import models
from modelcluster.fields import ParentalManyToManyField, ParentalKey
import datetime
from wagtail.search import index
from taggit.models import Tag as TaggitTag
from taggit.models import TaggedItemBase
from modelcluster.models import ClusterableModel
from wagtail.models import Orderable, Page, TranslatableMixin, Site
from wagtail.contrib.routable_page.models import RoutablePageMixin, route
from modelcluster.contrib.taggit import ClusterTaggableManager
from wagtail.snippets.models import register_snippet
from django.conf import settings
from django_extensions.db.fields import AutoSlugField
from django.forms import CheckboxSelectMultiple


class ArticlePage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.CONTENT
    parent_page_types = ['MemberPage', 'SectionLandingPage', 'SectionContentPage']  # NOTE: gov-unit-authored articles need GovUnit -> SectionLanding/Content -> Article path, not yet designed (see hierarchy log)
    subpage_types = []
    
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(ArticleBlock(), use_json_field=True, default=list)
    
    cover_image = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text=_("Optional cover image. Used on article index page if no images are found in the article body.")
    )
    
    tags = ClusterTaggableManager(through="ArticlePageTag", blank=True)
    language = models.CharField(
        max_length=10,
        choices=settings.LANGUAGES,
        default=settings.LANGUAGE_CODE
    )
    post_date = models.DateTimeField(
        verbose_name="Article date", 
        default=datetime.datetime.today
    )
    featured = models.BooleanField(default=False)

    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='articlepage_set',
    )

    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel('body'),
        FieldPanel('cover_image'),
        FieldPanel('language', help_text='original language of the article'),
        InlinePanel("categories", label="Select from Fommes predefined categories"),
        FieldPanel("tags"),
        InlinePanel('footnotes', label='Footnotes'),
        FieldPanel('featured'),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel("draft"),
    ]
    
    settings_panels = Page.settings_panels + [
        FieldPanel("post_date"),
    ]
    
    search_fields = Page.search_fields + [
        index.SearchField('title'),
        index.SearchField('intro'),
    ]
    
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ArticlePageSerializer"
    objects: PageManager
    
    def get_first_image(self):
        for block in self.body:
            if block.block_type == 'image_text':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            
            elif block.block_type == 'image_carousel':
                if block.value and len(block.value) > 0:
                    image = block.value[0]
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            elif block.block_type == 'thumbnail_gallery':
                if block.value and len(block.value) > 0:
                    image = block.value[0]
                    if image:
                        return {
                            'url': image.file.url,
                            'alt': getattr(image, 'alt', ''),
                            'title': getattr(image, 'title', ''),
                            'width': image.width,
                            'height': image.height
                        }
            
            elif block.block_type == 'feature_block':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            
            elif block.block_type == 'hero':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            
            elif block.block_type == 'highlight':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
            
            elif block.block_type == 'teaser':
                image = block.value.get('image')
                if image:
                    return {
                        'url': image.file.url,
                        'alt': getattr(image, 'alt', ''),
                        'title': getattr(image, 'title', ''),
                        'width': image.width,
                        'height': image.height
                    }
        
        if self.cover_image:
            return {
                'url': self.cover_image.file.url,
                'alt': getattr(self.cover_image, 'alt', ''),
                'title': getattr(self.cover_image, 'title', ''),
                'width': self.cover_image.width,
                'height': self.cover_image.height
            }
        
        return None
    
    class Meta:
        verbose_name = _("Article")


class ArticlePageTag(TaggedItemBase):
    content_object = ParentalKey(
        'ArticlePage', 
        on_delete=models.CASCADE, 
        related_name='tagged_items'
    )

@register_snippet
class Tag(TaggitTag):
    class Meta:
        proxy = True

class ArticlePageCategory(models.Model):
    page = ParentalKey(
        "ArticlePage",
        on_delete=models.CASCADE,
        related_name="categories"
    )
    category = models.ForeignKey(
        "Category",
        on_delete=models.CASCADE,
        related_name="post_pages"
    )
    panels = [
        FieldPanel("category"),
    ]
    
    class Meta:
        unique_together = ("page", "category")