# Documentation Decision Log

This file is the canonical decision log for the Fommes documentation system.

It records decisions about documentation architecture, source ownership,
automation, maintenance and the relationship between documentation components.

Backend and system-wide architectural decisions remain in the central project
decision log. This file records documentation-specific decisions only.

---

## DOC-001 — Separate documentation sources of truth

**Status:** Adopted

The documentation system distinguishes three authoritative sources:

1. Official Wagtail documentation owns generic Wagtail administration
   behaviour.
2. The Fommes backend owns current technical truth about objects, fields,
   relationships, constraints and available editing structures.
3. Human-maintained Fommes documentation owns semantic meaning, intended use
   and administrative conventions.

The final Administrator Guide may combine information from these sources for
the reader, but the underlying sources of truth must remain separate.

Documentation automation must not create an unnecessary competing model of the
backend.

---

## DOC-002 — Administrator Guide component architecture

**Status:** Adopted

The Administrator Guide is composed from distinct documentation components:

1. Using the Fommes administration.
2. Choosing what to create / Page Catalog.
3. Page / Object Guides.
4. Reusable Block Guide.
5. Technical Reference.

Shared concepts may be documented once and referenced by several components.

Each component has a different responsibility and should not duplicate
information owned by another component.

---

## DOC-003 — Page Catalog ownership model

**Status:** Adopted

The Page Catalog combines backend-derived structural facts with human-authored
semantic guidance.

Backend automation may detect changes to hierarchy, creatability, count
limits, StreamField structure and page-target relationships.

Human semantic fields such as purpose, when to choose an object and when not
to choose it remain human-controlled.

Backend changes may create a review obligation but must not automatically
rewrite semantic guidance.

A newly discovered administratively relevant Page must have a catalog entry
or an explicit administrative exclusion.

---

## DOC-004 — Stable backend state before documentation rendering

**Status:** Adopted

Backend documentation automation should first produce normalized,
machine-readable state.

Reader-facing documentation should then be rendered or assembled from that
state.

Django/Wagtail introspection should therefore not directly generate the final
Administrator Guide.

This preserves a stable boundary between technical extraction and
documentation presentation.

---

## DOC-005 — Wagtail operational guide is a maintained adaptation

**Status:** Adopted

Generic administrator operations inherited from Wagtail are maintained under:

    documentation/wagtail/

Fommes does not reproduce the complete Wagtail documentation.

Only relevant official Wagtail Editor Guide sources are selected. Fommes
maintains compact adaptations appropriate to its administration interface.

The adaptations explain generic operation of the interface. They do not own
Fommes-specific decisions about which object to create or what a Fommes object
means.

---

## DOC-006 — Explicit Wagtail source mapping

**Status:** Adopted

Every maintained Fommes Wagtail guide unit declares which selected upstream
Wagtail unit or units it depends on.

The mapping is maintained in:

    documentation/wagtail/adapted/manifest.yaml

One upstream unit may support several Fommes guide units.

This mapping allows an upstream change to identify precisely which Fommes
adaptations require review.

---

## DOC-007 — Wagtail upstream review lifecycle

**Status:** Adopted

Selected official Wagtail sources are hashed against an explicitly reviewed
baseline.

The maintenance lifecycle is:

    official Wagtail source
        → selected source
        → reviewed hash
        → upstream change detection
        → affected Fommes guide units
        → human review
        → explicit rebaseline

Detection of an upstream change must not silently update the reviewed
baseline.

Rebaselining is an explicit operation performed after review.

The routine documentation check is:

    python3 src/documentation/wagtail/check.py

---

## DOC-008 — Deferred and unverified Wagtail functionality

**Status:** Adopted

Functionality that is version-dependent, configuration-dependent, deferred or
not yet verified in Fommes must not be presented as established Fommes
behaviour.

Such items are tracked in:

    documentation/wagtail/adapted/review-register.yaml

Where appropriate, documentation should omit the feature or mark it for
verification rather than infer behaviour from generic Wagtail documentation.

---

## DOC-009 — Extraction depth is not documentation depth

**Status:** Adopted

Technical extraction may be exhaustive.

Reader-facing administrator documentation should be selective and
non-repetitive.

Generic concepts such as navigation, publishing, image selection, rich text
or reusable block operation should be explained once and referenced where
needed.

Page-specific guides should concentrate on what is distinctive about the
particular page or object.

---

## DOC-010 — Page / Object Guides assemble existing truths

**Status:** Adopted

A Page / Object Guide answers:

    Once I have chosen this page or object type, what does this editing surface
    offer me and what do I need to know to use it correctly?

The guide should primarily assemble information already owned elsewhere:

- purpose from the Page Catalog;
- hierarchy and relationships from backend-derived state;
- fields and editing-surface facts from the backend;
- available blocks from backend extraction;
- generic interface operation from the Wagtail guide;
- reusable block meaning from the Block Guide.

A Page / Object Guide must not become another independent source of technical
or semantic truth.

SectionLandingPage is the initial test case for defining this documentation
unit.

---

## DOC-011 — Documentation-specific decision log

**Status:** Adopted

