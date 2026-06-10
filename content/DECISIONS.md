
# Decision Log

## Decision 000 (int) — date (2026-06-10) — Name (Site Roadmap Diagram Format)

**Status:** Resolved/active

**current state** 

**dependencies** if relevant

**related items** if relevant - url, link to other pages etc
---

## Decision 001 — 2026-06-10 — Site Roadmap Diagram Format

**Status:** Resolved

** open thread ** - https://claude.ai/chat/8bcf5041-3b67-45e0-a127-80f53ac928f7

**Context:**
Working on generating a visual site content roadmap from the English branch page list. Goal is a `.drawio` file importable into app.diagrams.net, with 3-layer nodes (title / role / motif).

**What we tried:**
- First attempt: generated XML with full `<?xml version...?>` declaration and extended `<mxGraphModel>` attributes (dx, dy, grid, pageWidth, etc.). File saved as `.xml` — diagrams.net rejected it on drag-and-drop import.
- Second attempt: renamed the same file to `.drawio` extension — same failure, as the internal structure was still wrong.

**Root cause:**
The working diagrams.net format requires a bare `<mxGraphModel>` tag with no XML declaration and no extra attributes. Deep children should be grouped into text list boxes rather than individual nodes, to keep the file compact.

**Resolution:**
Rebuilt the file from scratch matching the exact structure of a known-working `.drawio` file. File imported successfully.

**Lesson learned:**
Always model new `.drawio` files on a verified working example. Extension alone does not determine compatibility — the internal XML structure must match diagrams.net's expected format precisely.

---

### D-002- topic Graph: Node Model and Content Strategy
- **Date**: 2026-06
- **Status**: ✅ Active

**Decision**: The topic graph is built exclusively from `TopicPage` nodes connected
by `TopicRelationship` snippets. Any entity that must appear as a node in the graph
must be a `TopicPage`. Non-topic pages (articles, projects, etc.) are not graph nodes
— they are tagged with up to 3 topics and appear as related content on a topic's page.

---

**Node types — use `topic_type` to differentiate visual rendering:**
- `concept` — a foundational idea or framework (e.g. "Control Theory")
- `application` — a concept applied to a domain (e.g. "Feminism in CT lens")
- `discussion` — a synthesis, proposal, or response (e.g. "Fommes Controller")

**Edge types — use `relation_type` on `TopicRelationship` to label connections.
Define your vocabulary and stick to it. Suggested starting set:**
- `relates` — general conceptual link
- `applies-to` — an application of a concept to a domain
- `sub-concept` — a property or constituent of a parent concept
- `addresses` — a solution or response to a problem concept
- `sub-solution` — a component of a larger solution

Add new relation types only when none of the existing ones fit.
Do not create near-duplicates.

---

**Admin workflow — how to add content to the graph:**

1. **Create the node**: Add a new `TopicPage` under the designated Topics section
   in the Wagtail page tree. Set `topic_type`, write a `summary` (2-4 sentences),
   optionally add a `body`. The summary is what appears in graph modals and previews.

2. **Create the edges**: Go to Snippets → Topic Graph → Topic Relationships.
   Create one `TopicRelationship` per connection. Pick `from_topic`, set
   `relation_type`, pick `to_topic`. Add `scope` if the relationship only holds
   in a specific domain.

3. **Tag articles**: On any `ArticlePage`, `ProjectPage`, or other content page,
   use the Topics field to tag it with up to 3 relevant `TopicPage` entries.
   This does not add the article to the graph — it adds it to the topic's
   related content list.

---

**What lives where:**

| Content type | Is a graph node | Tagged with topics |
|---|---|---|
| TopicPage (concept) | ✅ Yes | — |
| TopicPage (application) | ✅ Yes | — |
| TopicPage (discussion) | ✅ Yes | — |
| ArticlePage | ❌ No | ✅ Yes (up to 3) |
| ProjectPage | ❌ No | ✅ Yes (up to 3) |
| Other content pages | ❌ No | ✅ Yes (up to 3) |

**Rule**: if a subject needs to appear in the graph, create a `TopicPage` for it.
If a subject has rich authored content, create both — a lean `TopicPage` as the
graph node (summary only), and an `ArticlePage` tagged with it for the full content.

