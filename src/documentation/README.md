# Fommes Documentation System

This directory contains the machinery and maintained sources used to produce
the Fommes Administrator Guide and related administrative documentation.

The documentation system deliberately separates three kinds of knowledge:

1. **Upstream operational knowledge** — generic Wagtail administration
   behaviour inherited by Fommes.
2. **Backend technical truth** — what Fommes objects, fields, relationships,
   constraints and editing surfaces actually exist.
3. **Fommes semantic guidance** — what Fommes objects mean, when they should
   be used, and the conventions governing their use.

The final Administrator Guide may combine these sources for the reader, but
the underlying sources of truth remain separate.

---

## Documentation components

### 1. Using the Fommes administration

Location:

    documentation/wagtail/

Purpose:

Explain generic administration operations inherited from Wagtail without
duplicating Fommes-specific object semantics.

Examples include navigation, pages, publishing, history, page actions,
images, documents, snippets, users and permissions, and accessibility.

Source of operational truth:

    Official Wagtail Editor Guide

Fommes maintains compact adaptations rather than a complete copy of the
Wagtail documentation.

Routine check:

    python3 src/documentation/wagtail/check.py

The maintenance chain is:

    official Wagtail guide
        → selected sources
        → reviewed source hashes
        → upstream change detection
        → affected Fommes adaptations
        → human review
        → explicit rebaseline

Adapted guide units are stored in:

    documentation/wagtail/adapted/

Their relationship to upstream Wagtail units is declared in:

    documentation/wagtail/adapted/manifest.yaml

Items intentionally deferred, version-dependent, or requiring verification
are recorded in:

    documentation/wagtail/adapted/review-register.yaml

After a genuine upstream change has been reviewed, the affected upstream unit
can be explicitly rebaselined with:

    python3 src/documentation/wagtail/rebaseline.py <unit>

---

### 2. Choosing what to create / Page Catalog

Location:

    documentation/page_catalog/

Purpose:

Explain the conceptual role of each Fommes page type and help an administrator
choose the correct type of object to create.

The backend supplies structural facts. Human-authored catalog entries supply
semantic meaning such as purpose, when to choose the object, and when not to
choose it.

The system detects backend structural changes that may require human review
without automatically rewriting semantic guidance.

Relevant backend changes include page hierarchy, creatability, count limits,
StreamField presence and top-level blocks, and page-target relationships.

The Page Catalog currently covers the relevant Fommes Page models. A newly
discovered relevant Page must receive a catalog entry or an explicit
administrative exclusion.

---

### 3. Page / Object Guides

Status:

    Planned

Purpose:

Answer:

    Once I have chosen this page or object type, what does its editing surface
    offer me and what do I need to know to use it correctly?

These guides should primarily assemble information already owned elsewhere:

- purpose from the Page Catalog;
- hierarchy and relationships from backend-derived state;
- fields and editing-surface facts from the backend;
- available blocks from backend extraction;
- generic control operation from the Wagtail guide;
- block meaning from the Block Guide.

They must not become another independent source of truth.

---

### 4. Reusable Block Guide

Status:

    Planned

Purpose:

Explain reusable Fommes content blocks once, including their semantic role and
appropriate use.

Page/Object Guides should state which blocks are available but should not
duplicate generic block explanations.

---

### 5. Technical Reference

Status:

    Planned / progressively generated

Purpose:

Provide exact machine-derived reference information about the Fommes backend:
page types, fields, relationships, hierarchy, choices, constraints and other
technical facts useful to administrators or maintainers.

This layer should remain distinct from task-oriented administrator guidance.

---

## Source-of-truth rule

Documentation must not create unnecessary competing representations of the
system.

- **Wagtail** owns generic administration behaviour.
- **Fommes backend** owns current technical truth.
- **Fommes documentation/conventions** own intended meaning and use.

Generated data should be derived from its authoritative source. Human semantic
guidance should remain explicitly human-controlled.

---

## Documentation decisions

Cross-cutting documentation architecture decisions are recorded in:

    documentation/decisions.md

This is the common decision log for the documentation system, including the
Wagtail operational guide, Page Catalog, Page/Object Guides, Block Guide and
future documentation components.

Component-specific tooling may read this decision log when decision context is
useful, but the decision log is not a substitute for backend technical truth.

---

## Current implementation state

### Completed

- Page Catalog extraction, normalization and reconciliation machinery.
- Human semantic Page Catalog for current relevant Page models.
- Page Catalog structural-change review workflow.
- Selection and local capture of relevant official Wagtail Editor Guide
  sources.
- Compact Fommes adaptations of current generic Wagtail administration units.
- Wagtail source hashing and upstream change detection.
- Mapping from changed upstream Wagtail units to affected Fommes adaptations.
- Explicit review/rebaseline workflow.
- Combined Wagtail documentation consistency check.

### Next

Define the canonical Page/Object Guide unit and determine which additional
backend facts, if any, must be exposed beyond the existing Page Catalog
backend state.

The first test case should be SectionLandingPage.

---

## Design principle

Extraction may be exhaustive.

Administrator documentation should not be.

Generic concepts and operations should be explained once and referenced where
needed. Page-specific documentation should concentrate on what is distinctive
about that page or object.
