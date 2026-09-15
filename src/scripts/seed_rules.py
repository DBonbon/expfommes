# src/scripts/seed_rules.py
from main.pages.gov.rule import RulePage
from main.pages.gov.rule_index import RuleIndexPage
from main.pages.gov.domain import DomainPage
from main.snippets.sanction_rung import SanctionRung
from wagtail.models import Page


def get_or_create_registry():
    parent_page = Page.objects.get(id=473).specific
    registry = RuleIndexPage(title="Registry", slug="registry")
    parent_page.add_child(instance=registry)
    registry.save_revision().publish()
    print(f"Registry created: {registry.id}")
    return registry


def create_sanctions():
    data = [
        (1, "warning", "Formal warning, logged on record."),
        (2, "posting_restriction", "Temporary restriction on publishing new content."),
        (3, "suspension", "Account suspended for a defined period."),
    ]
    rungs = []
    for order, label, desc in data:
        rung, created = SanctionRung.objects.get_or_create(
            order=order, label=label, defaults={"description": desc}
        )
        rungs.append(rung)
        print(f"SanctionRung: {rung} ({'created' if created else 'existing'})")
    return rungs


def create_constitution_folder(registry):
    folder = DomainPage(title="Constitution", slug="constitution", is_folder=True, show_in_frontend=True)
    registry.add_child(instance=folder)
    folder.save_revision().publish()
    print(f"Constitution folder: {folder.id}")

    data = [
        ("Article 1 — Strategic Aim",
         "Irreversible, worldwide, full equality of women. Not partial, not regional, not a percentage."),
        ("Article 2 — Epistemic Basis",
         "The founding premise is analytic (true by Fommes' own definition of 'equal'), not ontological or transcendent."),
        ("Article 3 — Single-Axis Governance Commitment",
         "Governance decision-making is committed to women's equality as the organizing axis, not subordinated to other axes."),
        ("Article 4 — Universal Non-Exclusion Boundary",
         "Open to all, except opinions/beliefs that forward inequality between the sexes. Platform-wide: governance, content, membership."),
        ("Article 5 — Confederate Structure",
         "Fommes is a union of associated autonomous groups, bound by rule of law and a right to participate."),
    ]

    pages = []
    for title, text in data:
        page = RulePage(
            title=title,
            slug=title.lower().replace(" ", "-").replace("—", "").replace("--", "-").strip("-"),
            tier=0, status="published",
            summary_short=text[:140],
            body_what=[("text", f"<p>{text}</p>")],
        )
        folder.add_child(instance=page)
        page.save_revision().publish()
        pages.append(page)
        print(f"  Constitution item: {page.title} (id={page.id})")

    return folder, pages


def create_principles_folder(registry, constitution_pages):
    folder = DomainPage(title="Principles", slug="principles", is_folder=True, show_in_frontend=True)
    registry.add_child(instance=folder)
    folder.save_revision().publish()
    print(f"Principles folder: {folder.id}")

    domain_labels = [
        "Membership", "Leadership & Representation", "Decision-Making & Rule-Making",
        "Conduct & Content Standards", "Enforcement & Appeals", "Resources & Finance",
        "Security, Data & Compliance",
    ]

    import itertools
    const_cycle = itertools.cycle(constitution_pages)

    principles = {}
    for label in domain_labels:
        const_ref = next(const_cycle)
        page = RulePage(
            title=f"{label} — Core Principle",
            slug=label.lower().replace(" ", "-").replace(",", "").replace("&", "and"),
            tier=1, status="draft",
            summary_short=f"Governing principle for the {label} domain.",
            body_what=[("text", f"<p>Placeholder principle text for {label}. Test content only.</p>")],
            body_why=[("text", f"<p>Arbitrarily linked to {const_ref.title} for seed purposes.</p>")],
        )
        folder.add_child(instance=page)
        page.save_revision()
        page.legal_ref.set([const_ref])
        page.status = "published"
        page.save_revision().publish()
        principles[label] = page
        print(f"  Principle: {page.title} (id={page.id}) -> {const_ref.title}")

    return folder, principles


