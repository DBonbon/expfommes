# src/teki/wagtail_hooks.py
# teki/wagtail_hooks.py
from django.templatetags.static import static
from django.utils.html import format_html
from wagtail import hooks
from wagtail.admin.rich_text.editors.draftail import features as draftail_features
from wagtail.admin.rich_text.converters.html_to_contentstate import InlineStyleElementHandler
from django.db.models import Q
from wagtail.models import GroupPagePermission
from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet, SnippetViewSetGroup
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from main.snippets.topic_graph import TopicRelationship, RelationshipScope
from main.snippets.footer import FooterMenu
from wagtail.admin.rich_text.editors.draftail.features import InlineStyleFeature
from wagtail import hooks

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


class TopicRelationshipViewSet(SnippetViewSet):
    model = TopicRelationship
    icon = "link"
    list_display = ["__str__", "relation_type", "confidence", "is_user_hypothesis"]
    list_filter = ["relation_type", "confidence", "is_user_hypothesis", "scope"]
    search_fields = ["from_topic__title", "to_topic__title", "note"]
    panels = [
        MultiFieldPanel([
            FieldPanel("from_topic"),
            FieldPanel("relation_type"),
            FieldPanel("to_topic"),
        ], heading="Relationship"),
        MultiFieldPanel([
            FieldPanel("confidence"),
            FieldPanel("scope"),
            FieldPanel("is_user_hypothesis"),
            FieldPanel("note"),
        ], heading="Metadata"),
    ]


class TopicGraphGroup(SnippetViewSetGroup):
    menu_label = "Topic graph"
    icon = "diagram"
    items = [RelationshipScopeViewSet, TopicRelationshipViewSet]


register_snippet(TopicGraphGroup)

class FooterMenuViewSet(SnippetViewSet):
    model = FooterMenu
    icon = "list-ul"
    menu_label = "Footer"
    list_display = ["name"]
    panels = [
        FieldPanel("name"),
        FieldPanel("columns"),
        FieldPanel("copyright"),
    ]

register_snippet(FooterMenuViewSet)


@hooks.register('register_rich_text_features')
def register_superscript_feature(features):
    features.register_editor_plugin(
        'draftail', 'superscript',
        draftail_features.InlineStyleFeature({
            'type': 'SUPERSCRIPT',
            'label': 'x²',
            'description': 'Superscript',
        })
    )
    features.register_converter_rule('contentstate', 'superscript', {
        'from_database_format': {'sup': InlineStyleElementHandler('SUPERSCRIPT')},
        'to_database_format': {'style_map': {'SUPERSCRIPT': 'sup'}},
    })

@hooks.register('register_rich_text_features')
def register_subscript_feature(features):
    features.register_editor_plugin(
        'draftail', 'subscript',
        draftail_features.InlineStyleFeature({
            'type': 'SUBSCRIPT',
            'label': 'x₂',
            'description': 'Subscript',
        })
    )
    features.register_converter_rule('contentstate', 'subscript', {
        'from_database_format': {'sub': InlineStyleElementHandler('SUBSCRIPT')},
        'to_database_format': {'style_map': {'SUBSCRIPT': 'sub'}},
    })

# --- Members-only "Dashboard" sidebar link -------------------------------
# Members land on their own page after login (RedirectMembersToOwnPage-
# Middleware); this gives them a visible way back to the dashboard.
from django.urls import reverse as _reverse_dash
from wagtail import hooks as _hooks_dash
from wagtail.admin.menu import MenuItem as _MenuItemDash


class MemberDashboardMenuItem(_MenuItemDash):
    def is_shown(self, request):
        user = request.user
        if not user.is_authenticated or user.is_superuser:
            return False
        names = {n.lower() for n in user.groups.values_list("name", flat=True)}
        names = {n for n in names if not n.startswith("member-own-")}
        return names == {"members"}


@_hooks_dash.register("register_admin_menu_item")
def register_member_dashboard_menu_item():
    return MemberDashboardMenuItem(
        "Dashboard",
        _reverse_dash("wagtailadmin_home") + "?dashboard=1",
        name="member-dashboard",
        icon_name="home",
        order=50,
    )
