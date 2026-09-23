# Policy

Records a standing normative rule or principle that governs Fommes, within the policy tier and
authority applicable to it.

Use [**Decision**](decision.md) instead when the act is a one-time decision rather than a standing norm, or when
explaining/applying an existing policy through a guideline or procedure. Use [**Mandate**](mandate.md) instead when
granting authority or making an appointment.

**Policy does not follow the standard page template.** It has seven tabs, not three — walk through
them in this order: Content, Classification, Relationships, Enforcement, Governance, SEO, Settings.

## Content

### Display order
Gap-based (10, 20, 30…) — determines this Policy's citation number among its siblings (e.g. the "4"
in "1.2.4"). Independent of its position in the page tree/explorer.

### Normative Level (tier)
**0 — Constitutive** (highest authority), **1 — Principle**, or **2 — Rule**. Defaults to 2. This
choice has a real consequence — see Relationships, below.

### Content
The rule itself — what it states.

### Why (Rationale)
What purpose this rule serves.

### How (Application)
What this looks like in practice.

### Examples
Illustrative example entries. (Internal field composition is Block Guide territory, not covered
here.)

### Footnotes
An inline footnotes list. (Shared footnotes concept is still a stub — see `footnotes.md`.)

### Draft Notes
See [**Draft**](../shared/draft.md) (shared) — same field, relabeled "Draft Notes" here.

## Classification

### Topic tags
A freeform tag list, distinct from both **Topics** (the page relation used elsewhere) and
**Categories** (the snippet-chooser inline used on Author/Article) — Policy has its own separate
tagging mechanism under this name. Don't conflate the three.

### Bindingness
**Must**, **Should**, or **May** — how strictly this is enforced. Defaults to Must.

### Applies to
Which content types this rule governs (Article, Comment, Image, Title, Bio, Monetized Post, or All).
Distinct from Audience scope, below — this is about *what*, not *who*.

### Audience scope
Which user groups this rule applies to (All Users, Verified Authors, Editors, Moderators). Distinct
from Applies to, above — this is about *who*, not *what*.

### Jurisdiction
Geographic or organizational scope, if this rule is limited to one region or sub-community. Defaults
to "global" — leave as default unless there's a genuine regional/organizational limitation.

## Relationships

### Legal ref
The norm(s) this Policy derives its authority from (other Policy pages). **Required for Tier‑1
Principles once published** — saving a live Tier‑1 Policy without one is rejected. Not enforced for
Tier‑0 or Tier‑2.

### Cross links
Links to related pages or policies. (Internal field composition is Block Guide territory.)

### Enforcement ref
The default sanction level (from the shared Sanction Rung list) if this rule is violated. Optional.

## Enforcement

### Severity weight
A relative severity score, used for scoring/prioritization where applicable. Optional.

### First offense action / Repeat offense action
Sanctions (from the shared Sanction Rung list) applied on a first confirmed violation and on repeat
violations, respectively. Both optional.

### Appealable
Whether a sanction issued under this rule can be appealed by the sanctioned user. Defaults to
enabled, reflecting a general presumption of appeal rights.

### Auto detectable
Whether violations of this rule are the kind an automated system could flag on its own, as opposed
to requiring human review. Only meaningful once/if automated moderation tooling exists — this field
is forward-looking, not describing something currently in effect.

## Governance

### Superseded by
Optional. If this Policy has been replaced, the Policy that replaces it. Setting this automatically
marks this Policy's status as Superseded on save (see the status note below).

### Review cycle
**Annual**, **On Trigger**, or **None**. Defaults to None.

### Next review date
Optional.

### Public comment period
Records a public comment period for this Policy. (Internal field composition is Block Guide
territory.)

### Changelog
An inline, ordered list of change entries. Each entry has **Version** (a number) and **Change
reason** (free text) as the only administrator-facing fields — the entry's date and editor are
recorded automatically and are not part of this form.

Note: **Status** (Draft / Published / Superseded) exists on the model but is **not an editable field
on this form** — it's derived automatically from Superseded by and the page's live state on save,
the same pattern as Decision's status field.

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared). Policy has no additional Settings-tab fields beyond the
standard set.

## Page location
A Policy can be created under a [**Policy Index**](policy-index.md) or a [**Domain**](domain.md). It cannot contain child pages.