---

### D-002 — Feminism in a Control Theory Lens

- **Date**: 2026-06
- **Status**: ✅ Active


Review in admin. Decide: topic page or article page.
Key consideration: the article uses a modal-accessible concept format but has the length and argumentative arc of a standalone article. Topic pages on fommes.org typically anchor a cluster of related content — if feminism through CT is intended as a entry point to further pages (e.g. what is a controller, what is backlash, structural bias) it belongs as a topic page. If it stands alone as a one-time read with no planned sub-pages, it is an article page.

**related items** chat rul - https://claude.ai/chat/53390a0b-8c2b-458d-8e30-7208934a8761

## Decision 003 — 2026-06-10 — Homepage

**Thread:** https://claude.ai/chat/e0c8a515-043e-4ef8-805b-0d371a9f3fce
**Status:** First pass complete. Second pass in progress.

---

## Current State

### Sections — Status

| Section | Label | Status |
|---|---|---|
| 1 | Hero | Confirmed and locked |
| 2 | Problem / Recognition | Drafted. Revision pending — see open decisions |
| 3 | Solution | Live. Revision pending — see open decisions |
| 4 | What Fommes is building | Live. Revision pending |
| 5 | What membership means (2 cards) | Live. Kept for first pass. Placement and copy revision flagged for next pass |
| 6 | Desire | Drafted and approved in this thread |
| 7 | Action / CTA | Live. Accepted for first pass |

---

## Decisions Made

**Desire section (Section 6) — drafted and approved**
Opening line: *Right now, your work stops at your edges. Imagine it didn't.*
Full text approved. Introduces the CMS as a member benefit. Closes with compounding as direction, not just tactic.

**Two membership cards — kept in place**
Cards ("Tools for your local action" / "Act on the real thing") retained for first pass. Flagged for possible repositioning after the desire section in a future pass, pending component availability.

**Core enhancement agreed — second pass**
The central framing to sharpen across sections 2, 3, and 4: the collective body does two distinct things — (1) absorbs shared overhead so member organisations carry only their expertise and terrain, and (2) holds the overall picture no single organisation can see, enabling coordination across efforts that belong together. This is not about taking over operations — no fundraising, no hiring. Tools, research, strategy, memory, coordination.

---

## Open Decisions

**Problem section (Section 2) — revision needed**
Must carry three levels of the same structural problem, each corresponding to a resolution later in the page:
- Level 1: Individual burden — carrying alone what should be shared (tools, infrastructure, strategy). Resolved by: collective absorbs shared overhead.
- Level 2: No accumulation — victories don't transfer, each campaign starts from zero. Resolved by: collective memory, compounding effort.
- Level 3: No one holds the whole — isolated actors can't see the full picture, efforts that should connect don't. Resolved by: central body holds overall view, coordinates across terrain.

Draft pending.

**Solution section (Section 3) — revision needed**
Currently describes outputs (map bias, build memory, hold gains, compound progress). Missing the mechanism: the collective takes the weight off the individual so the individual can actually fight. Revision to add mechanism before outcome.

**What Fommes provides / What Fommes is building (Section 4) — revision needed**
Needs to reflect the two-function model clearly: overhead absorption and overall vision/strategy. Concrete examples to include: joining forces across geographies on same pattern (harassment in Poland, UK, Italy), connecting related domains (harassment + inclusive language), coordination that no single organisation could initiate alone.

**Sections not yet drafted**
- Trust section (Section 4 in original document plan)
- Urgency section
- Navigation cards (flagged as low priority)
- Movement evolution section (position unresolved)

**What you get section — position unresolved**
Not yet placed. Two versions of the same offer at different depths — early hook or later anchor. To resolve in next pass.

## Decision 004 — 2026-06-10 — Article: How fommes addresses the control theory flaws — creating irreversible feminism

**Status:** Active

**Current state**
Article structure confirmed across three sections. Sections 2 and 3 drafted in full. Section 1 (statement of intent) not yet drafted.

