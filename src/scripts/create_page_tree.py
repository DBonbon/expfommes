# src/scripts/create_page_tree.py
"""
Ad-hoc content creation script — Fommes page tree
Location: src/scripts/content/create_page_tree.py

Usage (local):
    docker-compose exec python python manage.py shell < scripts/content/create_page_tree.py

Usage (production / Render):
    python manage.py shell < scripts/content/create_page_tree.py

What it does:
    - Finds the English HomePage (id=3 on both envs)
    - Creates the full page tree under it
    - Publishes all pages except those marked [DRAFT]
    - Sets is_nav_group=True where specified
    - Populates the `draft` field with planning notes where available
"""

import re
from django.db import transaction
from main.pages.home import HomePage
from main.pages.section.section_landing import SectionLandingPage
from main.pages.section.section_content import SectionContentPage
from main.pages.section.section_index import SectionIndexPage


# ---------------------------------------------------------------------------
# Draft notes (from Mind_MapSite.notes.md)
# ---------------------------------------------------------------------------
DRAFT_NOTES = {
    "mission": (
        "Start where all children are sections of the main page, and extend if needed. "
        "i.e. mission statement, association, why now, why trust us?"
    ),
    "constraints": (
        "Start with all children as sections and extend as needed. "
        "First provide some info, then about main points. "
        "The accordion items: who can join, fact based, non-inclusive equality, "
        "in the pipeline, mediation."
    ),
    "what it takes abstraction": (
        "Theory of change, social movement evolution, negotiations tools, wisdom."
    ),
    "practical actions": (
        "Actions that follow human dynamics, logic. Not small actions, "
        "ex: grassroots change for language."
    ),
    "tools - slp": (
        "Get a short on the title, start to influence."
    ),
    "out of the box": (
        "Be relevant, become a pro / increase your impact."
    ),
    "website -": (
        "Turn visitors into supporters."
    ),
    "visibility and reach": (
        "Analytics and SEO as sections. To extend to pages if needed."
    ),
    "dedicated": (
        "Lead the change / war machine / defeat the enemy. "
        "Start with sections of current tools and in the pipeline. "
        "Extend to pages if needed — link directly to the tools — "
        "then what we build, pipeline, or what you build should be one page."
    ),
    "what we build": (
        "Start with sections of current tools and in the pipeline. "
        "Extend to pages if needed."
    ),
    "about": (
        "In depth knowledge about each of the children."
    ),
    "why it matters": (
        "Double headed monster: "
        "1. Carte blanche for legitimate and banalize the abuse, the violence, the oppression — nourish the problem. "
        "2. It hides the problem — it depicts a reality in which nothing is wrong, "
        "detached from reality, imaginary reality."
    ),
    "how it works": (
        "Many reasons: ignorance, evil, stupidity. Its hard if impossible to catch. "
        "The bottom line is: it creates the illusion that acting against it is bad in itself — "
        "shaming, isolating, fake equality of human rights — liberty vs the right to abuse. "
        "It happens simply because people can do it — either directly abuse, or simply ignore it."
    ),
    "take action": (
        "Make it impossible to ignore. Expose the abuse. "
        "Raise awareness and show people how it improves their lives. "
        "Drive grassroot change."
    ),
    "be real": (
        "This will show two sections: "
        "Explore — quizzes to verify your position / vision. "
        "Learn — refers to the articles. Later the articles should be grouped by lessons / groups "
        "so users can actually work on them."
    ),
}


def get_draft(title):
    return DRAFT_NOTES.get(title.lower().strip(), "")




def add_page(parent, page_class, title, slug,
             is_nav_group=False, publish=True, draft_note=""):
    """
    Create a child page under parent.
    publish=False  → saved as draft only (not live)
    """
    page = page_class(
        title=title,
        slug=slug,
        draft=draft_note,
        is_nav_group=is_nav_group,
        live=publish,
    )
    parent.add_child(instance=page)
    if publish:
        page.save_revision().publish()
    else:
        page.save_revision()
    status = "[DRAFT] " if not publish else ""
    nav = "[nav_group] " if is_nav_group else ""
    print(f"  {status}{nav}{page_class.__name__}: {title}")
    return page


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
print("Starting page tree creation...")

