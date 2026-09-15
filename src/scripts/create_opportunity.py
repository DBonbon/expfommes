# src/scripts/create_opportunity.py
# ==== imports ====
from django.core.serializers.json import DjangoJSONEncoder
from django.utils.timezone import now
from wagtail.models import Page
try:
    from main.models import PlatformPage
except Exception:
    from main.pages.models import PlatformPage

import json
from django.utils.text import slugify


# ==== helpers ====
def print_sections(page):
    data = getattr(page.sections, "raw_data", None) or getattr(page.sections, "stream_data", []) or []
    print("---- sections (len=%s) ----" % len(data))
    print(json.dumps(data, ensure_ascii=False, indent=2, cls=DjangoJSONEncoder))


def find_about_parent():
    """
    Try sensible ways to locate the About parent page.
    """
    qs = Page.objects.live().specific()
    # Most specific first: /en/about/ or /about/
    cands = qs.filter(url_path__icontains="/en/about/")
    if not cands.exists():
        cands = qs.filter(url_path__icontains="/about/")
    # Fallbacks by slug/title
    if not cands.exists():
        cands = qs.type(PlatformPage).filter(slug="about")
    if not cands.exists():
        cands = qs.filter(title__iexact="About")
    if not cands.exists():
        raise RuntimeError("Parent 'About' page not found. Please create it first.")
    print(f"Using About parent: id={cands.first().id} title={cands.first().title!r} url_path={cands.first().url_path}")
    return cands.first()


def find_or_create_opportunity(parent):
    """
    Create or fetch the Opportunity PlatformPage under the given parent.
    """
    # First try direct child with suitable slug/title
    children = parent.get_children().specific().type(PlatformPage)
    opp = children.filter(slug="opportunity").first() or children.filter(title__iexact="Opportunity").first()

    if opp:
        print(f"Found existing Opportunity page: id={opp.id} live={opp.live} url_path={opp.url_path}")
        return opp, False

    # Create new
    opp = PlatformPage(
        title="Opportunity",
        slug="opportunity",
        intro=(
            "Get a real shot at the title: as a member you gain relevance and grow your impact. "
            "By motivating your public to experiment with a fumanist language, you help your community "
            "shift from words that qualify people by their genitals to a language that recognises their value."
        ),
    )
    parent.add_child(instance=opp)
    opp.save_revision().publish()
    opp = Page.objects.get(id=opp.id).specific
    print(f"Created Opportunity page: id={opp.id} live={opp.live} url_path={opp.url_path}")
    return opp, True


# ==== block definitions ====

# 1) Highlight: Individual
highlight_individual = {
    "type": "highlight",
    "value": {
        "heading": "Individual",
        "description": (
            "Fommes is a platform to publish, collaborate, and connect.\n\n"
            "It creates a pole of competence: a hub for scholars, activists, creators, and citizens.\n\n"
            "A chance to become visible and relevant by engaging the cause."
        ),
        "image": None,
        "image_on_right": False,
        "cta": {"text": "", "cta_url": None, "cta_page": None},
    },
}

# 2) Icon bullets: Individual (FA5 icons only)
iconbullets_individual = {
    "type": "icon_bullets",
    "value": {
        "heading": "Individual",
        "sub_heading": "Your voice, your chance to be relevant.",
        "icon_bullets": [
            {
                "icon": {"icon_name": "bullseye", "library": "fa"},
                "heading": "Concrete shot at change",
                "description": "This is more than joining a community — it’s an actual chance to impact society.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "balance-scale", "library": "fa"},
                "heading": "Speak equality",
                "description": "A language that speaks equality, rather than just talking about it.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "users", "library": "fa"},
                "heading": "Build visibility",
                "description": "Engage your public, connect with peers, and grow influence around the cause.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "lightbulb", "library": "fa"},
                "heading": "Spark ideas",
                "description": "Share innovative ways of expressing equality — your creativity inspires others.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "hand-rock", "library": "fa"},
                "heading": "Closing call",
                "description": "“Together we can spark the critical mass that brings gender-free language to life.”",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
        ],
    },
}

# 3) Highlight: Global / Collective
highlight_global = {
    "type": "highlight",
    "value": {
        "heading": "The Critical Mass Effect",
        "description": (
            "Language doesn’t change in isolation — it changes when enough people experiment and adopt.\n\n"
            "By publishing, speaking, and sharing differently, users stimulate the dynamics of exchange.\n\n"
            "Each new voice amplifies the chance of cultural shift."
        ),
        "image": None,
        "image_on_right": False,
        "cta": {"text": "", "cta_url": None, "cta_page": None},
    },
}

# 4) Icon bullets: Global (FA5 icons only)
iconbullets_global = {
    "type": "icon_bullets",
    "value": {
        "heading": "Global",
        "sub_heading": "From one voice to many — how change scales.",
        "icon_bullets": [
            {
                "icon": {"icon_name": "globe", "library": "fa"},
                "heading": "Language changes collectively",
                "description": "No shift happens in isolation — it takes a community experimenting together.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "comments", "library": "fa"},
                "heading": "Exchange drives change",
                "description": "Speaking and publishing differently stimulates new dynamics of culture.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "megaphone", "library": "fa"},
                "heading": "Amplify voices",
                "description": "Every new voice increases visibility and accelerates adoption of equality.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "chart-line", "library": "fa"},
                "heading": "Scale the impact",
                "description": "Each contribution adds momentum, making cultural transformation inevitable.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
            {
                "icon": {"icon_name": "seedling", "library": "fa"},
                "heading": "Plant the seed of change",
                "description": "Individual actions bloom into collective transformation across societies.",
                "cta": {"text": "", "cta_url": None, "cta_page": None},
            },
        ],
    },
}


# ==== main ====
about = find_about_parent()
page, created = find_or_create_opportunity(about)

# Build new sections (keep existing if you prefer to append)
existing = getattr(page.sections, "raw_data", None) or getattr(page.sections, "stream_data", []) or []

# Decide append vs replace
APPEND = True   # set to False to replace entirely
new_sections = (existing if APPEND else []) + [
    highlight_individual,
    iconbullets_individual,
    highlight_global,
    iconbullets_global,
]

page.sections = new_sections
rev = page.save_revision()
rev.publish()

# Reload & show final
page = Page.objects.get(id=page.id).specific
print("\n✅ Opportunity page saved & published at", now())
print_sections(page)
