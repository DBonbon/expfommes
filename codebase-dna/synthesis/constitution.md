# Constitution

## Purpose
The single, versioned source of truth for this codebase's architectural rules.
Every rendered document (README, developer guide, CONTRIBUTING, agent
instructions) is a projection of this file plus the Phase 1 findings — never
an independent reading of the code. Do not edit rendered documents directly;
edit this file and re-render.

## Version
v0.1

## Status
Draft — no rules ratified yet.

## Verified against commit
TBD

---

## How to read this file

Each rule has:
- **ID** (R-*) — stable, referenced by rendered documents as an inline citation
- **Statement** — what the pattern is
- **Rationale** — why; cites finding IDs (F-DEC-*) or intent documents. If
  unknown, says so explicitly rather than inventing a reason.
- **Scope** — which module types/layers it applies to
- **Tier** — HARD CONSTRAINT | STRONG CONVENTION | STYLE PREFERENCE
- **Confidence** — Observation | Pattern | Convention | Architectural Rule | Core DNA
  (per operations/confidence-model.md — kept separate from Tier; confidence is
  how sure we are the rule is real, tier is how strictly it's enforced)
- **Evidence** — finding IDs this rule derives from
- **Counterexamples checked** — result of the mandatory pre-ratification
  search for existing violations (see ADR-0003 amendment to Phase 2). Never
  mark a rule Hard Constraint without completing this field.
- **Status** — PROPOSED | RATIFIED | AMENDED | DEPRECATED

---

## Rules

### R-001

- **Statement:** TBD
- **Rationale:** TBD
- **Scope:** TBD
- **Tier:** TBD
- **Confidence:** TBD
- **Evidence:** TBD
- **Counterexamples checked:** Not yet searched. Do not ratify until this is
  populated.
- **Status:** PROPOSED

*(duplicate this block per rule; do not renumber existing rules when adding
new ones — append only, mark old ones DEPRECATED rather than deleting)*

---

## Anomalies pending ruling

Anomalies from Phase 1.5 (F-ANOM-*) that have not yet been resolved into a
rule. Each needs a PROPOSED ruling (which pattern is canonical, and whether
existing violations are grandfathered or flagged for migration) before it can
become a rule above.

| Finding ID | Description | Proposed ruling | Ratified? |
|---|---|---|---|
| | | | |

---

## Rule change log

| Date | Rule ID | Change | Reason |
|---|---|---|---|
| | | | |

## Owner

Named owner for Phase 5 amendments: TBD. Without a named owner, this document
either calcifies (blocks legitimate change) or gets silently ignored (drift
resumes) — do not leave this blank once real rules exist.