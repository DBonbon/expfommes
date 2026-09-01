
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


## Decision 006 — 2026-06-11 — Fommes Core Definition: The Feminist Organism

**Status:** Active

**Open thread:** https://claude.ai/chat/[current]

---

### Decision

Fommes is defined as a **feminist organism** — a purposeful system composed of two interdependent layers that together make feminist progress irreversible.

---

### The pitch

> Fommes is a feminist organism — built to make equality irreversible.

### The description

> A purposeful system with an architecture designed to make progress irreversible, and a movement engine that keeps it alive and growing.

---

### The two layers

**Layer 1 — The Feminist Architecture** (the body)
The purposeful design of the platform: memory, knowledge space, mapping of systemic bias, voices, the controller. Built to address the specific structural failures that make feminist progress reverse — fragmentation, the reset problem, epistemic invisibility, backlash. This layer preserves progress.

**Layer 2 — The Movement Engine** (the metabolism)
The activation layer: governance, moderation, community building mechanisms, member incentives, collective identity. Built to populate the architecture and sustain it at the scale the problem requires — a global social movement, because gender bias is a global structural condition that no smaller form of collective action can permanently close. This layer produces and sustains progress.

---

### Why both layers are necessary

Layer 1 alone is an empty architecture — correct in design, inert in practice.
Layer 2 alone is a social network — active, but without a structural purpose that makes collective action compound toward anything permanent.
Together they form the organism: the architecture creates the conditions for growth; the movement engine is the living force that continually regenerates and expands it.

---

### Content implications

- **Pitch / hero pages / outreach:** use the one-line pitch as the anchor statement.
- **Homepage:** the description (two layers) should be reflected across sections 2, 3, and 4 — the problem section maps to why each layer is needed; the solution section names the two layers explicitly.
- **About pages:** two dedicated sections — one for the Feminist Architecture, one for the Movement Engine — each explaining its specific components, purpose, and role within the organism.

---

### Dependencies

- D-003 Homepage — sections 2, 3, 4 to be revised to reflect this two-layer model
- D-004 Article: How fommes addresses control theory flaws — Section 1 (statement of intent) to open with this definition
- Irreversibility branch (site tree) — landing page to make the Layer 1 / Layer 2 sequence visible


Good. That's D-006 resolved.

Let me draft the decision log entry.

---

## Decision 007 — 2026-06-11 — Feminist Architecture vs Movement Engine: Content Mapping

**Status:** Active

**Current state**

Two distinct concerns now have clear separation — in theory, in content, and in navigation.

**The feminist architecture (controller)** — the argument for why feminism fails and how fommes is designed to make progress irreversible. Lives in the Irreversibility branch. Closes with a reference to Manas for implementation.

**The movement engine (metabolism)** — how the community forms, functions, leads itself, and persists. Lives in Manas/Community.

**Governance splits as follows:**
- The *argument* for continuity governance (why institutional memory and non-resetting structure matter) → Irreversibility branch, as the closing node of the arc
- The *protocols* for both movement governance and continuity governance → Manas/Community, one place, user-facing

Continuity governance protocols do not exist yet as operational content. The node exists now as design intent and honest placeholder. Protocols to be added as they are developed.

**The five CC categories map as:**

| Category | Branch | Note |
|---|---|---|
| Individual empowerment | Manas → Community → how it functions | Metabolism |
| Community formation | Manas → Community → how it functions | Metabolism |
| Leadership emergence | Manas → Community → how it evolves | Metabolism |
| Collective action | Manas → Community → how it evolves | Metabolism |
| Governance as continuity | Irreversibility (argument) + Manas (protocols) | Bridge |

**Dependencies**
- Irreversibility branch closing node to be written — design intent framing, cross-reference to Manas
- Manas/Community governance node to be expanded with continuity layer

**Related items**
- This chat — current
- D-004: Article on how fommes addresses control theory flaws — feeds directly into Irreversibility closing node
- D-005: Co-founder conditions — TRL framing applies to continuity governance placeholder

---

Want this as a file to add to the project, or copy to paste manually into decisions.md?


---

