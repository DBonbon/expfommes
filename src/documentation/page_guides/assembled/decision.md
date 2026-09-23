# Decision

Records an act or record of a governance unit that is not itself a standing Policy, including
general decisions, minutes, procedures, guidelines and architecture notes.

Use [**Policy**](policy.md) instead when establishing a standing normative rule. Use [**Mandate**](mandate.md) instead when
delegating authority or appointing a person or role.

## Content

### Decision type
**General**, **Minutes**, **Procedure**, **Architecture Note**, or **Guideline**. Defaults to
General. This choice changes which other fields are required — see Explains policy, below.

### Summary
Required, short (up to 300 characters). Shown in listings/search to everyone permitted to read the
record.

### Public notice
Optional. Shown publicly only when the decision is otherwise restricted but its existence may be
disclosed.

### Decision text
The actual content of the decision.

### Source URL / Attachments
Optional supporting link and document attachments.

### Explains policy
The Policy this record explains or applies. **Required when Decision type is Guideline or
Procedure**; not used for General, Minutes, or Architecture Note — saving a Guideline or Procedure
without it is rejected.

### Effective date / Expiry date
Effective date defaults to the decision's (automatic) publish date if left unset. Expiry date is
optional.

### Superseded by / Revoked by
Optional, each pointing to another Decision. Setting either automatically updates this record's
status (see below) on save.

### Status note
Freeform, optional.

Note: **Decision date** and **Status** exist on the model but are **not editable fields on this
form** — both are set automatically (decision date on first publish; status derived from
Superseded by / Revoked by / live state, in that priority order) and don't appear as controls to
fill in.

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

## Page location
A Decision can be created under a [**Domain**](domain.md) only. It cannot contain child pages.