Documentation architecture and maintenance decisions are recorded in this
file:

    src/documentation/decisions.md

The central project/backend decision log remains the authority for broader
system architecture.

The central decision log should record the establishment of this
documentation-specific decision log and point to it, rather than duplicate
the detailed documentation decisions.

Documentation tooling may use this file as decision context where appropriate.


### DOC-012 — Page Guides derive the administrator-facing editing surface from the backend

**Date:** 2026-09-23
**Status:** Active
**Related:** DOC-001, DOC-002, DOC-003, DOC-004, DOC-005, DOC-009, DOC-010; D-055

#### Decision

The Page Guide is the third component of the Administrator Guide.

It begins after an administrator has already chosen which Page type to create and answers:

> I am now facing this Page's create/edit interface. What does this editing surface contain, and what do I need to know to complete it correctly?

Page Guides are assembled from existing documentation sources rather than becoming a new independent source of technical or semantic truth.

#### Source ownership

The Page Guide combines:

1. **Page Catalog** — owns the Page's purpose, selection guidance, creation context, structural relationships and other facts already represented by the Page Catalog.
2. **Page Guide backend state** — owns the normalized representation of the actual administrator-facing editing surface.
3. **Wagtail operational guide** — owns generic instructions for operating Wagtail controls and workflows.
4. **Block Guide** — owns the meaning and use of reusable StreamField blocks.
5. **Human documentation layer** — may later explain exceptional Page-specific behaviour that cannot be reliably derived from backend introspection.

Facts owned by another component must be referenced or joined rather than independently maintained in the Page Guide state.

#### Backend representation

The machine-derived Page Guide state is maintained under:

`src/documentation/page_guides/`

The backend state is derived from the resolved Wagtail editing interface, principally the Page's resolved edit handler and admin form, rather than from a simple enumeration of Django model fields.

It records administrator-facing facts including:

* tabs and panel hierarchy;
* field order and grouping;
* panel/control classes;
* form-derived labels, required state, help text, choices and widgets;
* editable relationships and cardinality;
* ordered top-level StreamField blocks;
* StreamField picker groups and explicit composition constraints;
* InlinePanels and the administrator-facing fields of their child forms;
* explicit permission conditions where introspectable;
* detectable custom validation or runtime-behaviour hooks without interpreting their Python implementation.

Unknown or custom panel classes must remain representable without breaking extraction.

#### Inline content

InlinePanel child fields are part of the Page editing surface and therefore belong to the Page Guide technical contract.

Their administrator-facing controls are extracted recursively through the inline editing configuration.

This does not extend to recursively documenting StreamField block internals. Reusable block structure and semantics remain the responsibility of the Block Guide.

#### Boundaries

The extractor must not interpret arbitrary Python behaviour in:

* `clean()`;
* `save()`;
* form `__init__`;
* signals;
* JavaScript;
* other application code.

Where such custom behaviour can be reliably detected, the backend state records its presence and responsible class/hook. Its meaning is documented separately where necessary.

Help text is retained as backend-provided administrator-facing text but is not automatically converted into additional structured behavioural claims.

Generic Wagtail behaviour — including publishing controls, dialogs, side panels, chooser operation, slug generation and similar interface mechanics — remains owned by the Wagtail operational guide.

Translation-specific editing behaviour is outside the Page Guide contract unless explicitly incorporated later.

#### Population

The Page Catalog is authoritative for which Page models are administratively relevant.

Page Guide extraction derives its population from the Page Catalog rather than maintaining a separate hard-coded model list.

At stabilization, the resolved population is **22 administratively relevant Page types**, all of which are represented. There are no Page Guide-specific exclusions.

#### Validation

The Page Guide extraction must account for the actual administrator-facing editing surface.

Tests verify that:

* admin-form fields are represented in the panel tree or explicitly accounted for outside it;
* controls are not silently omitted or duplicated;
* InlinePanel child fields are represented;
* StreamField composition corresponds to the backend definition;
* Page Catalog-owned facts are referenced rather than duplicated;
* generated state is deterministic and can be checked for staleness.

The stabilized implementation passed the complete documentation test suite and its generated state check.

#### Presentation principle

The backend state is not itself the Administrator Guide.

Extraction may be exhaustive, while the reader-facing Page Guide remains selective.

Shared editing structures should eventually be documented once where appropriate rather than repeated mechanically on every Page Guide. Such deduplication is an assembly concern and is not encoded through documentation-specific fingerprints in the backend state.

#### Consequence

The backend extraction contract for Administrator Guide Item 3 is considered stable.

Further Item 3 work should focus on assembling these sources into concise administrator-facing Page Guides rather than extending backend introspection unless a concrete missing editing-surface fact is discovered.

---

### DOC-013 — One Page Guide pipeline: generated facts, human meaning

**Status:** Adopted

Page Guides are produced by a single tool, `manage.py render_page_guides`, which
writes `page_guides/assembled/` (read by the guide app) and `pages.json`.

- Facts — tabs, fields, required/optional, choices, defaults, blocks and limits,
  inline lists, page location — come from `page_guides/backend-state.json` and
  the Page Catalog, on every run.