## Decision 008 — 2026-06-12 — Term Validation Protocol

**Status:** Active — general protocol, applies across all projects

---

### Purpose

A reusable algorithm for finding, validating, and locking in any term before it is used in content, argument, or naming. Prevents invented reality — terms that sound established but aren't, or terms whose properties (especially trajectory) are assumed rather than verified.

---

### The algorithm

**Step 0 — Provenance**
Where did this term come from? Did we coin it, borrow it, or find it in a source?
Coined terms require more scrutiny. Sourced terms start with more credit. One line. Sets the right level of suspicion before validation begins.

**Step 1 — Ontology**
What is this term academically? What kind of thing is it?

**Step 2 — Status**
How accepted is it? Established, contested, emerging, marginal?

**Step 3 — Structure**
Does it contain stages, progression, or dynamics — or is it flat?

**Step 4 — Trajectory** *(conditional)*
Only if what we are trying to establish is a trajectory or developmental pattern: does this term describe a direction or arc? If the term lands as a model or framework, trajectory may be noted as a secondary property but does not drive the validation.

---

### Diagnostic question set

**For ontology (Step 1):**
- Is this a recognized field of study?
- Is it a theory?
- Is it a family of theories?
- Is it a literature?
- Is it a framework?
- Is it merely a topic researchers investigate?
- Does it have canonical models?
- Do any of those models contain developmental patterns?

**For structure (Step 3):**
- Is it a formal model?
- A theory?
- A conceptual framework?
- A case-study-derived explanation?
- Has it been generalized beyond the original case?
- Does it contain a developmental sequence, or merely explain a phenomenon?

**For trajectory (Step 4 — only if triggered):**
- Does the term describe a direction, arc, or endpoint?
- Is the trajectory inherent to the concept, or are we projecting it?

---

### Required output

Before the term is used, produce one closing classification statement:

> *"This is a [type], [status], [with / without] a developmental sequence."*

Example: *"This is a conceptual framework, moderately established, with no inherent developmental sequence."*

This statement is the validation record. If it cannot be written confidently, the term is not ready to use.

---

**Dependencies:** none — general protocol
**Related items:** this chat — https://claude.ai/chat/[current]

---

## Decision 009 — 2026-05 — Voice and Writing Register

**Status:** Active

**Open thread:** https://claude.ai/chat/503b9f70-d691-4e88-849c-844c8d675806

---

**Label:** Collaborative systems-builder

**Register:** Intellectual-public. Rigorous enough for academics and serious activists, accessible enough for an engaged general reader. Infrastructure-oriented — the language of building, not campaigning.

**Tone:** Direct, credible, respectful, ambitious. Never preachy, never defensive, never utopian. States difficult things plainly without softening them into slogans.

**Argument style:** Recognition → observation → structural hypothesis → proposal → invitation. Applied as directional guidance, not a rigid per-paragraph template. The elements are qualities to convey across a page, adjusted with judgment during drafting.

**Sentence style:** Concise as default. Occasional deeper explanation when the concept requires it — not to demonstrate complexity, but to earn clarity. No padding, no repetition for emphasis.

**Relationship to reader:** Collaborator. Fommes is not explaining down or recruiting up — it is thinking alongside an intelligent peer.

**Desired emotion:** Possibility, intellectual excitement, and confidence that meaningful progress is achievable — without dismissing existing work or making the goal feel easy.

---

**Dependencies:** Applies to all site content. Cross-reference on any drafting decision.


## Decision 010 — 2026-06-18 — Homepage & Landing Page Media Guide

**Status:** Active — in progress

**Open thread:** [this chat]

**Scope:**
Establishing a media/image framework for the fommes.org homepage, with the output serving as a reusable guide for all landing pages on the site. Images on fommes are content-supportive, not content-carrying. Custom images can be produced. The guide governs placement, role, rhythm, and decision rules — not individual image briefs.

**Current known state (homepage):**
- Section 1 (Hero) — background image. Confirmed and locked.
- Section 2 (Problem) — highlight image, positioned right on desktop / top on mobile. Live.
- Sections 3–7 — media presence not yet defined.

