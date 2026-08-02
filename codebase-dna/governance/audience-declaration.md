# Audience Declaration

## Purpose
Per SCP Phase 0.3 (see decisions/0003-adopt-structural-coherence-pipeline.md):
every rendered document in render/ must serve exactly one declared audience
below. No document is rendered for an audience not listed here. If a new
audience is needed later, add it here first — do not render for an
undeclared reader.

## Status
Active. Scoped to the general repository structure only (both src/ and
frontend/ at a high level). Backend-specific and frontend-specific audience
declarations are deferred until each of those projects gets its own SCP pass
— see "Deferred" section below.

---

## Declared audiences (current scope: general structure)

### Audience 1 — New developer, either frontend or backend
- **Who:** A developer joining the project who does not yet know which side
  (backend/src or frontend/frontend) they'll primarily work in, or needs to
  understand how the two sides relate before going deeper into either.
- **Needs answered:** What is this repository, at the system level? What are
  its major parts (backend, frontend, deploy, CI)? How do they talk to each
  other? Where do I go next depending on which side I'm assigned to?
- **Explicitly NOT needed for this audience at this scope:** Deep backend
  module internals (Wagtail block/page/snippet conventions) or deep frontend
  internals (container/component conventions) — those belong to the deferred
  backend-specific and frontend-specific passes.
- **Rendered document:** render/README-general.md (Phase 3, projected from
  Structural Inventory F-INV-* and the operational-topology findings already
  gathered — docker-compose, deploy/, nginx, CI).

### Audience 2 — AI agent adding a new module
- **Who:** An AI coding agent (e.g. Claude Code, or this chat interface used
  the same way) tasked with adding a new module, page, endpoint, or component
  to either side of the repository.
- **Needs answered:** What are the hard constraints it must not violate? What
  is the minimum context needed to act correctly without loading the entire
  Constitution? Which runtime trace(s) does a new module of a given type need
  to touch?
- **Explicitly NOT needed for this audience at this scope:** Full constitution
  text — Phase 4 (Enforce) specifies agents receive only the rule slice scoped
  to their module type, not the whole document.
- **Rendered document:** render/AGENTS-general.md (Phase 3, projected from
  the Constitution's Hard Constraint and Strong Convention tiers, filtered to
  what's true repo-wide rather than side-specific).

---

## Declared audiences (backend-specific, active)

### Audience 3 — New backend developer, day 1
- **Who:** A developer joining specifically to work on `src/` (Django/Wagtail).
- **Needs answered:** How do I add a new page type? What must every page
  extend, and why? How does content get from the CMS to the frontend without
  a template being rendered? What's the pairing convention between a page
  class and its serializer?
- **Rendered document:** render/README-backend.md (Phase 3, projected from
  Convention Mining F-CONV-* findings below).

### Audience 4 — AI agent adding a new backend module (Wagtail page type)
- **Who:** An AI agent tasked with adding a new Wagtail page type to `src/main/`.
- **Needs answered:** The exact structural contract a new page class must
  satisfy (base class, serializer pairing, block usage) to behave consistently
  with existing page types — this becomes Hard Constraint / Strong Convention
  tier rules once Phase 2 (Codify) runs.
- **Rendered document:** render/AGENTS-backend.md (deferred until
  synthesis/constitution.md has ratified backend rules).

## Deferred audiences (not yet declared — future passes)

Frontend-specific audiences remain deferred until a Convention Mining pass is
run against `frontend/`:
- New frontend developer, day 1 (Next.js specifics)
- AI agent adding a new frontend module (container/component type)

Do not render documents for these until they are formally declared here —
this file is the gate, not a forecast.

---

## Constraint this creates on Phase 1 (Extract)

Because both current audiences need the *general/system* level (not deep
module internals), Phase 1's Structural Inventory (1.1) and Entry Doors &
Runtime Traces (1.2) are the priority sub-steps for this pass. Convention
Mining (1.3), which goes deep into module-type-specific patterns, is largely
deferred until the backend-specific and frontend-specific passes — only mine
conventions now if they are true at the whole-repository level (e.g. a
convention that spans how backend and frontend jointly handle something).
