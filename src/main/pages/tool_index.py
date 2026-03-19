# src/main/pages/Tool_index.py
from django.utils.translation import gettext_lazy as _
from wagtail.models import PageManager
from wagtail_headless_preview.models import HeadlessPreviewMixin
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel
from .base import BasePage
from main.mixins import ToolItemMixin  # ← Import the mixin

class ToolIndexPage(HeadlessPreviewMixin, BasePage):
    intro = RichTextField(blank=True, help_text="Describe your page, briefly")
    description = RichTextField(blank=True, help_text="Describe your page in more detail")

    content_panels = BasePage.content_panels + [
        FieldPanel('intro'),
        FieldPanel('description'),
    ]
    
    parent_page_types = ['HomePage']
    
    @classmethod
    def allowed_subpage_models(cls):
        """
        Automatically return all page models that have ToolItemMixin.
        
        How it works:
        1. Gets all registered models from Django
        2. Checks each model if it inherits from ToolItemMixin
        3. Returns list of all models that have the mixin
        
        Result: Any page with ToolItemMixin can be created under ToolIndexPage
        automatically, without updating this code!
        """
        from django.apps import apps
        
        models = []
        # Loop through all models in the 'main' app
        for model in apps.get_models():
            # Check if this model:
            # 1. Is a subclass of ToolItemMixin (has the marker)
            # 2. Is in the 'main' app (your app)
            # 3. Is not the mixin itself
            if (issubclass(model, ToolItemMixin) and 
                model._meta.app_label == 'main' and
                model != ToolItemMixin):
                models.append(model)
        
        return models
    
    extra_panels = BasePage.extra_panels
    serializer_class = "main.pages.ToolIndexPageSerializer"
    objects: PageManager
    
    class Meta:
        verbose_name = _("ToolIndex")