**In progress:**
1. Industry standards for homepage/landing page media — rules, patterns, principles
2. Review of current homepage content section by section
3. Gap analysis — what is missing, what is optional, what should not exist
4. Output: media guide applicable to all landing pages

**Dependencies:**
- D-003 Homepage — section content and status
- D-006 / D-007 — two-layer model (Feminist Architecture / Movement Engine) informs image tone and subject matter

**Related items:**
- Image consistency principles session: https://claude.ai/chat/a63e76dc-4abf-433a-925f-fd239eccd7e4


## Decision 011 — 2026-06-22 — Job Posting Template: Adoption and Usage Protocol

**Status:** Active

**Open thread:** current

---

### Decision

Adopt the 12-section candidate-centric job posting template (SHRM / LinkedIn / candidate-centric recruiting practice) as the standard format for all Fommes job postings, going forward. The template file lives alongside `decisions.md` in the local project folder (same directory level), not inside this log itself.

**File:** `job-posting-template.md` (or equivalent name) — local folder, sibling to `decisions.md`.

---

### Why this template, why now

The template treats each section as the answer to a specific candidate question (why should I read this, why are you hiring, what does success look like, who will I work with, etc.), rather than as a list of company requirements. This matches the candidate-confidence problem already mapped in D-005: a no-salary, no-team, beyond-prototype startup has to earn trust section by section, not assert it. The template gives that earning-trust structure a repeatable shape.

---

### How the template's sections map to existing Fommes decisions

Several sections should not be drafted from a blank page — they should pull directly from material already resolved elsewhere in this log. Treat the following as fixed inputs, not open questions, each time a posting is drafted:

| Template section | Pulls from | Note |
|---|---|---|
| §1 Title & Hook (mission line) | D-006 — the pitch | *"Fommes is a feminist organism — built to make equality irreversible."* Use as-is or lightly adapted, not rewritten per posting |
| §2 Why This Role Exists | D-006 (two-layer model), D-007 (architecture vs. movement engine split) | Frame the role's problem/opportunity in terms of which layer it serves — architecture (body) or movement engine (metabolism) |
| §6 Must-Have Qualifications (leadership/co-founder roles only) | D-005 — three conditions (product, vision, role confidence) | D-005 governs *how Fommes itself must be ready* to approach a candidate, not what to ask of the candidate. Do not merge these into one set of bullets — see Dependencies below |
| §8 Why Join Us | D-006 (organism framing), D-005 (vision confidence attributes — brevity, clarity, future-orientation, etc.) | Vision statement used here must already have passed the 7-attribute check from D-005 before it is reused in a posting |
| §10 Company & Mission | D-006 (pitch + description), D-003 Homepage (once sections 2–4 revision lands) | Keep to the 100–150 word limit the template specifies — do not paste the full organism description |

Sections with no current Fommes-specific source material (§3 What Success Looks Like, §4 What You'll Do, §5 Who You'll Work With, §7 Nice-to-Have, §9 Compensation & Benefits, §11 Application Process, §12 Encouragement to Apply) are drafted fresh per role. They are role-specific by design and the template's own guidance for each applies directly.

---

### Relationship to D-005 (co-founder/executive conditions)

D-005 is **not superseded** by this template. The two serve different purposes:

- D-005 = readiness gate. Determines whether Fommes is in a position to approach a co-founder/exec candidate at all (TRL evidence, vision validation, written role definition with SDT mapping). This work happens *before* a posting is drafted.
- This template = the posting itself, used once the D-005 gate is cleared for leadership roles, or directly (without the D-005 gate) for non-leadership roles.

For any co-founder/executive-level posting, §6 Must-Have Qualifications should reflect the written role definition produced under D-005's sequenced checklist (item 4), not be drafted independently.

---

### Update protocol

This is a living template, not a one-time artifact. When a revised version is uploaded:

1. The new version replaces the file in place at the same directory level.
2. If section structure changes materially (sections added, removed, or renumbered), this decision log entry should be revised to keep the mapping table above accurate — log the change as a dated addendum under this same decision number rather than opening a new decision, unless the change is substantial enough to warrant its own entry.
3. Minor wording/example edits to the template do not require a decision log update.

