from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel, FieldRowPanel
from wagtail.fields import RichTextField, StreamField
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from main.blocks.blocks import BodyBlock
from .base import BasePage
from django.db import models
from modelcluster.fields import ParentalManyToManyField, ParentalKey
from wagtail.fields import RichTextField, StreamField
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

class ArticlePage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['AuthorPage']
    subpage_types = []

    objects: PageManager
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(BodyBlock(), use_json_field=True, default=list)
    tags = ClusterTaggableManager(through="ArticlePageTag", blank=True)
    language = models.CharField(max_length=10,
                                choices=settings.LANGUAGES,
                                default=settings.LANGUAGE_CODE)
    post_date = models.DateTimeField(
        verbose_name="Game date", default=datetime.datetime.today)

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel('body'),
        FieldPanel('language', help_text='original language of the game'),
        InlinePanel("categories", label="Select from Fommes predefined categories"),
        FieldPanel("tags"),
    ]

    settings_panels = Page.settings_panels + [
        FieldPanel("post_date"),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('title'),
        index.SearchField('POS'),
    ]

    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ArticlePageSerializer"

    objects: PageManager

    class Meta:
        verbose_name = _("Article")

#Tags
class ArticlePageTag(TaggedItemBase):
    content_object = ParentalKey('ArticlePage', on_delete=models.CASCADE, related_name='tagged_items')


@register_snippet
class Tag(TaggitTag):
    class Meta:
        proxy = True

@register_snippet
class ArticleCategory(models.Model):
    name = models.CharField(max_length=255, help_text="The slug will carry the category name")
    slug = AutoSlugField(populate_from="name", editable=True)

    panels = [
        FieldPanel("name"),
    ]

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class GamePageGameCategory(models.Model):
    page = ParentalKey(
        "ArticlePage",
        on_delete=models.CASCADE,
        related_name="categories"
    )
    game_category = models.ForeignKey(
        "ArticleCategory",
        on_delete=models.CASCADE,
        related_name="post_pages"
    )

    panels = [
        FieldPanel("article_category"),
    ]

    class Meta:
        unique_together = ("page", "article_category")
