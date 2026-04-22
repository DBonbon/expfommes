from django.templatetags.static import static
from django.utils.html import format_html
from wagtail import hooks
from wagtail.admin.rich_text.editors.draftail import features as draftail_features
from wagtail.admin.rich_text.converters.html_to_contentstate import InlineStyleElementHandler
from wagtail.admin.menu import MenuItem
from django.conf import settings
from django.db.models import Q
from wagtail.models import GroupPagePermission
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet, SnippetViewSetGroup
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from main.models import ConceptRelationship, RelationshipScope


try:
    import customuser.signals  # noqa
except ImportError:
    pass

try:
    import main.signals  # noqa
except ImportError:
    pass


@hooks.register("insert_global_admin_css")
def insert_global_admin_css():
    return format_html(
        '<link rel="stylesheet" type="text/css" href="{}">',
        static("teki/admin-overrides.css"),
    )


@hooks.register('register_rich_text_features')
def register_underscore_feature(features):
    feature_name = 'underscore'
    type_ = 'UNDERLINE'
    tag = 'u'

    control = {
        'type': type_,
        'label': '_',
        'description': 'Underscore',
        'style': {'textDecoration': 'underline'},
    }

    features.register_editor_plugin(
        'draftail', feature_name, draftail_features.InlineStyleFeature(control)
    )

    features.register_converter_rule('contentstate', feature_name, {
        'from_database_format': {
            tag: InlineStyleElementHandler(type_),
        },
        'to_database_format': {
            'style_map': {type_: tag},
        },
    })

    if feature_name not in features.default_features:
        features.default_features.append(feature_name)


@hooks.register('construct_explorer_page_queryset')
def show_only_own_pages(parent_page, pages, request):
    user = request.user

    if user.is_superuser:
        return pages

    add_permission_pages = GroupPagePermission.objects.filter(
        group__in=user.groups.all(),
        permission__codename='add_page'
    ).values_list('page_id', flat=True)

    return pages.filter(
        Q(owner=user) |
        Q(id__in=add_permission_pages) |
        Q(depth__lte=2)
    )


class RelationshipScopeViewSet(SnippetViewSet):
    model = RelationshipScope
    icon = "tag"
    list_display = ["name", "domain"]
    search_fields = ["name", "description"]
    panels = [
        FieldPanel("name"),
        FieldPanel("domain"),
        FieldPanel("description"),
    ]


class ConceptRelationshipViewSet(SnippetViewSet):
    model = ConceptRelationship
    icon = "link"
    list_display = ["__str__", "relation_type", "confidence", "is_user_hypothesis"]
    list_filter = ["relation_type", "confidence", "is_user_hypothesis", "scope"]
    search_fields = ["from_concept__title", "to_concept__title", "note"]
    panels = [
        MultiFieldPanel([
            FieldPanel("from_concept"),
            FieldPanel("relation_type"),
            FieldPanel("to_concept"),
        ], heading="Relationship"),
        MultiFieldPanel([
            FieldPanel("confidence"),
            FieldPanel("scope"),
            FieldPanel("is_user_hypothesis"),
            FieldPanel("note"),
        ], heading="Metadata"),
    ]


class ConceptGraphGroup(SnippetViewSetGroup):
    menu_label = "Concept graph"
    icon = "diagram"
    items = [RelationshipScopeViewSet, ConceptRelationshipViewSet]


register_snippet(ConceptGraphGroup)