---

### Dependencies

- D-005 — Co-founder/executive conditions: gates §6 for leadership roles; vision statement (validated) feeds §8
- D-006 — Feminist organism definition: source for §1, §2, §8, §10
- D-007 — Architecture vs. Movement Engine mapping: determines which "layer" framing a given role belongs to in §2
- D-003 Homepage: once sections 2–4 are revised to reflect the two-layer model, §10 should be checked against the updated homepage language for consistency

### Related items

- Template source: job posting template document (SHRM, LinkedIn, candidate-centric recruiting practice) — uploaded 2026-06-22
- To be filed under: `/about/manas` → `governance` → `leadership` (cross-reference with D-005 filing location) for leadership roles; general roles filed under careers/hiring section once that branch exists in the site tree

---
Here's the decision entry, matching the format and level of detail used in the log.

---

## Decision 012 — 2026-08-13 — Irreversibility Branch: Structure and Content Mapping

**Status:** Active — in progress, paused mid-way through Node 6

**Open thread:** : https://claude.ai/chat/c366b500-ce45-40b4-bed5-020674d4a2f3
---

### Purpose

The irreversibility branch had grown organically across many sessions into an irregular structure — pages filed by when they were written, not by the logic of the argument. This decision establishes the target structure (built from the argument itself, independent of current placement) and records the mapping of existing content to it, page by page, as completed so far.

---

### The argument's spine

Five/six logical moves, established before content-mapping began:

1. **Diagnosis** — feminism fails for structural reasons (fragmentation, reset problem, epistemic invisibility, backlash), not effort or conviction failures.
2. **Framework** — control theory names why: a system without a controller has no feedback loop, no retention, no correction mechanism.
3. **Pivot** — the diagnosis maps precisely onto CT's failure modes; a controller is shown to resolve them.
4. **Requirements** — what any controller for feminism must be capable of, derived (not asserted) from the CT requirements plus the actual feminist landscape (autonomous, fragmented, locally-scoped actors who cannot cede local control).
5. **Build** — the platform (feminist architecture) as one derived component.
6. **Sustaining** — the social movement (movement engine) as the second derived component, co-equal with the platform, not downstream of it.

### Content-type distinction established

Three levels apply within the design portion of the argument (nodes 4–6):

- **Requirements** — what the system must be capable of, and why. Technology-agnostic, derived from the problem.
- **Specifications** — how those requirements are interpreted into design decisions specific to fommes. Still abstract, but no longer generic.
- **Build** — the concrete instantiation: actual components, features, platform structure.

Requirements precede specs precede build. A build with no traceable requirement is arbitrary; a requirement with no eventual spec was never real.

---

### Target tree — nodes 1 through 7

| Node | Name | Status |
|---|---|---|
| — | Hub (irreversibility landing) | Not yet drafted |
| 1 | Why feminism stalls (diagnosis) | Structure locked, content mapped, two symptoms unwritten |
| 2 | Control theory (framework) | Structure locked, content mapped, integration pending |
| 3 | Closing the gap (pivot: problems + solution mapped onto CT) | Structure locked (3.1 problems / 3.2 solution, mirrored), content mapped, one placement question open (310) |
| 4 | What the controller must be (requirements: platform + movement, derived) | Structure locked (5 sub-nodes), content thin/vague, flagged for sharpening once Node 5/6 specs exist |
| 5 | The feminist architecture (platform specs) | Not yet started — almost no existing content |
| 6 | The movement engine (movement specs) | In progress — content pulled, sorting into requirements/specs/build in progress, paused |
| 7 | Governance as continuity | Confirmed empty — no source content exists anywhere in the export |

**Parked, not in the 1–7 sequence:** Node "initial fortune" (290 + children 324, 326, 328, 330) — the axioms/quantification-of-damage cluster. Conceptually this is "current assets" as a mirror to Node 1's "current problems," but formalizing it as its own node is deliberately deferred. Stays at branch root for now.

---

### Node 1 — locked detail