home = HomePage.objects.filter(locale__language_code='en').first()
if not home:
    raise Exception("English HomePage not found.")
print(f"Found HomePage: '{home.title}' (id={home.id})\n")

with transaction.atomic():

    # ----------------------------------------------------------------
    # about
    # ----------------------------------------------------------------
    about = add_page(home, SectionLandingPage, "about", "about",
                     draft_note=get_draft("about"))

    us = add_page(about, SectionLandingPage, "us", "us")
    add_page(us, SectionContentPage, "mission", "mission",
             draft_note=get_draft("mission"))
    policies = add_page(us, SectionContentPage, "policies", "policies",
                        is_nav_group=True)
    add_page(policies, SectionContentPage, "coockies", "coockies")
    add_page(policies, SectionContentPage, "terms of", "terms-of")
    add_page(policies, SectionContentPage, "privacy", "privacy")
    add_page(us, SectionContentPage, "contact", "contact")

    manas = add_page(about, SectionLandingPage, "manas", "manas")
    community = add_page(manas, SectionContentPage, "community", "community",
                         is_nav_group=True)
    add_page(community, SectionContentPage, "vision- advantages", "vision-advantages")
    add_page(community, SectionContentPage, "evolution", "evolution")
    add_page(community, SectionContentPage, "dynamics", "dynamics")
    add_page(community, SectionContentPage,
             "tools, collboatrateion, forum etc", "tools-collboatrateion-forum-etc")
    add_page(community, SectionContentPage,
             "flywheel - under evolution?", "flywheel-under-evolution")

    join = add_page(manas, SectionContentPage, "join", "join", is_nav_group=True)
    add_page(join, SectionContentPage, "what you get", "what-you-get")
    add_page(join, SectionContentPage, "FAQ", "faq")
    add_page(join, SectionContentPage, "to whom", "to-whom")

    add_page(manas, SectionContentPage, "constraints", "constraints",
             draft_note=get_draft("constraints"))

    irrev = add_page(about, SectionLandingPage, "irreversibility", "irreversibility")
    current_state = add_page(irrev, SectionContentPage, "current state", "current-state")
    add_page(current_state, SectionContentPage, "fragmentation", "fragmentation")
    add_page(current_state, SectionContentPage, "discontinuity", "discontinuity")
    add_page(current_state, SectionContentPage, "hidden bias", "hidden-bias")
    add_page(current_state, SectionContentPage,
             "wok-attackable movement", "wok-attackable-movement")
    add_page(current_state, SectionContentPage,
             "lack organisation/infra-structure", "lack-organisation-infra-structure")
    add_page(current_state, SectionContentPage, "lack of resources", "lack-of-resources")
    add_page(current_state, SectionContentPage,
             "easy to ignore-neglect", "easy-to-ignore-neglect")
    add_page(current_state, SectionContentPage, "bad image", "bad-image")

    human_state = add_page(irrev, SectionContentPage, "human state", "human-state")
    add_page(human_state, SectionContentPage,
             "what it takes abstraction", "what-it-takes-abstraction",
             draft_note=get_draft("what it takes abstraction"))
    how_fommes = add_page(human_state, SectionContentPage,
                          "how fommes address this?", "how-fommes-address-this",
                          is_nav_group=True)
    add_page(how_fommes, SectionContentPage, "practical actions", "practical-actions",
             draft_note=get_draft("practical actions"))
    add_page(how_fommes, SectionContentPage, "community design", "community-design")
    add_page(how_fommes, SectionContentPage, "it tools", "it-tools")
    add_page(human_state, SectionContentPage,
             "how the community addresses it", "how-the-community-addresses-it")

    # ----------------------------------------------------------------
    # tools - SLP
    # ----------------------------------------------------------------
    tools_slp = add_page(home, SectionLandingPage, "tools - SLP", "tools-slp",
                         draft_note=get_draft("tools - slp"))

    add_page(tools_slp, SectionIndexPage, "Tools index", "tools-index")

    otb = add_page(tools_slp, SectionLandingPage, "out of the box", "out-of-the-box",
                   draft_note=get_draft("out of the box"))
    website_tool = add_page(otb, SectionContentPage, "website -", "website-tool",
                            is_nav_group=True, draft_note=get_draft("website -"))
    publication = add_page(website_tool, SectionContentPage,
                           "publication", "publication", is_nav_group=True)
    add_page(publication, SectionContentPage, "publish anything", "publish-anything")
    add_page(publication, SectionContentPage,
             "your data (your space)", "your-data-your-space")
    add_page(publication, SectionContentPage, "build to scale", "build-to-scale")
    add_page(publication, SectionContentPage, "members only", "members-only")
    manage = add_page(website_tool, SectionContentPage,
                      "manage & organize?", "manage-organize", is_nav_group=True)
    add_page(manage, SectionContentPage, "users & groups", "users-groups")
    add_page(manage, SectionContentPage, "filter & search", "filter-search")
    add_page(manage, SectionContentPage, "draft and workflow", "draft-and-workflow")
    add_page(website_tool, SectionContentPage,
             "visibility and reach", "visibility-and-reach",
             draft_note=get_draft("visibility and reach"))
    add_page(otb, SectionContentPage, "community plateform", "community-plateform")
    add_page(otb, SectionContentPage, "Documentation", "documentation")

    dedicated = add_page(tools_slp, SectionLandingPage, "dedicated", "dedicated",
                         draft_note=get_draft("dedicated"))
    add_page(dedicated, SectionContentPage, "what we build", "what-we-build",
             draft_note=get_draft("what we build"))
    add_page(dedicated, SectionContentPage, "what you build", "what-you-build",
             publish=False)
    add_page(dedicated, SectionContentPage, "request a tool", "request-a-tool")

    rmv = add_page(tools_slp, SectionContentPage,
                   "the real market value", "the-real-market-value")
    add_page(rmv, SectionContentPage, "website", "website-value")
    add_page(rmv, SectionContentPage, "dedicated tools", "dedicated-tools")
    add_page(rmv, SectionContentPage, "why it's free", "why-its-free", publish=False)

    # ----------------------------------------------------------------
    # knowledge
    # ----------------------------------------------------------------
    knowledge = add_page(home, SectionLandingPage, "knowledge", "knowledge")

    about_k = add_page(knowledge, SectionContentPage, "about", "about-knowledge",
                       is_nav_group=True, draft_note=get_draft("about"))
    add_page(about_k, SectionContentPage, "why it matters", "why-it-matters",
             draft_note=get_draft("why it matters"))
    add_page(about_k, SectionContentPage, "how it works", "how-it-works",
             draft_note=get_draft("how it works"))
    add_page(about_k, SectionContentPage, "Take Action", "take-action",
             draft_note=get_draft("take action"))

    add_page(knowledge, SectionContentPage, "be real", "be-real",
             draft_note=get_draft("be real"))

    lang_hub = add_page(knowledge, SectionLandingPage, "language hub", "language-hub")
    add_page(lang_hub, SectionContentPage, "Why it Matters", "language-why-it-matters",
             publish=False, draft_note=get_draft("why it matters"))
    add_page(lang_hub, SectionContentPage, "How it Works", "language-how-it-works",
             publish=False, draft_note=get_draft("how it works"))
    add_page(lang_hub, SectionContentPage, "Take Action", "language-take-action",
             draft_note=get_draft("take action"))

    media_hub = add_page(knowledge, SectionLandingPage, "media hub", "media-hub")
    add_page(media_hub, SectionContentPage, "Why it Matters", "media-why-it-matters",
             publish=False, draft_note=get_draft("why it matters"))
    add_page(media_hub, SectionContentPage, "How it Works", "media-how-it-works",
             publish=False, draft_note=get_draft("how it works"))
    add_page(media_hub, SectionContentPage, "Take Action", "media-take-action",
             publish=False, draft_note=get_draft("take action"))

    fin_hub = add_page(knowledge, SectionLandingPage, "financial hub", "financial-hub")
    add_page(fin_hub, SectionContentPage, "Why it Matters", "financial-why-it-matters",
             publish=False, draft_note=get_draft("why it matters"))
    add_page(fin_hub, SectionContentPage, "How it Works", "financial-how-it-works",
             publish=False, draft_note=get_draft("how it works"))
    add_page(fin_hub, SectionContentPage, "Take Action", "financial-take-action",
             publish=False, draft_note=get_draft("take action"))

print("\nDone. Page tree created successfully.")