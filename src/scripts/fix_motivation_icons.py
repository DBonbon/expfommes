# src/scripts/fix_motivation_icons.py
# ==== imports ====
from django.core.serializers.json import DjangoJSONEncoder
from django.utils.timezone import now
from wagtail.models import Page
try:
    from main.models import PlatformPage
except Exception:
    from main.pages.models import PlatformPage

import json

# ==== helpers ====
def print_sections(page):
    data = []
    if getattr(page, "sections", None):
        data = getattr(page.sections, "raw_data", None)
        if data is None:
            data = getattr(page.sections, "stream_data", [])
    print("---- sections (len=%s) ----" % (len(data or [])))
    print(json.dumps(data or [], ensure_ascii=False, indent=2, cls=DjangoJSONEncoder))

def find_motivation():
    qs = PlatformPage.objects.all().specific()
    cands = qs.filter(url_path__icontains="/motivation/")
    if not cands.exists():
        cands = qs.filter(slug="motivation")
    if not cands.exists():
        cands = qs.filter(url_path__icontains="/why/")
    if not cands.exists():
        cands = qs.filter(slug="why")
    if not cands.exists():
        raise RuntimeError("Motivation page not found.")
    print("Found %d candidate(s):" % cands.count())
    for p in cands:
        print(f"  id={p.id}  title={p.title!r}  slug={p.slug!r}  live={p.live}  url_path={p.url_path}")
    page = cands.first()
    print(f"\nUsing page id={page.id}, title={page.title!r}, slug={page.slug!r}, live={page.live}")
    return page

# ==== define blocks with FA5 icons only ====
equality_block = {
    "type": "icon_bullets",
    "value": {
        "heading": "Equality",
        "sub_heading": "Without equality in words, equality in life remains out of reach.",
        "icon_bullets": [
            {"icon": {"icon_name": "balance-scale", "library": "fa"}, "heading": "Order defines value", "description": "We say winner/loser, strong/weak, man and woman — order signals hierarchy and encodes inequality."},
            {"icon": {"icon_name": "network-wired", "library": "fa"}, "heading": "Exclusion = regression", "description": "A society that defends discriminatory words can’t express equality—just as one that rejects the internet will always lag behind."},
            {"icon": {"icon_name": "graduation-cap", "library": "fa"}, "heading": "Girls & science", "description": "About 40% of girls detach from scientific tracks early when language frames science as male."},
            {"icon": {"icon_name": "user-plus", "library": "fa"}, "heading": "Default male, default promotion", "description": "When “man” is the default in language, men are seen as the default in roles—fueling promotion gaps (e.g., 2.5×)."},
            {"icon": {"icon_name": "ban", "library": "fa"}, "heading": "Abusive labels", "description": "Terms like “whore”, “easy-going”, or “virgin” reduce women to sexuality, normalizing judgement and abuse."},
            {"icon": {"icon_name": "comment-slash", "library": "fa"}, "heading": "Banality of abuse", "description": "Phrases like “boys will be boys” or “she asked for it” trivialize harassment and mask violence as culture."},
        ],
    },
}

clarity_block = {
    "type": "icon_bullets",
    "value": {
        "heading": "Clarity",
        "sub_heading": "Biased words hide meaning and increase errors in communication.",
        "icon_bullets": [
            {"icon": {"icon_name": "comments", "library": "fa"}, "heading": "Hidden meaning", "description": "Biased words imply rather than state facts, forcing people to read between the lines."},
            {"icon": {"icon_name": "question-circle", "library": "fa"}, "heading": "Ambiguity in inclusion", "description": "Terms like “mankind” or “manpower” leave unclear whether women are included or excluded."},
            {"icon": {"icon_name": "code-branch", "library": "fa"}, "heading": "Contradictory codes", "description": "Calling women both “fragile” and “seductive” creates double-binds where bias, not clarity, decides meaning."},
            {"icon": {"icon_name": "handshake-slash", "library": "fa"}, "heading": "Obstructed dialogue", "description": "Discriminatory terms turn a conversation into a fight over meaning, increasing misunderstanding and conflict."},
        ],
    },
}

safety_block = {
    "type": "icon_bullets",
    "value": {
        "heading": "Safety",
        "sub_heading": "Language that normalizes abuse fuels wider violence that harms everyone.",
        "icon_bullets": [
            {"icon": {"icon_name": "skull-crossbones", "library": "fa"}, "heading": "Mass violence ignored", "description": "≈60,000 women are murdered by partners each year—language often renders this invisible with euphemism."},
            {"icon": {"icon_name": "exclamation-circle", "library": "fa"}, "heading": "Global mutilation", "description": "Hundreds of millions live with the trauma of mutilation; euphemisms hide the scale and urgency."},
            {"icon": {"icon_name": "child", "library": "fa"}, "heading": "Violence breeds violence", "description": "Children exposed to domestic abuse are about twice as likely to reproduce violence later in life."},
            {"icon": {"icon_name": "people-arrows", "library": "fa"}, "heading": "Workplace spillover", "description": "Where gender harassment is normalized, overall bullying and aggression increase—affecting everyone."},
            {"icon": {"icon_name": "house-damage", "library": "fa"}, "heading": "Community unrest", "description": "Regions tolerating domestic abuse see higher general crime—violence doesn’t stay confined to gender."},
            {"icon": {"icon_name": "bomb", "library": "fa"}, "heading": "Escalation in conflict", "description": "When sexual violence is accepted as a tactic, overall brutality rises—men, children, and communities are harmed."},
            {"icon": {"icon_name": "balance-scale-left", "library": "fa"}, "heading": "Extremism link", "description": "Societies that deny women’s equality struggle to de-radicalize; oppression sustains wider extremism."},
        ],
    },
}

# ==== 1) locate page & print what's there now ====
page = find_motivation()
print("\nBEFORE:")
print_sections(page)

# ==== 2) append or replace ====
existing = getattr(page.sections, "raw_data", None) or getattr(page.sections, "stream_data", []) or []
APPEND = True  # set False to replace
new_sections = (existing if APPEND else []) + [equality_block, clarity_block, safety_block]

page.sections = new_sections
rev = page.save_revision()
rev.publish()

# ==== 3) reload & print again ====
page = Page.objects.get(id=page.id).specific
print("\nAFTER PUBLISH:")
print_sections(page)

types = [blk.get("type") for blk in (getattr(page.sections, "raw_data", None) or getattr(page.sections, "stream_data", []))]
print("\nTypes now stored:", types)
print("✅ Done at", now())
