# Fommes — Decisions Log

**Purpose:** the single append-only record of things that got *decided*, across chats. Modules 1–6 hold the current state of the project; this log holds the paper trail for how that state came to be. When a decision resolves something, update the relevant module(s) — this log is the pointer/summary, not a replacement for the modules.

**Numbering:** sequential, never reused — `D-001`, `D-002`, `D-003`... Continues the existing sequence already referenced in Module 4 (item 23) and Module 1/3/5's cross-references. If you don't know the next number, check the end of this file.

**One entry per decision**, even small ones. A decision is anything that moves an item out of Module 4 (open/rejected/schema-gap), changes something in Modules 1/2/3/5, or explicitly rejects a proposed direction. Routine drafting under an already-settled model (e.g. producing rule #5 with the already-proven Voice Conversion Algorithm) doesn't need an entry — only the *model* being settled did.

---

## How to Log a New Decision

1. Copy the entry template below.
2. Fill in every field — don't skip "What this doesn't resolve"; that's the field most likely to prevent re-litigation later.
3. Append it to the **Log** section at the bottom of this file (newest last, so the file reads chronologically).
4. **Update the source-of-truth module(s)** listed in "Modules Touched" — this file is a pointer, the module is where the actual content lives.
5. If the decision closes an item in Module 4's ledger, **move that item out of Module 4** (per Module 4's own instruction — don't leave it duplicated).
6. If the decision opens a *new* unresolved question, add it to Module 4 rather than leaving it implicit in this entry.

---

## Entry Template

```
### D-XXX — [Decision Title]

**Date:** YYYY-MM-DD
**Status:** Proposed / Confirmed / Rejected / Superseded (by D-YYY)
**Axis (if applicable):** A (Force — Constitution/Principle/Rule/Procedure) / B (Sort — Domain/Subsection) / Schema / Process / N/A

**Decision:**
[One or two sentences — what was actually decided, stated as a conclusion, not a discussion summary.]

**Why:**
[The reasoning that settled it. If a source (a Module 2 reference, a Constitution article, a prior D-XXX) did the deciding, name it — don't restate the reasoning as if it's new.]

**Resolves (Module 4 ledger items):**
[Item numbers closed by this decision, e.g. "Item 6 (appealable=False criteria)." Write "None" if this decision doesn't close a ledger item.]

**Opens / flags (new Module 4 items, if any):**
[New unresolved questions this decision surfaces. Write "None" if it doesn't.]

**Modules touched (update these to match):**
[e.g. "Module 3 — Rule 2 header; Module 4 — remove item 6, moved to Module 3."]

**What this does NOT resolve:**
[Adjacent questions this decision might look like it settles but doesn't. This is the field that prevents someone re-opening a settled question by accident, or assuming more was decided than actually was.]

**Cross-refs:** [Other D-XXX entries this supersedes, depends on, or relates to.]
```

---

## Field Notes (why each field exists)

- **Status** mirrors the ledger's own tags where possible — a "Confirmed" decision is the thing that moves a Module 4 item from 🟡/🔴 to resolved-and-removed; a "Rejected" decision is what populates Module 4's ⚫ section (e.g. the Precautionary Hold rejection). "Superseded" exists so old entries aren't deleted, only marked — this file is append-only.
- **Axis** exists because Module 1's Two-Axis Clarification is load-bearing: a decision that changes what overrides what (Axis A) is a different weight of thing than one that just changes filing/findability (Axis B). Tagging this at decision-time avoids re-deriving it later. Use "Schema" for RulePage/model-field decisions and "Process" for workflow decisions (e.g. Module 6's execution sequence) that aren't really Axis A or B at all.
- **Resolves / Opens** are separate fields on purpose — most real decisions do a bit of both (e.g. confirming the coarse-per-domain principle model resolves item 1 but was itself only tested, not fully signed off per-domain — see Module 5's own status note). Don't force a decision into "fully resolves" if it's actually partial; say so in "What this does NOT resolve" instead.
- **"What this does NOT resolve"** is the field most often skipped and most often needed — e.g. Module 5 being a *candidate* set of principles, not a confirmed one, is exactly the kind of distinction this field exists to preserve, so a future chat doesn't treat the draft as settled.

---

## Log

*(Newest entries appended at the bottom. Entries below are illustrative placeholders matching the D-001/D-002/D-003 references already made in Modules 1, 3, and 4 — replace with the real historical text if it exists elsewhere, or confirm these as the actual record.)*

### D-001 — [placeholder — confirm/replace with actual title]

**Date:**
**Status:**
**Axis (if applicable):**

**Decision:**


**Why:**


**Resolves (Module 4 ledger items):**


**Opens / flags (new Module 4 items, if any):**


**Modules touched (update these to match):**


**What this does NOT resolve:**


**Cross-refs:**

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

**Cross-refs:** Referenced by Module 3 Rule 4, Module 4 item 8, Module 5 Domain 7.

---

### D-003 — [placeholder — confirm/replace with actual title]

**Date:**
**Status:**
**Axis (if applicable):**

**Decision:**


**Why:**


**Resolves (Module 4 ledger items):**


**Opens / flags (new Module 4 items, if any):**


**Modules touched (update these to match):**


**What this does NOT resolve:**


**Cross-refs:**

---

### D-004 — [not yet drafted]

Per Module 4 item 23: the full decisions report for the original thread exists as a separate file, but this short pointer entry — matching D-001–D-003's format — still needs drafting from that report. Do this next, then remove item 23 from Module 4.

---

**Next available number:** D-005