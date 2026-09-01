### D-001 — AI-Assisted Editorial Pipeline: Baseline Research on Existing Practice

* **Date**: 2026-08-13
* **Status**: ✅ Active — Reference
* **Decision**: Before designing our own AI-assisted editorial pipeline, we conducted comparative research on how leading organizations (AP, Reuters, NYT, MIT News, Wikipedia, Springer Nature/Elsevier/Wiley via COPE, GitLab, legal-AI vendors) actually govern AI use in content production — extracting *existing* practice, not proposing our own workflow yet.

**Problem/analysis**: We need to design an editorial pipeline that scales content production while keeping factual accuracy, low hallucination, and editorial credibility high. Before inventing a process, we wanted to know what already works (or doesn't) at organizations with rigorous standards, and where the public evidence is strong vs. speculative.

**Solution/approach**: Ran a sector-by-sector reverse-engineering study (news wires, newspapers, science publishers, technical docs, knowledge orgs, legal-AI/RAG vendors), tagging every finding as Documented / Reported / Inference / Hypothesis / Unknown to avoid overstating certainty. Full report: `ai-editorial-workflows-research.md`.

**Settings/related-items/next-steps**:
- Recurring pattern to adopt as a baseline: AI confined to periphery (ideation, summarization, formatting) — never sourcing, verification, or final accountability.
- Adopt "AI output = unvetted source material" framing (AP/Reuters standard) as our default trust posture.
- Decide our own disclosure threshold for "material AI role" (AP/Reuters leave this undefined — a known industry gap; we should not copy the ambiguity).
- Decide citation-verification approach: external DB cross-check (CrossRef/Semantic Scholar-style), not model self-report — RAG alone is *not* sufficient (Stanford RegLab found 17–33% hallucination in commercial legal-AI despite "near zero" vendor claims).
- Open question carried forward: no organization studied documents a factual-conflict-resolution process — we'll need to define our own since none exists to borrow.
- ⚠️ **Flag for content creators/users**: current AI tools' own accuracy claims (including RAG-grounded ones) are not reliable without independent audit — treat vendor/marketing hallucination-rate claims as unverified until tested.

**Result**: Baseline research complete, no pipeline decisions made yet — this log entry is a reference point for D-002+ (actual pipeline design decisions).
- Report: `ai-editorial-workflows-research.md`
- Chat: https://claude.ai/chat/b7b7637d-8ad1-471e-aded-80ae43a55a7e

let's write log number 2, in this below format. in short note that this chat treats epistemic legitimacy mechanism, i aim to apply to fommes, so when we arrive to this topic and write rules for this, we should reffer to this chat rather  than starting from zero. chat url is -  https://claude.ai/chat/a9fb8d36-807a-44ad-9c94-33cc29914192 -and emplate decision is - ### D-001 — AI-Assisted Editorial Pipeline: Baseline Research on Existing Practice
* **Date**: 2026-08-13
* **Status**: ✅ Active — Reference
* **Decision**: Before designing our own AI-assisted editorial pipeline, we conducted comparative research on how leading organizations (AP, Reuters, NYT, MIT News, Wikipedia, Springer Nature/Elsevier/Wiley via COPE, GitLab, legal-AI vendors) actually govern AI use in content production — extracting *existing* practice, not proposing our own workflow yet.
**Problem/analysis**: We need to design an editorial pipeline that scales content production while keeping factual accuracy, low hallucination, and editorial credibility high. Before inventing a process, we wanted to know what already works (or doesn't) at organizations with rigorous standards, and where the public evidence is strong vs. speculative.
**Solution/approach**: Ran a sector-by-sector reverse-engineering study (news wires, newspapers, science publishers, technical docs, knowledge orgs, legal-AI/RAG vendors), tagging every finding as Documented / Reported / Inference / Hypothesis / Unknown to avoid overstating certainty. Full report: `ai-editorial-workflows-research.md`.
**Settings/related-items/next-steps**:
- Recurring pattern to adopt as a baseline: AI confined to periphery (ideation, summarization, formatting) — never sourcing, verification, or final accountability.
- Adopt "AI output = unvetted source material" framing (AP/Reuters standard) as our default trust posture.
- Decide our own disclosure threshold for "material AI role" (AP/Reuters leave this undefined — a known industry gap; we should not copy the ambiguity).
- Decide citation-verification approach: external DB cross-check (CrossRef/Semantic Scholar-style), not model self-report — RAG alone is *not* sufficient (Stanford RegLab found 17–33% hallucination in commercial legal-AI despite "near zero" vendor claims).
- Open question carried forward: no organization studied documents a factual-conflict-resolution process — we'll need to define our own since none exists to borrow.
- ⚠️ **Flag for content creators/users**: current AI tools' own accuracy claims (including RAG-grounded ones) are not reliable without independent audit — treat vendor/marketing hallucination-rate claims as unverified until tested.
**Result**: Baseline research complete, no pipeline decisions made yet — this log entry is a reference point for D-002+ (actual pipeline design decisions).
- Report: `ai-editorial-workflows-research.md`
- Chat: https://claude.ai/chat/a9fb8d36-807a-44ad-9c94-33cc29914192


That URL is this very conversation — so D-003 documents this governance-exploration chat itself. Here's the entry, matching your format:

---

### D-003 — Fommes Governance Framework: Start & Evolution Prompt (Exploratory — Not Yet Rules)

* **Date**: 2026-08-13
* **Status**: 🟡 In Progress — Exploratory, needs deeper review before use
* **Decision**: Rather than starting governance design from zero, we drafted and iteratively refined an AI-exploration prompt covering how Fommes's governance should work at **start** (day zero, pre-members) and through **evolution** (as the network scales). This chat is the reference point going forward for governance, scaling, and forming questions — not a source of settled rules yet.

**Problem/analysis**: Governance for a social/feminist confederation needs to do two things at once that are often in tension: recruit trustworthy leaders and members, and give those members real autonomy and support rather than top-down control. The founding association (a Swiss Verein) needs a defensible role as enabler, not controller, from the very first member onward.

**Solution/approach**: Built the prompt iteratively:
1. First pass established the general shape — shared goal → leadership rules → membership/succession → trust mechanisms → durability.
2. Second pass grounded it in Fommes specifically, using the homepage content as the unifying element (the shared goal: making women's equality irreversible, chosen as the largest common-denominator axis across feminist traditions) and the "manas" community/join pages as the model for autonomy + unconditional support + staged path to leadership.
3. Reframed around **start-phase rules** (day zero, first members/leaders) vs. **evolution-phase rules** (member growth pipeline, founding-association handover, trust-by-design, rule evolution at scale), plus a Swiss-association-law constraint.
4. Prompt has not yet been run — no actual governance rules have been generated or decided yet.

**Settings/related-items/next-steps**:
- This chat is now the anchor for future governance/scaling/forming exploration — extend it rather than re-deriving the shared-goal reasoning or the autonomy/support framing from scratch.
- Flagged gap: the prompt is still exploratory scaffolding, not decision-ready. It needs another pass of clarification before it yields usable rules — in particular: (a) concrete start-phase minimal charter, (b) explicit founding-association handover triggers/timeline, (c) trust/legitimacy mechanisms — **this is where D-002's epistemic legitimacy research should be pulled in rather than re-derived**, since that chat already treats epistemic legitimacy mechanisms directly relevant to trust-by-design here.
- Outstanding: user still needs to supply additional documentation (beyond homepage) before the prompt is finalized and run.
- Open question carried forward: how founding-association authority formally transfers to member-led governance over time — no answer proposed yet, flagged for the next working session.

**Result**: Prompt drafted and refined across two homepage-informed iterations; not yet executed. Chat serves as the working anchor for governance-track decisions; deeper review and cross-reference to D-002 required before rules are finalized.
- Chat: https://claude.ai/chat/f2af5d0d-3ff2-42c4-81fc-0a222ec1b564

    