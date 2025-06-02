# checking the problems


fix:

1.
remove
the
dot
after
from
from ..pages. import GamePage

to:

from ..pages import GamePage

in basse
page
there
are
problems
with the languages fiuled...? why?


class BasePageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BasePage
        fields = ['title', 'slug', 'seo', 'language_code', 'translations', 'site_setting']  # Add 'translations' here

or adding
'translations'
here:


class BasePageSerializer(serializers.ModelSerializer):
    serializer_field_mapping = (
        serializers.ModelSerializer.serializer_field_mapping.copy()
    )
    serializer_field_mapping.update(
        {fields.StreamField: wagtail_serializers.StreamField}
    )

    seo = serializers.SerializerMethodField()
    site_setting = serializers.SerializerMethodField()
    wagtail_userbar = serializers.SerializerMethodField()
    language_code = serializers.SerializerMethodField()
    translations = serializers.SerializerMethodField()

    class Meta:
        model = BasePage
        fields: List[str] = [
            "title",
            "last_published_at",
            "seo_title",
            "search_description",
            "seo",
            'translations',
            "site_setting",
            "wagtail_userbar",
        ]


I
nede
to
understand
what
are
factories and how
to
apply
them in wagtail

the
locale
factory is super
relevant
but
for that I first need to grasp the context.