Landing page: two parts — scope-framing (why a structural lens), then overview (syndrome logic, map of symptoms, non-independence of symptoms).

Child pages, one per symptom:
- **Fragmentation** (source: 350) — ready, needs one added line distinguishing fragmentation-as-isolation from healthy internal plurality/disagreement (see below).
- **Hidden bias** (source: 218, to be written; note — do NOT merge with "stability," these are the same symptom under CT vocabulary, hidden bias is the plain-language name to use)
- **Backlash** (source: 219 canonical + 320) — robustness/resistance symptom, narrative-gravity mechanism.
- **Lack of resources** (source: 221, empty) — **open question, unresolved**: possibly a fourth distinct symptom, possibly a restatement of fragmentation.

Relocated out of Node 1: intersectionality / internal-divisions content (from 215 and 275) moves to the parked "initial fortune" node, reframed as a strength (healthy plurality/critique), not a structural failure — this was a mislabeling in the original draft (215) that conflated disagreement with isolation.

Retired/absorbed: 287 (inventory) absorbed into the landing-page overview, not a standalone page. 215 (biased state) superseded by 287 for landing-page content; salvage only unique items (economic dependency, political representation gaps, global variation) if wanted later.

---

### Node 2 — locked detail

- **316 (Control Theory)** — primary, live, stays as-is, to be expanded.
- **346 (Organizational Theory), 348 (Systems Theory)** — supporting concept pages, unchanged.
- **406's draft dissolves entirely**, redistributed four ways:
  - Loop-convergence explanation ("why looping closes the gap") → integrated into or as a child of 316.
  - Four-requirement breakdown (reference signal, sensor, comparator, actuator) → merge into 316's six-element table after a diff check (needs to happen — not yet done).
  - Three/four-layer model (idea → requirements → specifications → build) → new child page of 316, general structural-flow concept.
  - Scaling/responsiveness conditions (capacity, legibility, tunability) → **relocated to Node 4**, since these are controller-design-for-a-social-system content, not generic CT. Node 2 instead names "responsiveness" as an abstract property only, unpacked concretely later in Node 4.

---

### Node 3 — locked detail

Landing page: states the mapping exercise — feminism's problems and the CT-derived solution, shown to correspond precisely.

**3.1 — Problems** (mirrors 3.2): landing page (syndrome/compounding logic, sourced from 397 + 287's inventory note) + four child pages, one per break (fragmentation, hidden bias, reset, backlash), each showing the CT mapping specifically — not re-explaining the problem (that's Node 1) or the framework (Node 2), but making the correspondence explicit.

**3.2 — Solution** (mirrors 3.1): landing page (the controller as root fix — one root failure, one root fix — sourced from 397 section 5) + four child pages, how a controller addresses each break specifically.

Canonical sources: **397** (Feminism in a Control Theory Lens) canonical over 318 — same article, 397 wins on ID rule despite 318 being the live/polished copy; content diff needed before deleting 318 to ensure no live-only polish (working links, diagram refs) is lost. **219** (fragility) canonical over 283 (robustness) — same content, same diff-before-delete caution applies.

285 (stability) — folds in as the hidden-bias/stability child page content, not a separate special-case page (resolved — earlier suggestion to keep it standalone was wrong and corrected).

280 (fixing the controller) — largely superseded by 397/310, retire after confirming no unique content is lost.

**Open/unresolved:** placement of **310** (fommes and the controller) — likely the closing piece of 3.2, bridging into Node 4, but whether it's a separate page or folds into the 3.2 solution landing page as a closing section is undecided, deferred until Node 3 is actually drafted.

---

### Node 4 — locked structure, content still thin

Landing page: full derivation, compressed — CT controller requirements + the actual feminist landscape (autonomous, fragmented, locally-scoped, cannot cede local control) together rule out a conventional centralised organisation and derive the two-component form.

Sub-nodes:
- **4.1** — CT controller requirements (abstract, technology-agnostic, from Node 2+3)
- **4.2** — The feminist landscape (the reality constraint)
- **4.3** — Why a platform (engine derivation)
- **4.4** — Why a social movement (fuel derivation)
- **4.5** — Requirements for each component (the five-layer model from 408 — blueprint, build, operating conditions, population conditions, actuator conditions — arrived at as the *conclusion* of the derivation, not the opening premise as originally drafted in 408)

