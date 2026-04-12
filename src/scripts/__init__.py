"""
Management command: create_page_tree
Location: src/main/management/commands/create_page_tree.py

Creates the full Fommes page tree under the existing HomePage.

Usage:
    python manage.py create_page_tree
    python manage.py create_page_tree --dry-run
"""

from django.core.management.base import BaseCommand
from django.db import transaction
from wagtail.models import Page

from main.pages.section_landing import SectionLandingPage
from main.pages.section_content import SectionContentPage
from main.pages.section_index import SectionIndexPage


# ---------------------------------------------------------------------------
# Draft notes (from Mind_MapSite.notes.md) — keyed by node title (lowercase)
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
    """Return draft note for a page title if one exists."""
    return DRAFT_NOTES.get(title.lower().strip(), "")


# ---------------------------------------------------------------------------
# Helper
# ---------------------------------------------------------------------------

def add_page(parent, page_class, title, slug, is_nav_group=False,
             publish=True, draft_note=""):
    """
    Create and add a child page under parent.
    - publish=False  → saved as draft revision only
    - is_nav_group   → sets the flag on BasePage
    - draft_note     → populates the `draft` field
    """
    page = page_class(
        title=title,
        slug=slug,
        draft=draft_note,
        is_nav_group=is_nav_group,
    )
    parent.add_child(instance=page)
    if publish:
        page.save_revision().publish()
    else:
        page.save_revision()  # saved as draft, not published
    return page


def slugify(title):
    """Simple slug: lowercase, spaces→hyphens, strip special chars."""
    import re
    s = title.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


# ---------------------------------------------------------------------------
# Command
# ---------------------------------------------------------------------------

