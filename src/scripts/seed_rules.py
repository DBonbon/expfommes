from wagtail.models import Page, Locale
from main.pages.rules.rule_index import RuleIndexPage
from main.pages.rules.rule import RulePage
from main.snippets.rule_category import RuleCategory
from main.snippets.sanction_rung import SanctionRung

locale = Locale.get_default()

# ----------------------------------------
# 1. Parent confirmed: id=203 "section 1 content" (SectionContentPage, English)
# ----------------------------------------
parent = Page.objects.get(id=203).specific
print(f"Parent: {parent} ({parent.__class__.__name__})")

# ----------------------------------------
# 2. Create RuleIndexPage (skip if it already exists)
# ----------------------------------------
if not RuleIndexPage.objects.filter(slug="rules").exists():
    rule_index = RuleIndexPage(
        title="Rules",
        slug="rules",
        locale=locale,
    )
    parent.add_child(instance=rule_index)
    rule_index.save_revision().publish()
    print(f"Created RuleIndexPage id={rule_index.id}")
else:
    rule_index = RuleIndexPage.objects.get(slug="rules")
    print(f"Using existing RuleIndexPage id={rule_index.id}")

# ----------------------------------------
# 3. Seed minimal snippets so category/enforcement_ref aren't empty
# ----------------------------------------
category, _ = RuleCategory.objects.get_or_create(
    slug="conduct", defaults={"label": "Conduct", "description": "General conduct rules"}
)

warning_rung, _ = SanctionRung.objects.get_or_create(
    order=1, defaults={"label": "warning", "description": "First-instance warning"}
)
restriction_rung, _ = SanctionRung.objects.get_or_create(
    order=2, defaults={"label": "posting_restriction", "description": "Temporary posting restriction"}
)

# ----------------------------------------
# 4. Create a few test RulePages under the index
# ----------------------------------------
test_rules = [
    {
        "title": "No Harassment",
        "slug": "no-harassment",
        "tier": 2,
        "summary_short": "Harassment of other users is not permitted.",
        "bindingness": "must",
    },
    {
        "title": "Plagiarism & Attribution",
        "slug": "plagiarism-attribution",
        "tier": 2,
        "summary_short": "Published work must be your own or properly attributed.",
        "bindingness": "must",
    },
    {
        "title": "Fair Attribution & Originality",
        "slug": "fair-attribution-originality",
        "tier": 1,
        "summary_short": "Readers and authors rely on bylines meaning what they say.",
        "bindingness": "",  # Tier 1 principles typically don't carry bindingness
    },
]

for data in test_rules:
    if RulePage.objects.filter(slug=data["slug"]).exists():
        print(f"Skipping existing: {data['slug']}")
        continue

    rule = RulePage(
        title=data["title"],
        slug=data["slug"],
        locale=locale,
        tier=data["tier"],
        summary_short=data["summary_short"],
        bindingness=data["bindingness"],
        category=category if data["tier"] != 1 else None,
        enforcement_ref=warning_rung if data["tier"] != 1 else None,
        first_offense_action=warning_rung if data["tier"] != 1 else None,
        repeat_offense_action=restriction_rung if data["tier"] != 1 else None,
    )
    rule_index.add_child(instance=rule)
    rule.save_revision().publish()
    print(f"Created RulePage id={rule.id} — {rule.title}")

print("Done.")