**Open/unresolved, explicitly flagged as unsatisfying in current form:** the requirements in 4.5 remain too vague to be useful as stated. Resolution deferred until Node 5 and Node 6 specs are drafted — a requirement should be sharpened by what specifically satisfies it; if a requirement can't be traced to a concrete spec, it likely wasn't precise enough as a requirement.

**Key correction made during this session:** 408's five-layer model was originally going to be used as Node 4's opening content. This was identified as a structural error — it stated the conclusion (platform + movement, and their sub-layers) without deriving it from the CT requirements and the feminist landscape first. The derivation was reconstructed and now precedes the five-layer model rather than being replaced by it.

---

### Node 5 — not started

No content mapping done yet. Only 229 (it tools) exists, empty. Confirmed as the largest content gap in the branch.

---

### Node 6 — in progress, paused here

Source pages identified and pulled:

**402 (community)** — growth-stages argument (offer → cohort → visible proof → scale), what the platform actively does at each stage, leadership-emergence argument (leaders grow from actuators, not imported).

**404 (community design)** — three distinct sections:
1. Four conditions for a lasting social movement (controller serves visibly; common cause holds across divergent action; movement remembers even when people change — continuity is structural; leaders grow from the ground up)
2. The population problem (purpose legible before participation; roles visible and enterable; entry gradual, proportionate to trust)
3. The actuator problem (gap visible to them; their action produces legible feedback; their role has real scope)

**Working hypothesis, not yet confirmed:** these four layers of 402/404 sort as — (1) the four conditions = requirements; (2) population problem = specs; (3) actuator problem = specs; (4) 402's growth-stages = build logic (the sequence the platform actively executes). This sort was proposed and the conversation paused before confirmation.

---

### Dependencies

- D-006 — organism definition (two-layer model): Node 4's platform/movement derivation arrives at this same conclusion independently, from the argument rather than asserting it — worth cross-checking for consistency once Node 4 is drafted.
- D-007 — architecture vs. movement engine content mapping: largely superseded by this more granular derivation; D-007 should be revisited once Nodes 4–6 are finalized to confirm it still holds or needs updating.
- D-008 — Term Validation Protocol: relevant if/when "controller," "actuator," or other CT-borrowed terms need formal validation before wider site use.

### Related items

- This chat — current, contains the full page-by-page content mapping reasoning not reproduced in full here
- Prior Feminism-in-CT-lens research chat: https://claude.ai/chat/cb16a09e-f7c4-4633-86c5-17f6326f35b9
- Narrative gravity / robustness research chat: https://claude.ai/chat/cb6ac24f-7b25-4f60-bbd9-78affd0fd0c3
- Coordination/fragmentation limits chat: https://claude.ai/chat/90dd347b-34a1-4e5a-9c5d-ea94d3e35ddf


## Decision 013 — 2026-08-13 — Reverse-Engineered Requirements: Wagtail/Next.js Tech Stack

**Status:** Active — exploratory, to be developed into a page

**Open thread:** https://claude.ai/chat/adb1f235-c372-4fb1-87eb-103d368f5d79

**Current state**

Exercise run in two passes:
1. Reverse requirements engineering from the chosen spec (Wagtail + Next.js, decoupled backend/frontend) — reconstructed functional, non-functional, organizational requirements and constraints that make this architecture the right answer, plus the implicit non-requirements it reveals.
2. Same reconstruction translated into non-technical, capability/outcome language for a content organization audience — governance, editorial control, speed, multi-language reach, cross-team collaboration, reliability, growth headroom, cost/pace — with a suggested one-line answer for "how does it do that" without derailing into architecture.

Not yet placed in the site tree. To become a page once branch is decided — likely candidate: technology/platform rationale page under Manas or an About/Governance branch, or a standalone stakeholder-facing brief.