class Command(BaseCommand):
    help = "Creates the Fommes page tree under the existing HomePage."

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Print what would be created without touching the database.",
        )

    def handle(self, *args, **options):
        dry_run = options["dry_run"]

        if dry_run:
            self.stdout.write(self.style.WARNING("DRY RUN — no changes will be saved.\n"))
            self._dry_run()
            return

        try:
            with transaction.atomic():
                self._build_tree()
        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Error: {e}"))
            raise

    # ------------------------------------------------------------------
    # Dry run — just print the intended tree
    # ------------------------------------------------------------------
    def _dry_run(self):
        lines = [
            "homepage  [existing]",
            "└── website  [SectionLandingPage, published]",
            "    ├── about  [SectionLandingPage, published]",
            "    │   ├── us  [SectionLandingPage, published]",
            "    │   │   ├── mission  [SectionContentPage, published]",
            "    │   │   ├── policies  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   ├── coockies  [SectionContentPage, published]",
            "    │   │   │   ├── terms-of  [SectionContentPage, published]",
            "    │   │   │   └── privacy  [SectionContentPage, published]",
            "    │   │   └── contact  [SectionContentPage, published]",
            "    │   ├── manas  [SectionLandingPage, published]",
            "    │   │   ├── community  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   ├── vision-advantages  [SectionContentPage, published]",
            "    │   │   │   ├── evolution  [SectionContentPage, published]",
            "    │   │   │   ├── dynamics  [SectionContentPage, published]",
            "    │   │   │   ├── tools-collboatrateion-forum-etc  [SectionContentPage, published]",
            "    │   │   │   └── flywheel-under-evolution  [SectionContentPage, published]",
            "    │   │   ├── join  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   ├── what-you-get  [SectionContentPage, published]",
            "    │   │   │   ├── faq  [SectionContentPage, published]",
            "    │   │   │   └── to-whom  [SectionContentPage, published]",
            "    │   │   └── constraints  [SectionContentPage, published]",
            "    │   └── irreversibility  [SectionLandingPage, published]",
            "    │       ├── current-state  [SectionContentPage, published]",
            "    │       │   ├── fragmentation  [SectionContentPage, published]",
            "    │       │   ├── discontinuity  [SectionContentPage, published]",
            "    │       │   ├── hidden-bias  [SectionContentPage, published]",
            "    │       │   ├── wok-attackable-movement  [SectionContentPage, published]",
            "    │       │   ├── lack-organisation-infra-structure  [SectionContentPage, published]",
            "    │       │   ├── lack-of-resources  [SectionContentPage, published]",
            "    │       │   ├── easy-to-ignore-neglect  [SectionContentPage, published]",
            "    │       │   └── bad-image  [SectionContentPage, published]",
            "    │       └── human-state  [SectionContentPage, published]",
            "    │           ├── what-it-takes-abstraction  [SectionContentPage, published]",
            "    │           ├── how-fommes-address-this  [SectionContentPage, is_nav_group=True, published]",
            "    │           │   ├── practical-actions  [SectionContentPage, published]",
            "    │           │   ├── community-design  [SectionContentPage, published]",
            "    │           │   └── it-tools  [SectionContentPage, published]",
            "    │           └── how-the-community-addresses-it  [SectionContentPage, published]",
            "    ├── tools-slp  [SectionLandingPage, published]",
            "    │   ├── tools-index  [SectionIndexPage, published]",
            "    │   ├── out-of-the-box  [SectionLandingPage, published]",
            "    │   │   ├── website  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   ├── publication  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   │   ├── publish-anything  [SectionContentPage, published]",
            "    │   │   │   │   ├── your-data-your-space  [SectionContentPage, published]",
            "    │   │   │   │   ├── build-to-scale  [SectionContentPage, published]",
            "    │   │   │   │   └── members-only  [SectionContentPage, published]",
            "    │   │   │   ├── manage-organize  [SectionContentPage, is_nav_group=True, published]",
            "    │   │   │   │   ├── users-groups  [SectionContentPage, published]",
            "    │   │   │   │   ├── filter-search  [SectionContentPage, published]",
            "    │   │   │   │   └── draft-and-workflow  [SectionContentPage, published]",
            "    │   │   │   └── visibility-and-reach  [SectionContentPage, published]",
            "    │   │   ├── community-plateform  [SectionContentPage, published]",
            "    │   │   └── documentation  [SectionContentPage, published]",
            "    │   ├── dedicated  [SectionLandingPage, published]",
            "    │   │   ├── what-we-build  [SectionContentPage, published]",
            "    │   │   ├── what-you-build  [SectionContentPage, DRAFT]",
            "    │   │   └── request-a-tool  [SectionContentPage, published]",
            "    │   └── the-real-market-value  [SectionContentPage, published]",
            "    │       ├── website-value  [SectionContentPage, published]",
            "    │       ├── dedicated-tools  [SectionContentPage, published]",
            "    │       └── why-its-free  [SectionContentPage, DRAFT]",
            "    └── knowledge  [SectionLandingPage, published]",
            "        ├── about-knowledge  [SectionContentPage, is_nav_group=True, published]",
            "        │   ├── why-it-matters  [SectionContentPage, published]",
            "        │   ├── how-it-works  [SectionContentPage, published]",
            "        │   └── take-action  [SectionContentPage, published]",
            "        ├── be-real  [SectionContentPage, published]",
            "        ├── language-hub  [SectionLandingPage, published]",
            "        │   ├── language-why-it-matters  [SectionContentPage, DRAFT]",
            "        │   ├── language-how-it-works  [SectionContentPage, DRAFT]",
            "        │   └── language-take-action  [SectionContentPage, published]",
            "        ├── media-hub  [SectionLandingPage, published]",
            "        │   ├── media-why-it-matters  [SectionContentPage, DRAFT]",
            "        │   ├── media-how-it-works  [SectionContentPage, DRAFT]",
            "        │   └── media-take-action  [SectionContentPage, DRAFT]",
            "        └── financial-hub  [SectionLandingPage, published]",
            "            ├── financial-why-it-matters  [SectionContentPage, DRAFT]",
            "            ├── financial-how-it-works  [SectionContentPage, DRAFT]",
            "            └── financial-take-action  [SectionContentPage, DRAFT]",
        ]
        for line in lines:
            self.stdout.write(line)

    # ------------------------------------------------------------------
    # Actual tree build
    # ------------------------------------------------------------------
    def _build_tree(self):
        from main.pages.home import HomePage  # adjust import if needed

        home = HomePage.objects.first()
        if not home:
            raise Exception("No HomePage found. Cannot build tree.")

        self.stdout.write(f"Found HomePage: '{home.title}' (id={home.id})")

        # ----------------------------------------------------------------
        # website  (SectionLandingPage, root of new tree)
        # ----------------------------------------------------------------
        website = add_page(home, SectionLandingPage, "website", "website")
        self.stdout.write("  Created: website")

        # ----------------------------------------------------------------
        # about
        # ----------------------------------------------------------------
        about = add_page(website, SectionLandingPage, "about", "about",
                         draft_note=get_draft("about"))
        self.stdout.write("  Created: about")

        # us
        us = add_page(about, SectionLandingPage, "us", "us")
        self.stdout.write("    Created: us")

        add_page(us, SectionContentPage, "mission", "mission",
                 draft_note=get_draft("mission"))
        self.stdout.write("      Created: mission")

        policies = add_page(us, SectionContentPage, "policies", "policies",
                            is_nav_group=True)
        self.stdout.write("      Created: policies [nav_group]")

        for title in ["coockies", "terms of", "privacy"]:
            add_page(policies, SectionContentPage, title, slugify(title))
        self.stdout.write("        Created: coockies, terms of, privacy")

        add_page(us, SectionContentPage, "contact", "contact")
        self.stdout.write("      Created: contact")

        # manas
        manas = add_page(about, SectionLandingPage, "manas", "manas")
        self.stdout.write("    Created: manas")

        community = add_page(manas, SectionContentPage, "community", "community",
                             is_nav_group=True)
        self.stdout.write("      Created: community [nav_group]")

        for title in [
            "vision- advantages", "evolution", "dynamics",
            "tools, collboatrateion, forum etc", "flywheel - under evolution?"
        ]:
            add_page(community, SectionContentPage, title, slugify(title))
        self.stdout.write("        Created: community children")

        join = add_page(manas, SectionContentPage, "join", "join",
                        is_nav_group=True)
        self.stdout.write("      Created: join [nav_group]")

        for title in ["what you get", "FAQ", "to whom"]:
            add_page(join, SectionContentPage, title, slugify(title))
        self.stdout.write("        Created: join children")

        add_page(manas, SectionContentPage, "constraints", "constraints",
                 draft_note=get_draft("constraints"))
        self.stdout.write("      Created: constraints")

        # irreversibility
        irrev = add_page(about, SectionLandingPage, "irreversibility", "irreversibility")
        self.stdout.write("    Created: irreversibility")

        current_state = add_page(irrev, SectionContentPage, "current state", "current-state")
        self.stdout.write("      Created: current state")

        for title in [
            "fragmentation", "discontinuity", "hidden bias",
            "wok-attackable movement", "lack organisation/infra-structure",
            "lack of resources", "easy to ignore-neglect", "bad image",
        ]:
            add_page(current_state, SectionContentPage, title, slugify(title))
        self.stdout.write("        Created: current state children")

        human_state = add_page(irrev, SectionContentPage, "human state", "human-state")
        self.stdout.write("      Created: human state")

        add_page(human_state, SectionContentPage,
                 "what it takes abstraction", "what-it-takes-abstraction",
                 draft_note=get_draft("what it takes abstraction"))
        self.stdout.write("        Created: what it takes abstraction")

        how_fommes = add_page(human_state, SectionContentPage,
                              "how fommes address this?", "how-fommes-address-this",
                              is_nav_group=True)
        self.stdout.write("        Created: how fommes address this? [nav_group]")

        for title in ["practical actions", "community design", "it tools"]:
            add_page(how_fommes, SectionContentPage, title, slugify(title),
                     draft_note=get_draft(title))
        self.stdout.write("          Created: how fommes children")

        add_page(human_state, SectionContentPage,
                 "how the community addresses it", "how-the-community-addresses-it")
        self.stdout.write("        Created: how the community addresses it")

        # ----------------------------------------------------------------
        # tools - SLP
        # ----------------------------------------------------------------
        tools_slp = add_page(website, SectionLandingPage, "tools - SLP", "tools-slp",
                             draft_note=get_draft("tools - slp"))
        self.stdout.write("  Created: tools - SLP")

        # Tools index
        add_page(tools_slp, SectionIndexPage, "Tools index", "tools-index")
        self.stdout.write("    Created: Tools index")

        # out of the box
        otb = add_page(tools_slp, SectionLandingPage, "out of the box", "out-of-the-box",
                       draft_note=get_draft("out of the box"))
        self.stdout.write("    Created: out of the box")

        website_tool = add_page(otb, SectionContentPage, "website -", "website-tool",
                                is_nav_group=True,
                                draft_note=get_draft("website -"))
        self.stdout.write("      Created: website - [nav_group]")

        publication = add_page(website_tool, SectionContentPage,
                               "publication", "publication", is_nav_group=True)
        self.stdout.write("        Created: publication [nav_group]")

        for title in ["publish anything", "your data (your space)",
                      "build to scale", "members only"]:
            add_page(publication, SectionContentPage, title, slugify(title))
        self.stdout.write("          Created: publication children")

        manage = add_page(website_tool, SectionContentPage,
                          "manage & organize?", "manage-organize", is_nav_group=True)
        self.stdout.write("        Created: manage & organize? [nav_group]")

        for title in ["users & groups", "filter & search", "draft and workflow"]:
            add_page(manage, SectionContentPage, title, slugify(title))
        self.stdout.write("          Created: manage children")

        add_page(website_tool, SectionContentPage,
                 "visibility and reach", "visibility-and-reach",
                 draft_note=get_draft("visibility and reach"))
        self.stdout.write("        Created: visibility and reach")

        add_page(otb, SectionContentPage, "community plateform", "community-plateform")
        add_page(otb, SectionContentPage, "Documentation", "documentation")
        self.stdout.write("      Created: community plateform, Documentation")

        # dedicated
        dedicated = add_page(tools_slp, SectionLandingPage, "dedicated", "dedicated",
                             draft_note=get_draft("dedicated"))
        self.stdout.write("    Created: dedicated")

        add_page(dedicated, SectionContentPage, "what we build", "what-we-build",
                 draft_note=get_draft("what we build"))
        add_page(dedicated, SectionContentPage, "what you build", "what-you-build",
                 publish=False)   # DRAFT
        add_page(dedicated, SectionContentPage, "request a tool", "request-a-tool")
        self.stdout.write("      Created: dedicated children (what you build = DRAFT)")

        # the real market value
        rmv = add_page(tools_slp, SectionContentPage,
                       "the real market value", "the-real-market-value")
        self.stdout.write("    Created: the real market value")

        add_page(rmv, SectionContentPage, "website", "website-value")
        add_page(rmv, SectionContentPage, "dedicated tools", "dedicated-tools")
        add_page(rmv, SectionContentPage, "why it's free", "why-its-free",
                 publish=False)  # DRAFT
        self.stdout.write("      Created: real market value children (why it's free = DRAFT)")

        # ----------------------------------------------------------------
        # knowledge
        # ----------------------------------------------------------------
        knowledge = add_page(website, SectionLandingPage, "knowledge", "knowledge")
        self.stdout.write("  Created: knowledge")

        about_k = add_page(knowledge, SectionContentPage, "about", "about-knowledge",
                           is_nav_group=True, draft_note=get_draft("about"))
        self.stdout.write("    Created: about [nav_group]")

        add_page(about_k, SectionContentPage, "why it matters", "why-it-matters",
                 draft_note=get_draft("why it matters"))
        add_page(about_k, SectionContentPage, "how it works", "how-it-works",
                 draft_note=get_draft("how it works"))
        add_page(about_k, SectionContentPage, "Take Action", "take-action",
                 draft_note=get_draft("take action"))
        self.stdout.write("      Created: about knowledge children")

        add_page(knowledge, SectionContentPage, "be real", "be-real",
                 draft_note=get_draft("be real"))
        self.stdout.write("    Created: be real")

        # language hub
        lang_hub = add_page(knowledge, SectionLandingPage, "language hub", "language-hub")
        self.stdout.write("    Created: language hub")
        add_page(lang_hub, SectionContentPage, "Why it Matters", "language-why-it-matters",
                 publish=False, draft_note=get_draft("why it matters"))   # DRAFT
        add_page(lang_hub, SectionContentPage, "How it Works", "language-how-it-works",
                 publish=False, draft_note=get_draft("how it works"))     # DRAFT
        add_page(lang_hub, SectionContentPage, "Take Action", "language-take-action")
        self.stdout.write("      Created: language hub children")

        # media hub
        media_hub = add_page(knowledge, SectionLandingPage, "media hub", "media-hub")
        self.stdout.write("    Created: media hub")
        add_page(media_hub, SectionContentPage, "Why it Matters", "media-why-it-matters",
                 publish=False, draft_note=get_draft("why it matters"))   # DRAFT
        add_page(media_hub, SectionContentPage, "How it Works", "media-how-it-works",
                 publish=False, draft_note=get_draft("how it works"))     # DRAFT
        add_page(media_hub, SectionContentPage, "Take Action", "media-take-action",
                 publish=False, draft_note=get_draft("take action"))      # DRAFT
        self.stdout.write("      Created: media hub children")

        # financial hub
        fin_hub = add_page(knowledge, SectionLandingPage, "financial hub", "financial-hub")
        self.stdout.write("    Created: financial hub")
        add_page(fin_hub, SectionContentPage, "Why it Matters", "financial-why-it-matters",
                 publish=False, draft_note=get_draft("why it matters"))   # DRAFT
        add_page(fin_hub, SectionContentPage, "How it Works", "financial-how-it-works",
                 publish=False, draft_note=get_draft("how it works"))     # DRAFT
        add_page(fin_hub, SectionContentPage, "Take Action", "financial-take-action",
                 publish=False, draft_note=get_draft("take action"))      # DRAFT
        self.stdout.write("      Created: financial hub children")

        self.stdout.write(self.style.SUCCESS("\nPage tree created successfully."))