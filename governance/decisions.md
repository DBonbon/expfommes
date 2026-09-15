# Fommes - governance — Decisions Log

### D-001 — AI-Assisted Editorial Pipeline: Baseline Research on Existing Practice

**Date:** 2026-08-13
**Status:** Confirmed (research baseline — not a pipeline design decision)
**Axis (if applicable):** Process

**Decision:**
Before designing an AI-assisted editorial pipeline, conducted comparative research on how leading organizations (AP, Reuters, NYT, MIT News, Wikipedia, Springer Nature/Elsevier/Wiley via COPE, GitLab, legal-AI vendors) actually govern AI use in content production — extracting *existing* practice rather than proposing a Fommes-specific workflow yet.

**Why:**
Before inventing a process, it mattered to know what already works (or doesn't) at organizations with rigorous editorial standards, and where the public evidence is strong vs. speculative. Findings were tagged Documented / Reported / Inference / Hypothesis / Unknown throughout to avoid overstating certainty. Full report: `ai-editorial-workflows-research.md`.

**Resolves (Module 4 ledger items):**
None — this predates and sits outside the Modules 1–6 rule-drafting ledger; it's foundational research for a separate (not yet started) editorial-pipeline track.

**Opens / flags (new Module 4 items, if any):**
Not tracked in Module 4 (out of that module's scope), but the following were flagged as needing Fommes-specific decisions later:
- Recurring pattern to adopt as baseline: AI confined to periphery (ideation, summarization, formatting) — never sourcing, verification, or final accountability.
- Adopt "AI output = unvetted source material" framing (AP/Reuters standard) as the default trust posture.
- Fommes' own disclosure threshold for "material AI role" is undefined — AP/Reuters leave this ambiguous industry-wide; Fommes should not copy that ambiguity.
- Citation-verification approach undecided: external DB cross-check (CrossRef/Semantic Scholar-style) preferred over model self-report — RAG alone is not sufficient (Stanford RegLab found 17–33% hallucination in commercial legal-AI despite near-zero vendor claims).
- No organization studied documents a factual-conflict-resolution process — Fommes will need to define its own.

**Modules touched (update these to match):**
None of Modules 1–6 (this is a separate editorial-pipeline track, not yet formalized into its own module).

**What this does NOT resolve:**
No pipeline decisions were made — this entry is a reference baseline only, for D-002-and-later pipeline-design decisions on that separate track. Does not touch RulePage content, Tier 1 principles, or any Module 1–6 material directly.

**Cross-refs:** Reference point for future editorial-pipeline design decisions (not yet numbered). Chat: https://claude.ai/chat/b7b7637d-8ad1-471e-aded-80ae43a55a7e

---

### D-002 — Epistemic legitimacy of identity requirements (cross-chat research)

**Date:**
**Status:** Confirmed
**Axis (if applicable):** N/A (conceptual/foundational, informs Schema + Rule content)

**Decision:**
The actual rationale for requiring identity on Fommes is persistent, accountable authorship — not identity-verification for its own sake. A consistently-used pseudonym can, in principle, satisfy this underlying goal without requiring a legal name.

**Why:**
Named real-name policies carry real safety risk for activists (doxxing, stalking, workplace/family retaliation); the epistemic goal (knowing you're dealing with the same accountable person over time) doesn't actually require a *legal* name to be met.

**Resolves (Module 4 ledger items):**
None outright — this is the reasoning that item 8 (pseudonym exception) and Module 5's Domain 7 principle both depend on, but the mechanism itself is still undesigned.

**Opens / flags (new Module 4 items, if any):**
Item 8 (pseudonym/risk-exception mechanism) stays open, now with its rationale anchored here instead of floating.

**Modules touched (update these to match):**
Module 3 (Rule 4 — real-name deliberately dropped, flag references D-002), Module 4 (item 8), Module 5 (Domain 7 principle sourcing).

**What this does NOT resolve:**
The actual mechanism (public pseudonym + privately verified identity? something else?) is not designed by this decision — only the *reason* a pseudonym could be acceptable is settled.

**Cross-refs:** Referenced by Module 3 Rule 4, Module 4 item 8, Module 5 Domain 7. Related source-of-record chat, where this topic was researched in more depth and should be referenced rather than re-derived when rules touching identity/epistemic legitimacy are drafted: https://claude.ai/chat/a9fb8d36-807a-44ad-9c94-33cc29914192

---

### D-003 — Fommes Governance Framework: Start & Evolution Prompt (Exploratory — Not Yet Rules)

**Date:** 2026-08-13
**Status:** Proposed (exploratory scaffolding — needs deeper review before use)
**Axis (if applicable):** Process

**Decision:**
Rather than starting governance design from zero, drafted and iteratively refined an AI-exploration prompt covering how Fommes' governance should work at **start** (day zero, pre-members) and through **evolution** (as the network scales). This chat is the reference point going forward for governance, scaling, and forming questions — not a source of settled rules yet.

**Why:**
Governance for a social/feminist confederation needs to do two things at once that are often in tension: recruit trustworthy leaders and members, while giving those members real autonomy and support rather than top-down control. The founding association (Swiss Verein) needs a defensible role as enabler, not controller, from the first member onward. The prompt was built iteratively: (1) general shape — shared goal → leadership rules → membership/succession → trust mechanisms → durability; (2) grounded in Fommes specifically, using the homepage's shared goal (making women's equality irreversible) and the "manas" community/join model (autonomy + unconditional support + staged path to leadership); (3) reframed around start-phase rules (day zero, first members/leaders) vs. evolution-phase rules (growth pipeline, founding-association handover, trust-by-design, rule evolution at scale), plus a Swiss-association-law constraint. The prompt itself has not yet been run — no governance rules have been generated from it.

**Resolves (Module 4 ledger items):**
None.

**Opens / flags (new Module 4 items, if any):**
- Concrete start-phase minimal charter — not drafted.
- Explicit founding-association handover triggers/timeline — not drafted (relates to Module 1's "stated handover policy exists in principle, mechanism deferred").
- Trust/legitimacy mechanisms — should pull in D-002's epistemic-legitimacy research rather than re-deriving it, since that chat already treats mechanisms directly relevant to trust-by-design here.
- How founding-association authority formally transfers to member-led governance over time — no answer proposed yet.

**Modules touched (update these to match):**
None of Modules 1–6 directly yet — this is a parallel governance-design track that will eventually feed Module 1 (handover mechanism, Legal Entity vs. Movement) once it produces actual decisions.

**What this does NOT resolve:**
No governance rules exist yet from this track. This entry records that a working prompt/anchor exists and where to extend it — it is not itself a ruling on start-phase or evolution-phase governance. Additional source documentation (beyond the homepage) is still needed before the prompt is finalized and run.

**Cross-refs:** Anchor chat for future governance/scaling/forming exploration — extend rather than re-derive. Depends on D-002 for trust/legitimacy content. Chat: https://claude.ai/chat/f2af5d0d-3ff2-42c4-81fc-0a222ec1b564

---

### D-004 — Pointer Entry for Original-Thread Decisions Report

**Date:** [not yet confirmed — fill in]
**Status:** Proposed (scaffold only — needs completion against the source report)
**Axis (if applicable):** N/A / Process

**Decision:**
[Not yet drafted in full. Per Module 4 item 23, a full decisions report for the original project thread already exists as a separate file (`fommes-thread-decisions-report.md`), but its content has not been provided in this context, so this entry cannot yet summarize what it actually decided. This is a placeholder matching the D-001–D-003 format, reserved as D-004, to be completed once that report's content is available here.]

**Why:**
[Pending — depends on the source report's actual reasoning.]

**Resolves (Module 4 ledger items):**
Item 23 will be resolved once this entry is completed with real content (the pointer entry itself, once filled in, closes item 23 — the gap was the *missing pointer entry*, not the report itself, which already exists).

**Opens / flags (new Module 4 items, if any):**
[Pending — depends on what the source report contains.]

**Modules touched (update these to match):**
[Pending.]

**What this does NOT resolve:**
This scaffold entry does not yet resolve item 23 on its own — it only reserves the slot and format. Item 23 stays open in Module 4 until this entry is actually filled in from `fommes-thread-decisions-report.md`.

**Cross-refs:** `fommes-thread-decisions-report.md` (source report, full version — not yet reviewed in this context).

---

### D-005 — Meritocracy layer: proof-of-concept design (task/ask system + tracking log)

**Date:** 2026-09-14
**Status:** Proposed
**Axis (if applicable):** Process

**Decision:**
Adopt a minimal, low-tech proof-of-concept for the meritocracy layer: a single tracked log (member · action · credit type K/O/G · size tag · date · confirmer · status), four task-size degrees (D1 ~10min / D2 ~1hr / D3 ~1day / D4 ~10day), a two-speed recognition model (fast/self-logged for small actions, evidence + confirmer sign-off within a fixed window for large ones), and a member-facing "ask" flow where active-tier (not passive-tier) members can post help requests that others claim and fulfill against the same log.

**Why:**
Chosen for feasibility at zero-scale — buildable with a form + shared sheet + existing chat, no code required — and grounded in three documented precedents rather than invented from scratch: HOT Tasking Manager's practice of restricting task/project creation to members with prior track record (anti-gaming); GitHub "good first issue" research showing newcomer retention tracks interaction/response quality more than task difficulty; and the COVID-19 mutual aid network pattern of starting with a Google Form + spreadsheet "asks/offers" board, which is the direct precedent for this exact MVP shape.

**Resolves (Module 4 ledger items):**
None — this track sits outside the existing rule-drafting ledger (Modules 1–6), which concerns `RulePage` content, not the credit/advancement mechanism itself.

**Opens / flags (new Module 4 items, if any):**
- Confirmation-window length (the SLA for large-contribution sign-off) — not fixed, currently a placeholder "commit to a concrete number."
- No defined trigger for when the spreadsheet/form MVP should be replaced by dedicated tooling — the mutual aid precedent shows this breaking point exists (dispatchers/spreadsheets becoming unmanageable) but Fommes' own threshold isn't set.
- Gating rule ("active tier can post asks, passive cannot") is a working assumption, not yet tested against real member behavior.
- Broker/convener review role for asks — currently assumed to be a single person; no plan yet for when that doesn't scale.

**Modules touched (update these to match):**
None of Modules 1–6 directly (those govern `RulePage`/rule content). This decision starts a separate, not-yet-numbered design track for the credit/advancement/tasking mechanism — worth creating a dedicated module (e.g. "Module 7 — Meritocracy & Credit System") if this proof of concept gets formalized, so it isn't left floating outside the modular structure.

**What this does NOT resolve:**
Does not resolve the full governance-scale tensions raised in Stage 1 (gaming resistance at scale, succession, domain-relative thresholds, credit-type exchange rate fairness) — this decision is explicitly a small-scale, single-operator starting point, not a scaled design. Does not resolve the convener-threshold mechanics from the original meritocracy-layer brief (credit totals triggering promotion) — this entry covers only the task/ask/tracking proof of concept, not the advancement-threshold rules themselves. Does not decide the confirmation-window length or the spreadsheet-to-tool transition trigger — both flagged above as open, not settled here.

**Cross-refs:** Relates to the parallel "Structural conditions for feminist movement institutionalization" and "Governance design context factors for Fommes" threads (credit system, convener model, leadership pipeline) — not yet reconciled with this entry. Source chat: https://claude.ai/chat/dfc2034e-1669-4159-8518-cb912a07489c

---

### D-006 — Tracking Entry: Chats Flagged as Needing a Decision (Not Yet Decided)

**Date:** 2026-09-14
**Status:** Proposed (this entry decides nothing itself — it records what still needs deciding)
**Axis (if applicable):** N/A / Process

**Decision:**
No decision has been made here. This entry exists only to record a set of open chats — surfaced while closing browser windows — that contain draft framework/schema content or proposed resolutions which were never explicitly confirmed or logged, so they aren't lost when the windows close.

**Why:**
A sweep of project chats surfaced several threads where real structural work happened (drafted decisions, proposed schema attributes, proposed resolutions to open Module 4 items) but no corresponding D-XXX entry or module update was ever made. Logging the pointer now prevents this material from becoming untraceable once the source chats are closed.

**Resolves (Module 4 ledger items):**
None — nothing below is confirmed yet.

**Opens / flags (new Module 4 items, if any):**
None new — the items below mostly relate to *existing* Module 4 items (3, 21) plus un-ledgered schema/process work. Each needs its own review pass and, where appropriate, its own D-XXX entry once actually decided:

1. **Council activation / Decision 001** — https://claude.ai/chat/1e5d5488-2776-454e-b198-ae9d22846676 — a `DecisionPage` JSON object (Fommes Council activation under its Initial Composition, issued via Stewardship) was drafted, not confirmed as final or logged.
2. **Legal-reference structure for governance pages** — https://claude.ai/chat/f7a0d006-d7ab-459a-8a94-c2135b0b6969 — a framework for which record types require `legal_ref`, plus status/cascade logic (revocation, dissolution, reassignment), was worked out but never logged as a schema decision.
3. **Constitution supremacy articles** — https://claude.ai/chat/f87caf7b-b66e-429f-aac6-890013e1f3bc — additional constitutional articles beyond the original 5 (Supremacy Clause, Rule of Recognition, Elastic Delegation, Open Registry, Operational Security Exception, Article 8 — Delegation of Authority) were drafted; the chat itself flags this as not logged in Module 4. Highest priority — touches Module 1 directly.
4. **Constitution/registry display convention** — https://claude.ai/chat/d1383ab9-5d3e-4731-8566-0585aabec549 — research concluded legal registry and constitution are never parent-child, which looks like a real answer to Module 4 item 3, but was never carried into Module 1/4.
5. **RulePage attribute reorganization** — https://claude.ai/chat/761d0f66-9121-4076-bc26-f6f01cad4d63 — attributes regrouped functionally, `body_how` split into application vs. enforcement, and a 4th model (`SanctionRung`) surfaced as needed. Not logged as a schema decision.
6. **8-domain taxonomy is a separate, unadopted project** — https://claude.ai/chat/21fa04ef-f5aa-4fe8-bcb5-b500ea685168 — clarified that the 8-domain "Constitutional Root/Supremacy Clause" list (source of item 3's articles) was never adopted into Fommes. Worth a short confirming entry to prevent future re-confusion.
7. **Domain/Subsection naming kept as-is** — https://claude.ai/chat/611357d5-49a5-48de-ba31-a92b70db7610 — a recommendation to keep "Domain/Subsection" naming was given; unclear whether explicitly confirmed.

**Modules touched (update these to match):**
None yet — no module has been edited by this entry. Items 3 and 4 above, once actually decided, would touch Module 1 (Constitution) and Module 4 (item 3). Item 5 would touch Module 2 (schema). Items 1 and 2 would touch a governance/DecisionPage schema area not yet represented in Modules 1–6.

**What this does NOT resolve:**
Nothing above is confirmed. This entry is a pointer/index only — each item still needs its own review and, once actually decided, its own dedicated D-XXX entry (or a revision of this one to "Confirmed" per item, if handled that way instead). Do not treat any of the seven items as settled on the basis of this entry.

**Cross-refs:** Relates to Module 4 items 3 and 21. Supersedes nothing; each item above may eventually be split into its own D-007+ entry.


Good catch — two separate numbering systems got tangled. **D-XXX** is this project's own meta decision log (`decisions-meta.md`) — it tracks decisions *about the project itself* (schema conventions, taxonomy calls, process rules like "file under the organ that owns the data"). **Decision 001/002/003** are `DecisionPage` records that live *on the Fommes platform*, in the CL/SG registries — the institutional memory Spokesperson will eventually read and act from. D-007 belongs to the former; it should describe the naming convention, not be mistaken for one of the records it's describing.

Here's D-007 corrected to say that explicitly:

```
### D-007 — Decision Records File Under the Organ That Owns the Data Going Forward

**Date:** 2026-09-14
**Status:** Confirmed
**Axis (if applicable):** Process

**Decision:**
On the Fommes platform, a `DecisionPage`'s registry location is determined by which organ owns and will reference that data going forward, not by which organ formally exercised the authority to make it. Council's constitutional power to elect/appoint does not mean records of that appointment file under Council's registry.

**Why:**
Council's relationship to the Steering Group is elect → recall → review-on-request, not ongoing management. Filing SG's or Spokesperson's founding records under Council's registry would misstate that as a management relationship the Constitution doesn't establish. A decision's `issuing_body`/`authority_refs` fields preserve who acted; the filing location reflects who the data belongs to.

**Resolves (Module 4 ledger items):**
None.

**Opens / flags (new Module 4 items, if any):**
None.

**Modules touched (update these to match):**
None — this is a project-level convention (`decisions-meta.md`), separate from the numbered `DecisionPage` records (Decision 001, 002, 003...) that live in the live Fommes production registry. The two numbering systems (`D-XXX` here vs. `Decision NNN` on-platform) are independent and should not be conflated.

**What this does NOT resolve:**
Does not determine `decision_method`'s valid enum values, or resolve the placeholder `parent_key` names used in the production `DecisionPage` drafts; does not itself activate the Council, Steering Group, or Spokesperson on the platform — those remain the separate Decision 001/002/003 records below.

**Cross-refs:** Governs the filing convention applied to Decision 001 (Council Activation), Decision 002 (Steering Group Appointment), and Decision 003 (Spokesperson Activation) in the Fommes production registry.
```

Now Decisions 001–003, as `DecisionPage` records for the platform:

```json
{
  "key": "decision_001_council_activation",
  "title": "Decision 001 — Activation of the Fommes Council",
  "page_type": "main.DecisionPage",
  "parent_key": "cl_registry_decisions",
  "fields": {
    "display_order": 10,
    "decision_date": "2026-09-04",
    "summary": "Activation of the Fommes Council under its constitutionally-defined Initial Composition.",
    "decision_method": "???",
    "issuing_body": "govunit_stewardship",
    "authority_refs": ["rule_const_initial_composition", "rule_sa_stewardship_responsibility"],
    "decision_text": [
      {
        "type": "text",
        "value": "<p>By this decision, the Fommes Council is activated and constituted, effective 2026-09-04, pursuant to the Constitution's Initial Composition article, with its initial composition comprising the members of Sorelle.</p><p>This decision is issued by the Stewardship organ, acting under the Stewardship Agreement's Stewardship Responsibility provision — no other organ presently being capable of executing the Council's own activation.</p><p>Responsibility for this matter is expected to be assumed by the Fommes Council itself, once operating independently of stewardship support.</p>"
      }
    ]
  }
}
```

```json
{
  "key": "decision_002_steering_group_appointment",
  "title": "Decision 002 — Appointment of the Steering Group",
  "page_type": "main.DecisionPage",
  "parent_key": "sg_registry_decisions",
  "fields": {
    "display_order": 10,
    "decision_date": "2026-09-04",
    "summary": "Appointment of the initial Steering Group by the Fommes Council.",
    "decision_method": "???",
    "issuing_body": "govunit_fommes_council",
    "authority_refs": ["rule_const_fommes_council", "rule_const_steering_group"],
    "decision_text": [
      {
        "type": "text",
        "value": "<p>By this decision, the Fommes Council appoints the initial Steering Group, pursuant to the Constitution's provision that the Steering Group is elected by and accountable to the Council.</p><p>This record is filed under the Steering Group's own registry, as the data it establishes belongs to and will be referenced by the Steering Group going forward, consistent with D-007's filing convention.</p><p>Responsibility for this matter is expected to be assumed by the Fommes Council in its ongoing electing/recalling capacity; day-to-day reference to this record is expected to be assumed by the Steering Group itself.</p>"
      }
    ]
  }
}
```

```json
{
  "key": "decision_003_spokesperson_activation",
  "title": "Decision 003 — Activation of the Spokesperson Office and Residual Acting Authority",
  "page_type": "main.DecisionPage",
  "parent_key": "sg_registry_decisions",
  "fields": {
    "display_order": 20,
    "decision_date": "2026-09-04",
    "summary": "Activation of the Spokesperson Office, with authority to act on any matter for which no other convened body currently has responsibility.",
    "decision_method": "???",
    "issuing_body": "govunit_steering_group",
    "authority_refs": ["rule_const_spokesperson_office", "rule_const_delegation_of_authority", "rule_const_authority_within_mandate"],
    "decision_text": [
      {
        "type": "text",
        "value": "<p>By this decision, the Steering Group activates the Spokesperson Office, pursuant to the Constitution's Spokesperson Office article.</p><p>Consistent with that article's provision that the Spokesperson Office may decide matters for which no other body, group, office, or person has responsibility, the Spokesperson is confirmed to hold standing authority to act — including to propose and establish new domains of activity — in any area not yet under the authority of a convened body, until such a body exists and assumes that authority.</p><p>This authority is residual, not exclusive: it lapses for a given matter as soon as a body with proper mandate over that matter is constituted.</p>"
      }
    ]
  }
}
```

Same open items as before: `decision_method`'s real enum values, and confirmation of the two `parent_key` placeholders (`cl_registry_decisions`, `sg_registry_decisions`).