def create_domains(registry, principles):
    domains_data = {
        "Membership": ["Admission & Eligibility", "Rights & Responsibilities of Members", "Exit & Termination"],
        "Leadership & Representation": ["Eligibility for Leadership Roles", "Selection & Term", "Removal & Accountability"],
        "Decision-Making & Rule-Making": ["Decision-Making Procedures", "Rule Proposal & Amendment", "Public Comment & Transparency"],
        "Conduct & Content Standards": ["Intellectual Property", "Prohibited Content & Conduct", "Editorial & Quality Standards"],
        "Enforcement & Appeals": ["Monitoring & Reporting", "Sanctions Ladder", "Appeals", "Mediation & Dispute Resolution"],
        "Resources & Finance": ["Dues & Contributions", "Funding & Resource Allocation"],
        "Security, Data & Compliance": ["Data Protection & Privacy", "Account Integrity & Safety", "Regulatory Compliance"],
    }

    def slugify(text):
        return text.lower().replace(" ", "-").replace(",", "").replace("&", "and")

    domain_pages = {}
    subdomain_pages = {}

    for domain_label, subdomains in domains_data.items():
        principle = principles[domain_label]
        domain = DomainPage(
            title=domain_label, slug=slugify(domain_label),
            is_folder=False, show_in_frontend=True,
        )
        registry.add_child(instance=domain)
        domain.legal_ref.set([principle])
        domain.save_revision().publish()
        domain_pages[domain_label] = domain
        print(f"Domain: {domain.title} (id={domain.id}) -> {principle.title}")

        for sub_label in subdomains:
            sub = DomainPage(
                title=sub_label, slug=slugify(f"{domain_label}-{sub_label}"),
                is_folder=False, show_in_frontend=True,
            )
            domain.add_child(instance=sub)
            sub.legal_ref.set([principle])
            sub.save_revision().publish()
            subdomain_pages[(domain_label, sub_label)] = sub
            print(f"    Subdomain: {sub.title} (id={sub.id})")

    return domain_pages, subdomain_pages

def create_rules(subdomain_pages, sanctions):
    def get_sub(domain_label, sub_label):
        return subdomain_pages[(domain_label, sub_label)]

    data = [
        {"title": "Membership Application Review Period",
         "parent": get_sub("Membership", "Admission & Eligibility"),
         "body_what": "Applications are reviewed within 14 calendar days of submission.",
         "body_why": "Predictable timelines build trust in the admission process.",
         "body_how": "Automated reminder sent to reviewers at day 10 if no decision logged.",
         "enforcement_ref": sanctions[0]},
        {"title": "Appeals Filing Window",
         "parent": get_sub("Enforcement & Appeals", "Appeals"),
         "body_what": "An appeal must be filed within 14 days of the sanction notice.",
         "body_why": "Grounded in the right to be heard under the confederate structure (Article 5).",
         "body_how": "Filed via the appeals form; auto-logged with a timestamp.",
         "enforcement_ref": sanctions[1]},
        {"title": "No Harassment",
         "parent": get_sub("Conduct & Content Standards", "Prohibited Content & Conduct"),
         "body_what": "Harassment includes repeated unwanted contact, threats, or targeted insults directed at another user, whether in comments, articles, or private messages.",
         "body_why": "A platform where contributors fear retaliation cannot sustain honest, good-faith participation.",
         "body_how": "First confirmed instance: formal warning issued and logged. Repeat instances escalate per the sanctions ladder.",
         "enforcement_ref": sanctions[2]},
        {"title": "Plagiarism & Attribution",
         "parent": get_sub("Conduct & Content Standards", "Intellectual Property"),
         "body_what": "Direct reuse of another author's text, data, or structure without clear citation is not permitted, regardless of intent.",
         "body_why": "Readers and fellow authors rely on bylines meaning what they say.",
         "body_how": "First confirmed instance: content de-listed, correction notice attached. Repeat: graduated sanctions ladder applies.",
         "enforcement_ref": sanctions[0]},
    ]

    pages = []
    for entry in data:
        page = RulePage(
            title=entry["title"],
            slug=entry["title"].lower().replace(" ", "-").replace(":", "").replace("&", "and"),
            tier=2, status="published",
            enforcement_ref=entry["enforcement_ref"],
            summary_short=entry["body_what"][:140],
            body_what=[("text", f"<p>{entry['body_what']}</p>")],
            body_why=[("text", f"<p>{entry['body_why']}</p>")],
            body_how=[("text", f"<p>{entry['body_how']}</p>")],
        )
        entry["parent"].add_child(instance=page)
        page.save_revision().publish()
        pages.append(page)
        print(f"Rule: {page.title} (id={page.id}) under {entry['parent'].title}")

    return pages


def run_all():
    registry = get_or_create_registry()
    sanctions = create_sanctions()
    const_folder, constitution_pages = create_constitution_folder(registry)
    principles_folder, principles = create_principles_folder(registry, constitution_pages)
    domain_pages, subdomain_pages = create_domains(registry, principles)
    rules = create_rules(subdomain_pages, sanctions)

    print("\n--- Seed complete ---")
    print(f"Constitution items: {len(constitution_pages)}")
    print(f"Principles: {len(principles)}")
    print(f"Domains: {len(domain_pages)}")
    print(f"Subdomains: {len(subdomain_pages)}")
    print(f"Rules: {len(rules)}")


run_all()