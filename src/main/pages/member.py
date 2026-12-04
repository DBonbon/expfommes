# src/main/pages/member.py
from django.utils.translation import gettext_lazy as _
from django.db import models
from django.conf import settings
from django.forms import CheckboxSelectMultiple
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from main.pages.base import PageKind
from .base import BasePage
from wagtail.fields import RichTextField, StreamField
import logging
from modelcluster.fields import ParentalKey, ParentalManyToManyField
from wagtail.models import Orderable
from main.blocks.page_blocks import HomePageStoryBlock

logger = logging.getLogger(__name__)

class MemberPage(HeadlessPreviewMixin, BasePage):
    PAGE_KIND = PageKind.DETAIL
    parent_page_types = ['MembersIndexPage']
    subpage_types = [
        'main.GovLandingPage',
        'FictionaryPage',
        'SectionLandingPage',
        'SectionIndexPage',
        'SectionContentPage',
        'TopicPage',
        'ArticlePage',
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

    governance_enabled = models.BooleanField(
        default=False,
        verbose_name=_("Governance enabled"),
        help_text=_(
            "Lets this member create their own governance structures (constitution, "
            "registry, bodies). Turned on by Fommes staff, not by the member."
        ),
    )
    draft = RichTextField(
        blank=True,
        verbose_name="Draft",
        help_text="Add here your draft notes – this field will not be published online. This field is optional and can remain blank.",
    )
    topics = ParentalManyToManyField(
        'main.TopicPage',
        blank=True,
        related_name='memberpage_set',
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='member_pages',
        help_text=_("Link this member page to a user account")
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
   
    brand_name = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional brand display name",
    )
    logo = models.ForeignKey(
        "customimage.CustomImage",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text="Optional logo for this member section",
    )

    settings_panels = BasePage.settings_panels + [
        MultiFieldPanel(
            [FieldPanel("brand_name"), FieldPanel("logo")],
            heading="Sidebar brand",
            classname="collapsed",
        ),
    ]

    content_panels = BasePage.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
        FieldPanel("topics", widget=CheckboxSelectMultiple),
        FieldPanel('user'),
        InlinePanel('categories', label="Select categories this member focuses on"),
        FieldPanel("draft"),
        FieldPanel("governance_enabled", permission="superuser"),
    ]
   
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.MemberPageSerializer"
    objects: PageManager
    
    def save(self, *args, **kwargs):
        # Update article count
        if self.pk:
            self.article_count = self.get_articles().count()
        
        logger.info(f"Saving MemberPage: {self.title}")
        result = super().save(*args, **kwargs)
        logger.info(f"MemberPage saved successfully: {self.id}")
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
        verbose_name = _("Member")


class MemberPageCategory(Orderable):
    """Link between MemberPage and Category"""
    page = ParentalKey(
        'MemberPage',
        on_delete=models.CASCADE,
        related_name='categories'
    )
    category = models.ForeignKey(
        'main.Category',  # Adjust if Category is in different app
        on_delete=models.CASCADE,
        related_name='member_pages'
    )
    
    panels = [
        FieldPanel('category'),
    ]
    
    class Meta:
        unique_together = [['page', 'category']]