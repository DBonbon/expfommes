# Page Types: Gov branch (RuleIndexPage, DomainPage, RulePage, GovUnitIndexPage, GovUnitPage, DecisionPage)

> **STATUS: DRAFT — not yet binding.** Per project rule 3/6, this only becomes
> a binding convention once confirmed and it stops being editable outside a
> decisions.md entry. Until confirmed, treat everything below as proposed,
> not established.

Source: actual model code for `RulePage`, `DomainPage`, `GovUnitPage`,
`DecisionPage`, confirmed against production. `runs-log.md` 2026-09-02 is
the only executed gov run so far, but production has since moved on: a
`GovUnitIndexPage` ("Governance") exists with Registry (Constitution/Social
Contract/Stewardship Agreement, already populated) and Bodies underneath it
— IDs not yet given to this project, needed before the JSON contract can
resolve `parent_id`s (see open items).

**File path note — resolved.** All six gov page types live under
`src/main/pages/gov/` (`main.pages.gov.*`). The `RulePage` code's original
header comment (`rules/rule.py`) was stale — the file was moved/renamed at
some point and the comment wasn't updated. Confirmed directly, closing out
the `gov`-vs-`rules` ambiguity referenced in `runs-log.md`'s note on
decisions.md D-038.

`DecisionIndexPage` is excluded — confirmed legacy/orphaned, ignore.

---

## GovUnitIndexPage

Pure container. No content fields of its own.

- **Parents**: SectionContentPage, SectionLandingPage
- **Children**: GovUnitPage
- **Constraint**: `max_count=1` — before creating one, check production for an
  existing instance under the target parent. Creation will fail on this if
  skipped.

## GovUnitPage

A governing body/entity. Self-nesting (sub-units).