- **Section 1** — Statement of intent. Not yet drafted. Intent: show how fommes addresses the flaws identified in the previous article (linked), to establish a functional control theory loop that acts constantly on the error signal until the gap is closed. In short: how fommes creates irreversible feminism.
- **Section 2** — Root cause and consequences. Drafted. Source: extracted and reduced from the previous article *Feminism in a Control Theory Lens*. Nameholders confirmed: fragmentation (root cause), epistemic invisibility, reset problem, backlash.
- **Section 3** — How fommes addresses this. Drafted across four moves: (1) creating the controller, (2) addressing speed, (3) addressing epistemic invisibility via the Knowledge branch, (4) addressing backlash via the Knowledge branch and civic tools. Overarching element (novelty/opportunity claim) noted in canvas but not yet integrated into drafted prose.

Open items:
- Section 1 to be drafted
- Move 1: emergence mechanism underspecified — a concrete example needed
- Overarching novelty claim needs a qualifier specifying in what sense this is new
- Homepage brief drafted separately (loose confederation framing) — to be considered for integration or standalone use

**Dependencies**
- Previous article: *Feminism in a Control Theory Lens* — provides the problem set Section 2 recaps. Must be linked in Section 1 and referenced in Section 2.
- CGW framework page: https://www.fommes.org/concepts/control-theory/ — referenced in previous article, carries over as background context.

**Related items**
- This chat: https://claude.ai/chat/4a4b3671-72e9-426c-9af1-0a54dd5530c5
- Previous article chat (close the gap flow): https://claude.ai/chat/cb16a09e-f7c4-4633-86c5-17f6326f35b9
- Femmes community and flywheel chat: https://claude.ai/chat/ee2f49ef-2806-4ba6-8223-43d685eaf3ed
- 

## Decision 005 — 2026-06-10 — Conditions to Attract a Co-Founder/Executive Leader

**Status:** Active

**Current state:**
Research session established, grounded in peer-reviewed and recognised sources, the three conditions a potential co-founder or executive needs to have sufficient confidence to join a no-salary early-stage startup. The product is beyond prototype, with no users or team yet. Equity is a given. The candidate already believes in the abstract vision.

Three conditions were identified and sourced:

1. **Product confidence** — the founding team must place the product on the TRL scale (TRL 1–9, NASA/EU Horizon Europe framework) with self-produced but verifiable evidence: test records, iteration history, and a reproducible demonstration. No external validation body is required at TRL 1–5. Inflating the TRL destroys credibility and cannot be recovered. With no users, the maximum defensible TRL is 5.

2. **Vision confidence** — the vision must satisfy all 7 attributes identified by Baum, Locke & Kirkpatrick (1998): brevity (11–22 words), clarity (explainable in 5 minutes to one overarching goal), abstractness, challenge, future-orientation, stability, and desirability. No single attribute suffices — they interact. Validation method: blind external rating by 3 people outside the founding team, scored 1–5 per attribute.

3. **Role confidence** — the role must satisfy three psychological needs per Deci & Ryan's Self-Determination Theory: autonomy (explicit, unambiguous decision rights), competence (achievable early wins with available resources), and relatedness (demonstrated founder-candidate alignment through direct interaction). A written role definition — not a job title — is required before approaching any candidate.

A sequenced production checklist was established: (1) Business Model Canvas, (2) TRL evidence sheet and reproducible demo, (3) vision statement with external ratings, (4) written role definition with SDT mapping, (5) legal and structural documents (incorporation, IP ownership, cap table).

**Dependencies:**
To be actioned before recruiting any leadership candidate. Feeds directly into the governance and leadership section of the site, specifically offer framing, role definition, and candidate pitch materials.

**Related items:**
- Research session transcript: https://claude.ai/chat/e1ae4997-0da5-482e-b785-fb3c2258d2e7
- To be filed under: `/about/manas` → `governance` → `leadership`
- Sources: Baum, Locke & Kirkpatrick (1998), *Journal of Applied Psychology* · Deci & Ryan, Self-Determination Theory · NASA TRL Best Practices Guide · EU Horizon Europe TRL matrix · First Round Review — co-founder and executive hiring · Steve Blank, *The Startup Owner's Manual*

