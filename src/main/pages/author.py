from django.utils.translation import gettext_lazy as _
from django.db import models
from django.conf import settings
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel
from .base import BasePage
import logging

logger = logging.getLogger(__name__)

class AuthorPage(HeadlessPreviewMixin, BasePage):
    parent_page_types = ['AuthorsPage']
    subpage_types = ['ArticlePage', 'FictionaryPage']
   
    user = models.ForeignKey(  # Changed from OneToOneField
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='author_pages',  # Changed from 'author_page'
        help_text=_("Link this author page to a user account")
    )
   
    content_panels = BasePage.content_panels + [
        FieldPanel('user'),
    ]
   
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.AuthorPageSerializer"
    objects: PageManager
    
    def save(self, *args, **kwargs):
        logger.info(f"Saving AuthorPage: {self.title}")
        result = super().save(*args, **kwargs)
        logger.info(f"AuthorPage saved successfully: {self.id}")
        return result
   
    def get_user_info(self):
        """Returns user information if linked, None otherwise."""
        try:
            if self.user:
                return {
                    'username': self.user.username,
                    'display_name': self.user.display_name or f"{self.user.first_name} {self.user.last_name}",
                    'first_name': self.user.first_name,
                    'last_name': self.user.last_name,
                    'additional_information': self.user.additional_information,
                    'photo': self.user.photo.url if self.user.photo else None,
                }
        except Exception as e:
            logger.error(f"Error in get_user_info: {e}")
        return None
   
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