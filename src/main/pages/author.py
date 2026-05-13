from django.utils.translation import gettext_lazy as _
from django.db import models
from django.conf import settings
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel, InlinePanel
from .base import BasePage
from wagtail.fields import RichTextField, StreamField
import logging
from modelcluster.fields import ParentalKey
from wagtail.models import Orderable
from main.blocks.page_blocks import HomePageStoryBlock

logger = logging.getLogger(__name__)

class AuthorPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['AuthorsPage']
    subpage_types = [
        'FictionaryPage',
        'MemberAboutPage',
        'MemberArticleIndexPage',
        'MemberContactPage',
        'SectionLandingPage',
        'SectionIndexPage',
        'SectionContentPage',
        ]
    
    is_sidebar_root = True
    
    intro = RichTextField(blank=True, null=True, verbose_name=_("Intro"))
    body = StreamField(
        HomePageStoryBlock(),
        use_json_field=True,
        default=list,
        blank=True,
        collapsed=True,
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='author_pages',
        help_text=_("Link this author page to a user account")
    )
    
    # Article count
    article_count = models.IntegerField(
        default=0,
        editable=False,
        verbose_name=_("Article Count"),
        help_text=_("Number of published articles")
    )
    
    """featured_articles = models.ForeignKey(
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text=_("Featured articles for the authorpage"),
        verbose_name=("Article section"),
    )"""
   
    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel('user'),
        InlinePanel('categories', label="Select categories this author focuses on"),
    ]
   
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.AuthorPageSerializer"
    objects: PageManager
    
    def save(self, *args, **kwargs):
        # Update article count
        if self.pk:
            self.article_count = self.get_articles().count()
        
        logger.info(f"Saving AuthorPage: {self.title}")
        result = super().save(*args, **kwargs)
        logger.info(f"AuthorPage saved successfully: {self.id}")
        return result
   
    def get_user_info(self):
        """Returns user information if linked, None otherwise."""
        try:
            if self.user:
                info = {
                    'username': self.user.username,
                    'display_name': self.user.display_name or f"{self.user.first_name} {self.user.last_name}",
                    'first_name': self.user.first_name,
                    'last_name': self.user.last_name,
                    'additional_information': self.user.additional_information,
                    'photo': self.user.photo.url if self.user.photo else None,
                    'user_type': self.user.user_type if hasattr(self.user, 'user_type') else 'individual',
                }
                
                # Add location if not blank
                location_parts = []
                if self.user.city:
                    location_parts.append(self.user.city)
                if self.user.country:
                    location_parts.append(str(self.user.country.name))
                if location_parts:
                    info['location'] = ', '.join(location_parts)
                
                # Add social links if not blank
                if hasattr(self.user, 'social_links') and self.user.social_links:
                    info['social_links'] = self.user.social_links
                
                return info
        except Exception as e:
            logger.error(f"Error in get_user_info: {e}")
        return None
    
    def featured_articlepages(self):
        return self.articlepages().filter(featured=True)
    
    def get_articles(self):
        """Returns all live ArticlePage children of this author."""
        try:
            from .article import ArticlePage
            return ArticlePage.objects.live().child_of(self).specific()
        except Exception as e:
            logger.error(f"Error in get_articles: {e}")
            return ArticlePage.objects.none()
   
    class Meta:
        verbose_name = _("Author")


class AuthorPageCategory(Orderable):
    """Link between AuthorPage and Category"""
    page = ParentalKey(
        'AuthorPage',
        on_delete=models.CASCADE,
        related_name='categories'
    )
    category = models.ForeignKey(
        'main.Category',  # Adjust if Category is in different app
        on_delete=models.CASCADE,
        related_name='author_pages'
    )
    
    panels = [
        FieldPanel('category'),
    ]
    
    class Meta:
        unique_together = [['page', 'category']]