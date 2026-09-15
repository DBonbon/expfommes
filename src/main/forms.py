# src/main/forms.py
# main/forms.py
from wagtail.admin.forms import WagtailAdminPageForm

class TopicsFilteredForm(WagtailAdminPageForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if 'topics' in self.fields:
            from main.pages.topic import TopicPage
            from wagtail.models import Locale
            en_locale = Locale.objects.filter(language_code='en').first()
            if en_locale:
                self.fields['topics'].queryset = TopicPage.objects.filter(
                    locale=en_locale, live=True
                )