- Human meaning lives in `page_guides/guidance/`: one YAML file per page type
  (including its guide sidebar section, `tier`) and shared Markdown texts. Every
  field, inline list, tab and reference in it is validated against the backend.
- Behaviour the backend cannot express (custom validation, automatic values)
  stays human text, per DOC-010.

The earlier hand-written guides and `assemble_page_guides.py` are retired.
`render_page_guides --check` runs in CI.

---

### DOC-014 — One navigation file and one build command for the Administrator Guide

**Status:** Adopted

The guide's structure lives in `src/documentation/navigation.yaml`: four sections
(Getting started, How-to guides, What to create, Concepts), each with a short
introduction shown when its title is clicked, and the entries it contains.
Sidebar, breadcrumbs, previous/next links and landing cards are derived from it;
nothing about the structure is typed into `admin_views.py` any more.

`manage.py build_admin_guide` runs every step in order and stops at the first
failure: Page Catalog, Page Guide facts, Page Guides, Wagtail-basics consistency,
navigation. Its `--check` mode is the single documentation step in CI. The
navigation check requires every page guide and every Wagtail-basics unit to be
listed. The Wagtail upstream comparison (network) stays a separate, manual check:
`python3 documentation/wagtail/check.py`.

## DOC-015 — Generated guide screenshots: scenes, shots, references by name

- **Date**: 2026-10-14
- **Status**: Accepted (phase 1: machinery + 3 draft shots)

**Decision**: Guide pictures are generated from `screens/shots.yaml`, not taken by hand.
- *Scenes* describe demo content, built by `seed_guide_scenes` beneath a guide member's own
  member page on the local site (refuses to run without DEBUG). Repeated content is made by
  copying one page and changing only title/date (`copy_of`).
- *Shots* describe one picture each: account, scene, admin screen, steps, crop, highlight, alt.
- `capture.py` (Playwright, WSL, outside Docker) seeds each scene, logs in, uses a fixed window
  (1440x900, 100% zoom), rings highlighted elements, shows the local address as fommes.org, and
  writes `static/documentation/screens/<id>.png`.
- Guides refer to pictures by name: `![Alt](shot:<id>)`. Replacing a picture never changes a guide.
- PNGs are committed and deploy as static files (WhiteNoise); no S3 upload. `wagtail-image:<id>`
  remains for hand-made images in the Documentation collection.
- `build_admin_guide --check` step "Screenshots": unknown references, used shots without a picture,
  finished shots no guide uses, and stray PNGs fail; draft shots are reported only.

**Why**: screenshots stay consistent (size, zoom, crop) and are regenerated in one command when
the admin changes; local pictures in the Wagtail image library would not reach production.

---

## DOC-016 — Getting started stories with generated screenshots

- **Date**: 2026-10-16
- **Status**: ✅ Working locally: 5 stories + "Where to next", 38 generated pictures, `build_admin_guide --check` passes
- **Extends**: the generated-screenshots decision (screens/shots.yaml, seed_guide_scenes, capture.py)

**Decision**
- Stories live in `src/documentation/getting_started/<slug>.md` and appear in `navigation.yaml` as `story:<slug>`, under Getting started → "Your first site, step by step". The build fails if a story file is missing from the navigation. Stories link to page guides as `<slug>.md` and to sections by relative address.
- Every picture rebuilds exactly the state it shows: 12 scenes in story order (`home-new` … `brand`), each `extends` the earlier ones. A scene can save the member page as a draft only (`publish: false`), copy a page changing only listed fields (`copy_of`), and use images already in the library (`existing: <title>`).
- Pictures are taken the way a person works: `sign_in`, `click`, `click_if` (only when present), `type` (rich text; the field is left so the editor stores it), `select`, `hover`, `wait_for`; plus `hide`, `crop` and the orange ring.
- Demo member: account `maya` (Maya Laurent), members-only, created like a real sign-up (member page, Members group and own-page permissions come from the sign-up handler). Demo people have clearly female names.
- Live-site pictures use `http://localhost:8081` (nginx in front of Next.js); `localhost:3000` is not reachable from WSL.
- Seeding sends no welcome email; a scene that cannot be built marks only its own pictures as failed.

**Behaviour the stories rely on (as confirmed by the user, 2026-10-16)**
- Members-only users land on their homepage after sign-in and have a sidebar **Dashboard** item; members in more than one group land on the dashboard.
- Members-only users see only their own locale's tree; English users see only theirs.
- For members-only users the page chooser (Move) opens on their homepage.
- The members index is titled "Voices" for now; the stories do not name it, and the Move picture works with or without it.

**Local setup lessons (WSL)**
- `unzip` is not installed: use `python3 -m zipfile -e <zip> .`
- `playwright install --with-deps` fails because apt's command-not-found helper crashes (`apt_pkg`); use `playwright install chromium`, then `sudo apt-get install` of the libraries Playwright names.

**Open**
- Gallery cards skip carousel images, and an article's cover image cannot take library images (backend findings, recorded in the central log).
- Story wording is written for members-only accounts.
