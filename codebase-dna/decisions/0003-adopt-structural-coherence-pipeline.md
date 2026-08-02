# ADR-0003 — Adopt the Structural Coherence Pipeline (supersedes ADR-0002)

## Status
Accepted

## Context
ADR-0002 adopted a six-stage discovery model (Preparation, Inventory, Structural
Reconstruction, Behavioral Reconstruction, Pattern Extraction, DNA Extraction,
Validation). While executing WP-001a, a real gap surfaced: the six-stage model
answers "what exists" well, but has no mechanism for producing audience-specific,
plain-language answers to "what is this system" — that answer only emerged when
a human supplied the missing framing (audience + question) after the fact,
rather than the methodology producing it on its own.

A separate methodology, the Structural Coherence Pipeline (SCP), was developed
to close this gap. SCP restructures the work into five phases — Extract, Codify,
Render, Enforce, Evolve — built around two ideas the six-stage model lacked:

1. An explicit **Audience Declaration** (Phase 0) that forces "who is this
   document for" to be decided before any writing happens, rather than
   discovered through follow-up questions.
2. Stable **Finding IDs and Rule IDs** with a claim-to-finding mapping file,
   giving every rendered document a real, checkable traceability chain back
   to evidence — and a mechanism (Phase 5, staleness propagation) for knowing
   exactly which rendered documents go stale when a finding changes.

## Decision
Adopt the Structural Coherence Pipeline as the project's methodology, replacing
the six-stage model from ADR-0002. Running two methodologies in parallel risks
exactly the kind of drift this project exists to prevent, so this is a
replacement, not an addition.

Folder remapping:

| Existing folder | New role under SCP |
|---|---|
| `governance/` | Phase 0 (Inputs) — add `audience-declaration.md` |
| `discovery/` | Phase 1 (Extract) output — findings carry stable IDs (F-INV-*, F-TRACE-*, F-CONV-*, F-DEC-*, F-ANOM-*) |
| `synthesis/` | Phase 2 (Codify) output — `codebase-dna.md` and `architecture-rules.md` merge into one versioned `constitution.md` |
| `render/` (new) | Phase 3 (Render) output — one document per declared audience, each citing the constitution version it was projected from |
| `enforce/` (new) | Phase 4 (Enforce) output — pass/fail logs per rule ID, PR review checklist |
| `decisions/` + `state/` | Phase 5 (Evolve) — amendments logged as ADRs; staleness tracked in `state/` |

Existing Work Packages (WP-001a–d) are retained, not redone. They map onto
Phase 1 sub-steps as follows: WP-001a (modules) and WP-001d (infra) feed
Structural Inventory (1.1); WP-001c (config) partially feeds Entry Doors &
Runtime Traces (1.2); WP-001b (dependencies) feeds Structural Inventory and
Convention Mining (1.3) context. They should be retroactively labeled with
F-INV-* style IDs when the Constitution is first built, but their findings
are not discarded.

One amendment to SCP as received: Phase 2 (Codify) must include an explicit
counterexample-search step before any rule is assigned Hard Constraint tier —
actively searching the existing codebase for violations, not only resolving
anomalies already flagged in Phase 1.5. This preserves the Validation
discipline from the superseded six-stage model (its Stage 6), which SCP's
Phase 4 (Enforce) only applies to *new* code going forward, leaving existing
violations unchecked at the point a rule is first ratified.

## Rationale
- SCP's phase boundaries (Extract / Codify / Render) enforce the same
  facts-before-conclusions discipline as the original Discovery/Synthesis
  split, but add a machine-checkable traceability layer (finding IDs, mapping
  file) that the original design only had as a stated principle, not a
  mechanism.
- The Audience Declaration step directly closes the gap identified during
  WP-001a execution: the methodology now produces "what is this system"
  answers by design, for each declared reader, rather than requiring a human
  to supply that framing after the fact.
- Confidence (Observation → Pattern → Convention → Architectural Rule → DNA)
  and Tier (Hard Constraint / Strong Convention / Style Preference) are kept
  as two separate axes, not merged — confidence measures how sure we are a
  rule is real; tier measures how strictly it should be enforced. A rule can
  score high on one axis and low on the other.

## Consequences
- `state/work-packages/` gains new packages under Phase 1 sub-steps (entry
  doors & runtime traces, convention mining, decision archaeology, anomaly
  flagging) that did not exist under the six-stage model.
- `operations/analysis-playbook.md` must be rewritten to describe the five
  phases and three reusable prompts (Extract / Codify / Render) in place of
  the six stages and seven rules.
- `operations/context-management.md`'s context budget (~50 files/pass) needs
  explicit reconciliation against SCP's convention-mining guidance (15–20
  files per module type), since a repo with several module types can exceed
  the budget within a single Phase 1 sub-step if not scoped per sub-step.
- `synthesis/codebase-dna.md` and `synthesis/architecture-rules.md` are
  deprecated in favor of a single `synthesis/constitution.md`. Do not delete
  the deprecated files; mark them superseded and point to the new file, so
  the decision trail stays intact.

## Alternatives considered
- Keep the six-stage model and bolt on an audience-declaration step: rejected
  — this treats the symptom without the traceability mechanism (finding IDs,
  mapping file) that makes staleness propagation possible.
- Run both methodologies in parallel, treating SCP as supplementary: rejected
  — two overlapping methodologies operating on the same repository is the
  exact failure mode ("drift") the project exists to prevent.