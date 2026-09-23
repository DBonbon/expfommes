# Mandate

Records a formal grant of authority, either by delegating authority to establish a governance unit
or by appointing a person or role.

Use [**Decision**](decision.md) instead when recording an ordinary governance decision that doesn't grant or
appoint authority. Use [**Policy**](policy.md) instead when establishing a standing rule. See also
[**Governmental Unit**](govunit.md).

## Content

### Record type
**Delegation** or **Appointment**. Defaults to Delegation. This choice changes which other fields
are required — see below.

### Status
**Active** or **Revoked**. Defaults to Active. Unlike Decision and Policy, this is a plain editable
field here, not automatically derived — set it directly.

### Legal ref
Optional. The Decision authorizing this Delegation.

### Person
Required when Record type is **Appointment**; otherwise unused. Saving an Appointment without a
Person is rejected.

### Role title
Required when Record type is **Appointment**; otherwise unused. Saving an Appointment without a
Role title is rejected.

### Start date / End date
Optional dates.

### Governing policy
Optional. The Policy/Procedure governing this appointment, if any.

Note: unlike most other pages in the population, Mandate has no Body, Topics, or Draft field.

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

## Page location
A Mandate can be created under a [**Governmental Unit**](govunit.md) or a [**Domain**](domain.md). It cannot contain child
pages.
