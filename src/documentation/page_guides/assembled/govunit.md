# Governmental Unit

Represents an organizational unit through which Fommes authority, responsibilities and work are
structured.

Only create one once an authorized parent governance unit has established it through the required
decision or mandate — the new organizational unit needs its own governance space and records. Use
[**Domain**](domain.md) instead if you merely need to organize governance records by subject rather than create a
new unit; don't create a Governmental Unit without valid authority to establish it. See also
[**Mandate**](mandate.md).

## Content

### Code
A stable identifier used in decision references (e.g. MANAS, BOARD, DOC). Required. Keep this fixed
even if the unit's title changes later — it must be unique among Governmental Units in the same
locale; saving a duplicate is rejected.

### Legal ref
The Delegation (Mandate) record that establishes this Governmental Unit. **Required for every
non-root unit** — any Governmental Unit created beneath another Governmental Unit must reference the
Mandate that created it, and saving without one is rejected. Root/constitutional bodies (with no
Governmental Unit ancestor) are exempt from this requirement.

### Is active
Indicates whether the unit is currently active. Its help text states this is normally unchecked
automatically when the Mandate that created the unit is revoked — treat manual changes here as an
exception rather than routine editing.

### Deactivated by
Records which Mandate's revocation deactivated this unit, if applicable. Same caveat as Is active:
normally set automatically, not a routine manual field.

### Intro
Optional introductory content.

### Body
See [**Body — pillar-style composition**](../shared/pillar-body.md) (shared) for the available components.

### Draft
See [**Draft**](../shared/draft.md) (shared).

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

## Page location
A Governmental Unit can be created under a [**Governance Unit Index**](govunit-index.md) or another **Governmental
Unit** (units can nest).

It can contain: Domain, Section Content, Section Index, and other Governmental Units.