**Dependencies**
- Related prior session: tech stack cost/deployment estimation — https://claude.ai/chat/5484274a-6d5d-4947-9146-5efaf8422d87
- D-006/D-007 (organism, two-layer model) — may inform how "architecture vs movement engine" framing maps onto this tech rationale when drafted

**Related items**
- This chat: https://claude.ai/chat/adb1f235-c372-4fb1-87eb-103d368f5d79

---

Here is Decision 014.

---

## Decision 014 — 2026-08-13 — Community Formation and Leadership Emergence: Conceptual Foundation

**Status:** Active

**Open thread:** current

---

### What was established

This session built the conceptual foundation for how Fommes forms a community, populates the platform with actuators, and grows leadership from inside. It is the underlying thinking for the Manas/Community branch — the movement engine side of the organism defined in D-006 and D-007.

---

### The framework built

A five-layer framework for any functional system that operates through human force, derived from control theory principles.

| Layer | Plain name | What it means |
|---|---|---|
| 1 | The blueprint | What the system needs to do, described as functions |
| 2 | The build | The real constructed infrastructure that makes those functions operable |
| 3 | Operating conditions | Room to grow / Built to be handed over / Change the rules without breaking the building |
| 4 | Population conditions | They know what it's for / There is something specific they can do / The door opens before the commitment is asked |
| 5 | Actuator conditions | They can see what is broken / They can see that what they did changed something / Their action actually matters |

---

### The Fommes-specific configuration established

The platform instantiates a controller — a collective coordinating body that sits above the local level without directing it. Local agents (activists, organisations) are simultaneously users of what the controller provides, actuators who act on the real system, and the source of future leadership for the controller itself.

Four conditions specific to this structure were identified for it to become a lasting social movement:

| Plain name | What it means |
|---|---|
| The controller serves, visibly | Service is structural, not just stated |
| Every local action is legibly part of the same thing | Common cause holds across divergent methods and terrains |
| The movement remembers even when the people change | Continuity is held by structure, not persons |
| Leaders grow from the ground up | Leadership pathway runs from local actuator to collective body |

---

### The community and leadership strategy

Three moves, in sequence:

**Move 1 — Start with the convinced**
Find and activate a small founding base — people who already carry the cause and are willing to act before the network exists. Their role is not just to participate. It is to make the platform real.

**Move 2 — Show it works**
Turn the founding base's activity into visible proof. Not a promise that the platform works — evidence that it already does, for people like the next person considering joining.

**Move 3 — Leaders come from the ground**
The people who act consistently, stay, and develop ownership become the leadership of the collective body. The pathway for this is built into the platform from the start — so the movement outlasts its founders.

---

### The refined strategy statement

> Building this community requires three deliberate moves, executed in sequence.
>
> The first is to find and activate a founding base — a small group of people who already carry the cause and are willing to act before the network exists. Their role is not just to participate. It is to make the platform real.
>
> The second is to make their activity visible and legible — to turn what the founding base does into evidence that others can read. Not a promise that the platform works. Proof that it already does, for people like them.
>
> The third is to grow leadership from inside. The people who act consistently, stay, and develop ownership become the leadership of the collective body. This is not a separate recruitment process. It is a designed pathway — built into how the platform recognises and develops contribution from the start.
>
> The movement does not depend on its founders to survive. That is the point.

---

### What this session did not resolve

- The exact site location of this material within Manas/Community is not yet determined — branch structure for Manas not yet mapped
- The five-layer framework has not yet been reviewed against the existing control theory content (D-002, D-004) to confirm there is no overlap or contradiction
- The community strategy statement is draft quality — not yet reviewed against D-009 voice and register before publication

---

### Dependencies

- D-006 — Feminist organism definition: the movement engine this session grounds is Layer 2 of the organism
- D-007 — Architecture vs. Movement Engine mapping: Manas/Community is the designated home for this material
- D-004 — Article on how Fommes addresses control theory flaws: the controller concept used here derives from that article's framing
- D-009 — Voice and register: applies to all drafted content before it goes live

### Related items

- D-006: organism definition and two-layer model
- D-007: content mapping — what lives in Manas vs Irreversibility branch
- D-004: control theory article — source of the controller concept applied here