- **Fields**: `code`, `intro`, `body`, `draft`
- **Parents**: GovUnitIndexPage, GovUnitPage (self-nesting)
- **Children**: DomainPage, SectionContentPage, SectionIndexPage, GovUnitPage
- **`code` uniqueness — confirmed**: `clean()` enforces `code` unique per
  `locale` (excludes self on update). The script can safely treat `code` as
  a lookup key, and must pre-check the batch itself for duplicate `code`s
  before submitting (a same-batch collision won't be caught until each
  page's own `clean()` runs, i.e. late).
- `body` uses PillarBlock (see conventions-block-pillarblock.md), StreamField,
  `default=list`, `blank=True` — an empty body is valid.
- `intro` — RichTextField, optional (`blank=True, null=True`).

## RuleIndexPage

Pure container — the Registry root.

- **Constraint**: `max_count=1`, same caveat as GovUnitIndexPage.
- **Parents**: SectionContentPage, SectionLandingPage
- **Children**: DomainPage, RulePage

## DomainPage

Self-nesting classification node inside the Registry. Either a pure
organizational folder, or a real domain grounded in a Principle-tier RulePage.

- **Fields**: `subtitle`, `is_folder`, `show_in_frontend`, `legal_ref`
- **Parents**: GovUnitPage, RuleIndexPage, DomainPage (self-nesting)
- **Children**: DomainPage, RulePage, DecisionPage
- **`legal_ref` — confirmed**: M2M to `RulePage`, `limit_choices_to={"tier": 1}`
  — must point specifically to Principle-tier RulePages, not any RulePage.
  The script should validate the referenced page's `tier == 1` at resolve
  time, not just that the ref exists.
- **Validation** (`DomainPage.clean()`) — confirmed: `if not self.is_folder
  and self.pk and not self.legal_ref.exists(): raise ValidationError`.
  `legal_ref` required unless `is_folder=True`. Model default for `is_folder`
  is `False` — but per our earlier decision, the JSON contract must still
  require it explicitly on every entry, never rely on the model default or
  infer it.
- **Current production state** (per runs-log 2026-09-02): Constitution,
  Social Contract, Stewardship Agreement are all `is_folder=True`,
  `legal_ref` intentionally empty. This is the standing production truth,
  not an open item.
- **Pending backend change** (noted, not acted on — out of this project's
  scope per rule 1): `is_folder` is planned to move to the page's Settings
  tab and be renamed to something clearer (e.g. "constitution-level"). When
  that ships, the JSON contract's field name will need to be updated to
  match — flag this doc for review at that time.

## RulePage

The norm itself. No children. Source path: `main.pages.gov.rule` — confirmed
(the code's own header comment was stale, see file path note above).

- **Fields**: `display_order`, `tier`, `topic_tags`, `bindingness`,
  `applies_to`, `audience_scope`, `jurisdiction`, `legal_ref`, `cross_links`,
  `enforcement_ref`, `content`, `body_why`, `body_how`, `examples`, `draft`,
  `severity_weight`, `first_offense_action`, `repeat_offense_action`,
  `appealable`, `auto_detectable`, `status`, `superseded_by`,
  `change_reason`, `review_cycle`, `next_review_date`,
  `public_comment_period`, `translated_from`, `default_disclosure_state`
- **Parents**: RuleIndexPage, DomainPage
- **Tier scale (confirmed choices)**: 0 = Constitutive, 1 = Principle,
  2 = Rule, 3 = Rule (Legal Basis), 4 = Guideline/Procedure.

- **Validation (`RulePage.clean()`) — CORRECTION from earlier draft.**
  Actual code:
  ```python
  if self.status != "draft" and self.tier == 1:
      if self.pk and not self.legal_ref.exists():
          raise ValidationError(...)
  ```
  This is narrower than previously assumed. `legal_ref` is required **only**
  when `tier == 1` **and** `status != "draft"` — i.e. only Principles, and
  only once they leave draft status. Tiers 0, 2, 3, 4 have **no** `legal_ref`
  requirement enforced in code at all (earlier draft's "required unless
  tier=0" was wrong — drop that framing entirely).

- **`legal_ref` is now confirmed self-referential M2M** (`ManyToManyField
  "self"`, `symmetrical=False`, `related_name="grounds_norms"`) — a RulePage
  can ground itself in one or more other RulePages, not necessarily
  Principle-tier specifically (no `limit_choices_to` here, unlike
  DomainPage's `legal_ref`).

- **`cross_links`** — StreamField of `CrossLinkBlock` (block shape not yet
  seen — needed before the script can resolve refs inside it; likely a page
  link + label, but unconfirmed, do not assume).

- **`enforcement_ref`, `first_offense_action`, `repeat_offense_action`** —
  these are **not page refs**. They're ForeignKeys to the `SanctionRung`
  snippet model. The import script needs a separate snippet-lookup path for
  these, distinct from page-ref resolution — flag this for the JSON contract
  design (likely a `snippet_ref` or lookup-by-name field, not a page `ref`).

- **`superseded_by`, `translated_from`** — single FK to self (RulePage), not
  M2M — one target only, not a list.

- **`topic_tags`** — taggit tag list, not a page reference at all.

- **`applies_to`, `audience_scope`, `jurisdiction`** — JSONField lists of
  choice strings, each with its own defaults (`["all"]`, `["all_users"]`,
  `["global"]`) — plain data, not refs.

- **`content`/`body_why`/`body_how`** — StreamField, single block type
  `"text"` using `RichTextBlockWithFootnotes` (features: bold, italic, link,
  ul, ol, footnotes). Footnotes **are** available here — different from
  TopicPage's PillarBlock paragraph in that regard, confirm per-run whether
  they're actually used.

- **Relational fields needing ref resolution at import time**: `legal_ref`
  (page ref, RulePage→RulePage), `superseded_by` (page ref, single),
  `translated_from` (page ref, single). `cross_links` needs its block shape
  confirmed first. `enforcement_ref`/`first_offense_action`/
  `repeat_offense_action` need snippet resolution, not page resolution.

## DecisionPage

An institutional act/decision record. Model code now confirmed — but see
**flagged conflict** below before this section can be trusted for import.

- **Fields (confirmed from code)**: `decision_type`, `issuing_body`,
  `decision_date`, `summary`, `public_notice`, `decision_text`, `reasons`,
  `alternatives_considered`, `objections_or_conflicts`, `decision_method`,
  `process_note`, `source_url`, `attachments`, `authority_refs`, `status`,
  `effective_date`, `expiry_date`, `superseded_by`, `revoked_by`,
  `status_note`, `implementation_status`, `implementation_note`,
  `implementation_due_date`, `implementation_completed_date`
- **Parents**: DomainPage only
- **Children**: none
- **`issuing_body`** — required FK to `GovUnitPage` (`on_delete=PROTECT`),
  not optional. Help text: "Determines the reference number prefix."
- **Required, no default** (will fail `full_clean()` if missing):
  `issuing_body`, `decision_date`, `summary` (max_length=300, no `blank=True`),
  `decision_text`, `reasons`, `decision_method` (no default in choices).
- **Validation (`clean()`) — confirmed**:
  - `effective_date` auto-fills from `decision_date` if not set — script
    doesn't need to supply it.
  - `superseded_by` required if `status == "superseded"`.
  - `revoked_by` required if `status == "revoked"`.
- **Relational fields needing ref resolution at import time**:
  `issuing_body` (→ GovUnitPage), `authority_refs` (→ RulePage, M2M),
  `superseded_by`/`revoked_by` (→ DecisionPage, single FK each).
  `attachments` → CustomDocument (M2M) — a document-library ref, not a page
  ref; not yet scoped for this project.

### ⚠️ Flagged conflict — the "Decision 001" JSON sample doesn't match this model

The JSON sample provided (`decision_001_council_activation`) uses field
names — `decided_date`, `matter_decided`, `authority_relied_upon`,
`responsible_issuer`, `scope_and_intended_effect`,
`institution_expected_to_assume`, `content` (as a StreamField) — **none of
which exist on `DecisionPage` as shown above**. The actual model has
`decision_date`, `decision_text`, `authority_refs` (M2M to RulePage, not a
free-text string), `issuing_body` (FK to GovUnitPage, not a free-text
"responsible_issuer" string), and no `content` StreamField at all
(`decision_text` is a plain `RichTextField`).

It also omits several fields the model requires with no default:
`decision_method` and `summary` aren't present anywhere in the sample.

Per rule 5, I'm not going to guess a field-name mapping (e.g. assume
`matter_decided` → `decision_text`) — that's exactly the kind of invented
relation the rule exists to prevent, and getting it wrong here means a
production decision record with silently wrong or missing data. This needs
your call: is the JSON sample from a different/older schema draft, was it
run against a different version of the model, or does `DecisionPage` need a
field-name correction on the code side? Either way, the canonical JSON
contract for DecisionPage should wait until this is resolved.

---

## Cross-type dependency summary (for the import script's topological sort)

A page's dependencies are its `parent_ref`/`parent_id` (tree placement) plus
any of these relational fields it sets:

| Field | On | Points to |
|---|---|---|
| `legal_ref` | DomainPage | RulePage, must be `tier == 1` |
| `legal_ref` | RulePage | RulePage (any tier — no `limit_choices_to`) |
| `cross_links` | RulePage | RulePage — block shape unconfirmed |
| `superseded_by` | RulePage | RulePage, single FK |
| `translated_from` | RulePage | RulePage, single FK |
| `enforcement_ref` / `first_offense_action` / `repeat_offense_action` | RulePage | `SanctionRung` snippet — **not a page ref** |
| `issuing_body` | DecisionPage | GovUnitPage, required, single FK |
| `authority_refs` | DecisionPage | RulePage, M2M |
| `superseded_by` | DecisionPage | DecisionPage, single FK, required if `status="superseded"` |
| `revoked_by` | DecisionPage | DecisionPage, single FK, required if `status="revoked"` |

Every one of these must resolve — to a real production ID or an earlier
`ref` in the same batch — before that page is created. Unresolvable →
flagged, not invented (rule 5).

---

## Current Production References

These IDs were current as of the `dump_gov_pages.py` run on 2026-09-04. Not
permanent configuration — production remains authoritative, re-run the dump
before use if the tree may have changed since.

```
3   — HomePage
551 — Governance (SectionLandingPage, direct child of HomePage)

558 — Registry (RuleIndexPage, parent: 551)
├── 559 — Constitution (DomainPage, is_folder=True)
│    └── 567–578 — 12 RulePages, tier=0, status=draft
│         (Preamble, Supreme Charter, Fommes Council, Initial Composition
│         of the Council, Steering Group, Delegation of Authority,
│         Authority Within Mandate, Spokesperson Office, Member Review,
│         Amendment of the Supreme Charter, Sorelle, Initial Stewardship)
├── 560 — Social Contract (DomainPage, is_folder=True)
│    └── 579–583 — 5 RulePages, tier=0, status=draft
│         (Strategic Aim, Epistemic Basis, Single-Axis Governance
│         Commitment, Universal Non-Exclusion Boundary, Confederate
│         Structure)
└── 561 — Stewardship Agreement (DomainPage, is_folder=True)
     └── 584–600 — 17 RulePages, tier=0, status=draft
          (Status, Parties, Purpose, Appointment, Stewardship
          responsibility, Standard of stewardship, Formation of
          constitutional institutions, Decisions during stewardship,
          Assets and operational capacity, Progressive handover,
          Readiness for handover, Relationship with the Council and
          Steering Group, Accountability, Continuity and succession,
          Review and disagreement, Duration and completion, Amendment)

562 — Bodies and Groups (GovUnitIndexPage, parent: 551)
├── 563 — Fommes Council       (GovUnitPage, code=CL)
├── 564 — Steering Group       (GovUnitPage, code=SG)
│    └── 565 — Spokesperson    (GovUnitPage, code=SPK, parent: 564)
└── 566 — Stewardship          (GovUnitPage, code=STWR)

DecisionPage: 0 (none created yet)
```

All 34 RulePages are still `tier=0, status=draft` — matches the runs-log
open item noting the 5 Social Contract RulePages and the "Continuity and
succession" `[notice period]` placeholder were left unfinished. Nothing
under Registry has moved past draft. `legal_ref` is therefore not yet
enforceable on any RulePage here (the `tier==1 and status!=draft` gate never
fires while everything's tier=0 and draft).

No Principle-tier (`tier=1`) RulePage exists anywhere in production yet —
worth flagging for the Decision 001 `authority_refs`, since those need to
point at specific `tier=0` articles by their real IDs above (e.g.
"Initial Composition of the Council" = 570, "Stewardship responsibility"
= 588), not at anything Principle-tier.

---

## Open items before this can be confirmed as binding

1. **Blocking**: the DecisionPage JSON-sample-vs-model conflict above needs
   your resolution before DecisionPage can go into the JSON contract. Now
   that real RulePage IDs exist (above), `authority_refs` for Decision 001
   can use real IDs directly — 570 and 588 look like the intended targets
   based on the earlier draft's stated authorities ("Initial Composition of
   the Council", "Stewardship responsibility"), but confirm before using
   them, don't take this as decided.
3. `CrossLinkBlock`, `RuleExampleBlock`, `PublicCommentPeriodBlock` — block
   shapes not yet seen. Needed before `cross_links`/`examples`/
   `public_comment_period` can be written into any JSON entry.
4. `SanctionRung` snippet model — not yet reviewed. Needed before
   `enforcement_ref`/`first_offense_action`/`repeat_offense_action` can be
   resolved by the script.
5. `is_folder` rename/relocation — tracked above, not blocking this doc, but
   this doc's DomainPage section will need a follow-up edit once it ships.

Import paths (previously item 5 here) are resolved — see the file path
note at the top of this doc.