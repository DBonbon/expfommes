# src/scripts/gov/dump_gov_pages.py
# Dump gov pages
# on render shell: python manage.py shell < scripts/gov/dump_gov_pages.py
# when we need full content:
#   GOV_DUMP_MODE=content python manage.py shell < scripts/gov/dump_gov_pages.py
#
# All six imports below use main.pages.gov.* — confirmed directly. The
# original RulePage code's "# src/main/pages/rules/rule.py" header comment
# was stale (file was moved/renamed at some point, comment wasn't updated).

import os

from main.pages.gov.rule import RulePage
from main.pages.gov.domain import DomainPage
from main.pages.gov.gov_unit import GovUnitPage
from main.pages.gov.gov_unit_index import GovUnitIndexPage
from main.pages.gov.rule_index import RuleIndexPage
from main.pages.gov.decision import DecisionPage


MODE = os.environ.get("GOV_DUMP_MODE", "ids")

TYPES = [
    ("GovUnitIndexPage", GovUnitIndexPage),
    ("GovUnitPage", GovUnitPage),
    ("RuleIndexPage", RuleIndexPage),
    ("DomainPage", DomainPage),
    ("RulePage", RulePage),
    ("DecisionPage", DecisionPage),
]


def id_line(p, type_name):
    parent = p.get_parent()
    parent_id = parent.id if parent else None
    extra = ""
    if type_name == "GovUnitPage":
        extra = f" code={p.code}"
    elif type_name == "DomainPage":
        extra = f" is_folder={p.is_folder}"
    elif type_name == "RulePage":
        extra = f" tier={p.tier} status={p.status}"
    elif type_name == "DecisionPage":
        extra = f" decision_type={p.decision_type} status={p.status}"
    return f"{p.id} {parent_id} {p.title}{extra}"


for type_name, model in TYPES:
    pages = model.objects.filter(locale__language_code="en").order_by("id")

    print(f"=== {type_name} ({pages.count()}) ===")

    if MODE == "content":
        for p in pages:
            print(f"--- {p.id} {p.title} ---")
            parent = p.get_parent()
            print("PARENT:", parent.id if parent else None)

            if type_name == "GovUnitPage":
                print("CODE:", p.code)
                for block in p.body:
                    print("BODY BLOCK:", block.block_type, "->", getattr(block.value, "source", block.value))
            elif type_name == "DomainPage":
                print("SUBTITLE:", p.subtitle)
                print("IS_FOLDER:", p.is_folder)
                print("LEGAL_REF:", [r.id for r in p.legal_ref.all()])
            elif type_name == "RulePage":
                print("TIER:", p.tier, "STATUS:", p.status)
                print("LEGAL_REF:", [r.id for r in p.legal_ref.all()])
                for block in p.content:
                    print("CONTENT BLOCK:", block.block_type, "->", getattr(block.value, "source", block.value))
            elif type_name == "DecisionPage":
                print("ISSUING_BODY:", p.issuing_body_id)
                print("AUTHORITY_REFS:", [r.id for r in p.authority_refs.all()])
                print("DECISION_TEXT:", p.decision_text)

            print()
    else:
        for p in pages:
            print(id_line(p, type_name))

    print()