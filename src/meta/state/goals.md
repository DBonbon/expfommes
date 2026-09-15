# Backend Goals — Mature Wagtail Headless CMS/API Standard

> **Purpose**: The fixed target this project is measured against. Referenced from
> `fommes-state.md` and from `decisions.md` entries — not restated in either.
> This file changes rarely, and only by deliberate edit, not by script.
>
> **Sources**: Wagtail's own headless-support documentation (the most specific,
> authoritative source for this stack), the MACH framework (industry-standard
> definition of API-first/headless maturity), and current Django/Next.js
> production practice. Not this project's opinion — cited external standards.

---
great879
## G-01 — The API exposes everything the admin can produce

Every piece of content and every relationship an editor can create in the
Wagtail admin is accessible through the API, fully and consistently. API
coverage is a direct, complete mirror of admin capability.

## G-02 — The backend and frontend are genuinely decoupled

The backend's responsibility ends at structured content and relationships.
Routing, rendering decisions, and layout live entirely in the frontend,
which is free to evolve independently of how the backend models content.

## G-03 — Page routing uses Wagtail's own tree and slug resolution

URLs resolve through Wagtail's native page-tree structure. This keeps
routing automatically in sync with the CMS as pages move, rename, or
reorganize, with no parallel routing map to maintain.

## G-04 — Preview runs on the recognized, purpose-built solution

Draft content is previewed using `wagtail-headless-preview`, Wagtail's own
recommended and widely-adopted package for this exact problem.

## G-05 — Images are delivered through rendition fields

`ImageRenditionField` defines exactly which image sizes/formats a frontend
receives, generated and served safely by the backend, with no signed URLs
or bespoke serving logic for a frontend to implement.

## G-06 — Rich text follows one deliberate, consistently applied convention

A single approach to rich text — rendering to HTML on the backend, or
exposing structured JSON blocks — is chosen explicitly and applied the same
way across every content type that uses it.

## G-07 — Caching follows a named, deliberate strategy

The invalidation model — time-based or event-driven — is a stated design
choice, understood and documented. Where a CDN sits in the path, cache
purging there is an explicit, coordinated step alongside any on-demand
revalidation at the app layer.

## G-08 — Environments achieve parity through shared configuration

Local, staging, and production run the same built image and the same
container definitions, differing only through environment-specific
configuration layered on a common base — never through separately
maintained, independently drifting setups.

## G-09 — The API contract is documented for its consumers

Endpoints are versioned, and response shapes per content type are described
somewhere a frontend developer can read and build against directly, without
needing to read backend source to understand what they'll receive.

## G-10 — Content-operation scripts are idempotent

Scripts that create or modify content in bulk — locally or in production —
can be run repeatedly against the same target and consistently produce a
correct, non-duplicated result.

## G-11 — Documentation stays live and verifiable

Architecture and decision records are updated as the system changes, and
can be checked directly against the running code rather than taken on
faith. (This project already has the mechanism for this — `decisions.md` +
`fommes_state.py` — ahead of most projects at comparable maturity.)

## G-12 — Known platform constraints are designed around deliberately

Wagtail's documented headless constraints — multi-site behavior, form
submissions, password-protected pages — are accounted for directly in how
the system is architected, as known starting conditions rather than
surprises to debug later.