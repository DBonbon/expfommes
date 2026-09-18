# src/main/forms.py
# main/forms.py
from django import forms
from wagtail.admin.forms import WagtailAdminPageForm


class BasePageForm(WagtailAdminPageForm):
    def clean_title(self):
        title = self.cleaned_data.get("title")
        if not title:
            return title

        parent = getattr(self, "parent_page", None) or (
            self.instance.get_parent() if self.instance.pk else None
        )
        if parent:
            dupes = parent.get_children().filter(title__iexact=title, locale=parent.locale)
            if self.instance.pk:
                dupes = dupes.exclude(pk=self.instance.pk)
            if dupes.exists():
                raise forms.ValidationError("A page with this title already exists under this parent.")
        return title


class TopicsFilteredForm(BasePageForm):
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