## Decision 015    — 2026-08-13 — Article-Writing Workflow: Baseline Reference (With and Without AI)

**Status:** Active — reference protocol, use as background for any future article-writing task

**Open thread:** https://claude.ai/chat/4ac09765-1a57-4f4c-8df1-ae9420afdbfe

---

### Purpose

A verified, source-checked baseline of the professional article-writing workflow — established by cross-checking three independent AI-generated outputs against each other and against primary sources (SPJ Code of Ethics, Kovach & Rosenstiel, Poynter) — to use as a starting reference before drafting any article, rather than reconstructing the process from scratch each time.

---

### The baseline workflow (phase order)

1. Idea generation / pitching
2. Research / background gathering
3. Source identification and outreach
4. Reporting / interviewing / verification-in-the-field
5. Focus / angle development
6. Structuring / outlining
7. Drafting
8. Self-revision
9. Editorial review / line editing
10. Fact-checking / verification (pre-publication)
11. Copyediting / style editing
12. Legal / standards review *(conditional — high-risk or investigative content only)*
13. Headline / packaging
14. Final sign-off and publication
15. Post-publication correction / updates

**Confidence:** High on the existence and order of phases 1–4, 6–8, 13–15. Medium on exact granularity of 5, 9, 11, 12 (real, but no single canonical source enumerates their sub-steps — see full thread for per-phase reference audit).

---

### Verified sourcing (checkable, not just attributed)

- SPJ Code of Ethics (2014), p.1 lines 15–16, 20, 22–23; p.4 line 87 — governs source use, verification, corrections. https://www.spj.org/wp-content/uploads/2024/08/spj-code-of-ethics-draft-final-2014sep6.pdf
- Kovach & Rosenstiel, *The Elements of Journalism* — "discipline of verification" (transparency, humility, originality) — restated at https://www.tomrosenstiel.com/essential/journalism-as-a-discipline-of-verification/ (book page number not independently confirmed by me — check 3rd ed. directly if quoting).
- Chip Scanlan, "The Hourglass," Poynter, June 18, 2003 — structuring/hourglass form. https://www.poynter.org/reporting-editing/2003/the-hourglass-serving-the-news-serving-the-reader/
- MIT Writing and Communication Center — general prewriting/drafting/revising/editing model underlying phases 7–8. https://www.montclair.edu/center-for-writing-excellence/digitaldashboard/resources-for-writers/the-writing-process/

---

### Without AI — how the workflow runs

Each phase executed manually by the reporter/editor as described above; verification (phases 3, 4, 10) requires direct contact with primary sources or original documents — this cannot be delegated.

### With AI — where it fits and where it doesn't

| Phase | AI-assist appropriate? | Note |
|---|---|---|
| 1–2 Idea, research | Yes — compiling background, prior coverage | Human still checks currency/accuracy of AI-surfaced material |
| 3–4 Source ID, reporting | **No** | Verification against a live, primary, or original source cannot be AI-substituted — this is the phase D-008's Term Validation Protocol and the SPJ "use original sources" clause both bear on |
| 5–6 Focus, structuring | Yes | AI can propose angle/structure options for human selection |
| 7 Drafting | Yes, with D-009 (Voice and Writing Register) applied as the style constraint | |
| 8–9 Revision, editorial review | Yes, as a first pass | Human editorial judgment (fairness, gaps, legal risk) remains final |
| 10 Fact-checking | **AI-assisted, not AI-replaced** | AI can flag claims needing verification; cannot itself verify against primary sources |
| 11 Copyediting | Yes | |
| 12 Legal/standards | **No** | |
| 13–15 Headline, sign-off, publication, corrections | Mixed | AI can draft headline options; sign-off and correction judgment stay human |

---

### Dependencies

- D-008 — Term Validation Protocol (applies to any claim/term used in phase 5–6 before it's locked into a draft)
- D-009 — Voice and Writing Register (governs phase 7 drafting for all Fommes content)

### Related items

- Full workflow research + phase-by-phase source audit: this chat — https://claude.ai/chat/4ac09765-1a57-4f4c-8df1-ae9420afdbfe