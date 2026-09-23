# Initiative

Records a concrete piece of work undertaken toward achieving or maintaining the state defined by its
parent Specification.

Use [**Specification**](specification.md) instead when defining the desired target state rather than the work toward it.
Use [**Project**](project.md) instead when you merely need a public-facing presentation of a project rather than a
governance work record.

## Content

### Summary
Required, short (up to 300 characters).

### Body
Optional free text.

### Status
Draft / Proposed / Adopted / On hold / Superseded / Completed / **Active** (Initiative adds this
status on top of the set Specification uses). Defaults to Proposed.

### Priority
Critical / High / Normal / Later. Defaults to Normal.

### Sequence
Optional number, for ordering initiatives relative to each other.

### Dependencies
Other Initiatives this one depends on. Optional, multiple allowed. This is one-directional — marking
A as depending on B does not automatically mark B as depending on A.

### Legal refs
Decision(s) associated with this Initiative. Optional, multiple allowed.

### Status ref
Optional. The Decision responsible for the current status, if any.

### Supersedes
Optional. An earlier Initiative this one replaces.

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

## Page location
An Initiative can be created under a [**Specification**](specification.md) only. It cannot contain child pages.
