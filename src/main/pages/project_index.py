# src/main/pages/project_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from .base import BasePage
from ..mixins import ProjectItemMixin  # ← Import the mixin

class ProjectIndexPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, help_text="Describe your page, briefly")
    
    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
    ]
    
    parent_page_types = ['HomePage']
    # REMOVE subpage_types - we'll use allowed_subpage_models() instead
    
    @classmethod
    def allowed_subpage_models(cls):
        """
        Automatically return all page models that have ProjectItemMixin.
        
        How it works:
        1. Gets all registered models from Django
        2. Checks each model if it inherits from ProjectItemMixin
        3. Returns list of all models that have the mixin
        
        Result: Any page with ProjectItemMixin can be created under ProjectIndexPage
        automatically, without updating this code!
        """
        from django.apps import apps
        
        models = []
        # Loop through all models in the 'main' app
        for model in apps.get_models():
            # Check if this model:
            # 1. Is a subclass of ProjectItemMixin (has the marker)
            # 2. Is in the 'main' app (your app)
            # 3. Is not the mixin itself
            if (issubclass(model, ProjectItemMixin) and 
                model._meta.app_label == 'main' and
                model != ProjectItemMixin):
                models.append(model)
        
        return models
    
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ProjectIndexPageSerializer"
    objects: PageManager
    
    class Meta:
        verbose_name = _("ProjectIndex")