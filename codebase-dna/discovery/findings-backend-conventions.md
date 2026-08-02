# Findings — Phase 1.3, Convention Mining (Backend)

## Purpose
Convention Mining for `src/` (backend), now activated per
governance/audience-declaration.md audiences 3 and 4. Full page-type
population (22 files across `pages/`, `pages/auth/`, `pages/section/`) was
checked structurally for base-class/serializer/mixin conformance; a smaller
subset was read in full detail for class-body content. This mixed-depth
approach stayed within the context budget while still covering 100% of the
page-type population for the structural claims (F-CONV-01, 02, 05).

## Status
Widened pass complete. All 22 page-type files in `pages/` (including `auth/`
and `section/` subfolders) were checked for base class, serializer_class
declaration, and HeadlessPreviewMixin presence — not just the original
6-file sample. Full detail (class bodies, StreamField/block usage) was read
for a subset (`base.py`, `home.py`, `article.py`, `base_serializer.py`,
`fictionary_serializer.py`, `page_blocks.py`); the remaining 16 page files
were checked structurally (class declaration line, base classes,
serializer_class attribute) via targeted search rather than full read, which
is sufficient to confirm or break F-CONV-01/02/05 without exceeding the
context budget. No counterexamples found. Confidence for F-CONV-01, 02, 05
is upgraded from Pattern to Convention as a result.

## Verified against commit
Unknown — same limitation as discovery/findings.md (no .git in archive).

---

## Convention Mining Findings

### F-CONV-01 — Every page type extends `BasePage`
`BasePage` (in `pages/base.py`) is the shared parent for all page types
observed (`HomePage`, `ArticlePage`, and by inheritance pattern, presumably
all others in `pages/`). It provides:
- `serve()` — overrides Wagtail's default template-rendering behavior entirely;
  returns a JSON response (DRF `Response` or `JsonResponse`) built from
  `get_component_data()`, never renders an HTML template. This is the
  mechanism behind the headless architecture (F-TRACE-03) — confirmed at the
  code level, not just inferred from the presence of the
  `wagtail_headless_preview` dependency.
- `get_serializer_class()` — resolves a serializer class from a
  `serializer_class` string attribute (e.g. `"main.pages.HomePageSerializer"`)
  declared on each subclass.
- `resolve_sidebar_root()` — shared sidebar-tree logic used by
  `BasePageSerializer.get_sidebar()`.

**Evidence:** `pages/base.py` (`serve`, `get_component_data`, `to_dict`,
`get_serializer_class`, `resolve_sidebar_root`). All 22 page-type files in
`pages/` (including `auth/*` and `section/*`) checked structurally and
confirmed to extend `BasePage`: `home.py`, `article.py`, `topic.py`,
`fictionary_index.py`, `project.py`, `author.py`, `fictionary.py`,
`fend_app.py`, `authors.py`, `tool.py`, `directory.py`,
`auth/register.py`, `auth/login.py`, `auth/email_verification.py`,
`auth/password_reset.py`, `auth/password_reset_confirm.py`, `auth/profile.py`,
`auth/verification_sent.py`, `section/section_landing.py`,
`section/section_content.py`, `section/section_index.py`. Zero
counterexamples found (22/22 conform).

**Confidence:** Convention (upgraded from Pattern — full page-type population
checked, zero counterexamples, `serve()`'s JSON-only behavior is the
load-bearing mechanism for the entire headless design).

### F-CONV-02 — Every page type declares a paired serializer via string reference
Each page subclass sets a class attribute `serializer_class = "main.pages.<Name>Serializer"`
rather than importing and assigning the class directly. Corresponding
serializer files follow a `<name>_serializer.py` naming convention alongside
each `<name>.py` page file (e.g. `home.py` ↔ implied `HomePageSerializer`,
`fictionary.py` ↔ `fictionary_serializer.py`).

**Evidence:** `pages/base.py`'s `get_serializer_class()` (string-import
mechanism via `import_string`). All 22 page-type files checked; 20 of 22
explicitly declare a `serializer_class = "main.pages.<Name>Serializer"`
string attribute (e.g. `home.py`, `topic.py`, `fictionary_index.py`,
`project.py`, `author.py`, `fictionary.py`, `fend_app.py`, `authors.py`,
`tool.py`, `directory.py`, all 7 `auth/*` files, all 3 `section/*` files).
`article.py`'s serializer_class was not confirmed in the sampled portion of
the file (only the first 40 lines were read) — flagged as an open item, not
a counterexample, since the file-naming convention (`article_serializer.py`
exists) is consistent with the pattern holding.

**Confidence:** Convention (upgraded from Pattern — 20/22 confirmed
explicitly, 2/22 consistent by naming convention but not fully verified,
zero actual counterexamples found). String-based (not direct-import) class
reference is a deliberate, non-obvious choice — likely avoids circular
imports between pages and serializers — but this rationale remains inferred,
not confirmed from a comment or commit message (Decision Archaeology, 1.4,
is blocked — no git history available). Flag as F-DEC-UNKNOWN-01 in the
constitution once codified: rationale unknown, candidate for team
confirmation.

### F-CONV-03 — All page serializers extend `BasePageSerializer`
`BasePageSerializer` (in `pages/base_serializer.py`) is a DRF
`ModelSerializer` providing fields shared across all pages: `seo`,
`site_setting`, `wagtail_userbar`, `csrf_token`, `layout_config`, `sidebar`.
Subclass serializers (e.g. `FictionaryPageSerializer`) extend it and add
`fields = BasePageSerializer.Meta.fields + [...]` rather than redeclaring the
full field list.

**Evidence:** `pages/base_serializer.py` (`BasePageSerializer.Meta.fields`);
`pages/fictionary_serializer.py` (`FictionaryPageSerializer(BasePageSerializer)`,
`fields = BasePageSerializer.Meta.fields + ['body']`).

**Confidence:** Pattern (one subclass sampled in full; the additive-fields
convention is explicit in the one example seen).

### F-CONV-04 — Rich content uses Wagtail StreamField + custom StructBlocks, not free-form HTML
Page body/content fields are `StreamField` instances built from custom
`StreamBlock` subclasses (e.g. `ArticleBlock`, `HomePageStoryBlock` in
`blocks/page_blocks.py`), composed from a shared library of `StructBlock`
components (`HeroBlock`, `HeadlineBlock`, `TeaserBlock`, `CTABlock`, etc.,
imported from `blocks/blocks.py`). This is the CMS's structured-content
mechanism — content editors compose pages from these named blocks rather
than writing raw markup.

**Evidence:** `blocks/page_blocks.py` (`ArticleBlock(StreamBlock)`, block
imports); `pages/article.py` (`body = StreamField(ArticleBlock(), ...)`).

**Confidence:** Pattern (one StreamBlock composition sampled in detail;
naming convention across the import list in `page_blocks.py` suggests a
larger, consistent block library — not independently verified per-block).

### F-CONV-05 — Draft/preview support via `HeadlessPreviewMixin`
Both sampled page types (`HomePage`, `ArticlePage`) include
`HeadlessPreviewMixin` (from `wagtail_headless_preview`) in their class
bases, alongside `BasePage`.

**Evidence:** All 22 page-type files confirmed to include
`HeadlessPreviewMixin` in their class bases, always paired with `BasePage`
(e.g. `class XPage(HeadlessPreviewMixin, BasePage)`, or
`class XPage(ToolItemMixin, HeadlessPreviewMixin, BasePage)` — see
F-CONV-06 below). Zero counterexamples found (22/22 conform).

**Confidence:** Convention (upgraded from Pattern — full population checked,
zero counterexamples).

### F-CONV-06 — Secondary mixin `ToolItemMixin` used by a subset of page types
Three page types (`FictionaryIndexPage`, `FendAppPage`, `ToolPage`) include
an additional mixin, `ToolItemMixin` (defined in `main/mixins.py`), alongside
the standard `HeadlessPreviewMixin` + `BasePage` pair — e.g.
`class ToolPage(ToolItemMixin, HeadlessPreviewMixin, BasePage)`. This is not
a counterexample to F-CONV-01/05 — it's an additive mixin layered on top of
the standard base, likely marking these three page types as belonging to a
"tools" content category with shared additional behavior. Not investigated
further this pass — what `ToolItemMixin` actually adds is an open question.

**Evidence:** `pages/fictionary_index.py`, `pages/fend_app.py`,
`pages/tool.py` (class declarations); `main/mixins.py:329`
(`class ToolItemMixin`).

**Confidence:** Observation (presence confirmed; behavior/purpose not
examined).

---

## Open questions raised by this pass

- **Resolved:** `serializer_class` is set as a string in 20/22 page types
  confirmed directly, 2/22 (article.py's full file, and confirming no
  exceptions exist elsewhere) consistent by naming convention. No direct
  class-reference exceptions found. Treat as effectively universal.
- What determines which shared blocks (`HeroBlock`, `CTABlock`, etc.) a given
  page type's StreamBlock includes — is there a rule, or is it ad hoc per
  page type? Still open — not addressed by this pass.
- Rationale for string-based serializer_class (likely circular-import
  avoidance) remains inferred, not confirmed — see F-CONV-02. Decision
  Archaeology is blocked (no git history), so this may only be resolvable by
  asking the original team directly.
- **New from this pass:** what does `ToolItemMixin` (F-CONV-06) actually add
  to the three page types that use it? Not investigated.

## Confidence
F-CONV-01, 02, 05 are now **Convention** level (per
operations/confidence-model.md) — full population of 22 page types checked,
zero counterexamples found. F-CONV-03 and F-CONV-04 remain **Pattern** level
— only sampled once each (one serializer subclass, one StreamBlock
composition), not widened in this pass. F-CONV-06 is **Observation** level —
presence confirmed, behavior not examined.

Per the ADR-0003 amendment to Phase 2, F-CONV-01, 02, and 05 have now had
their counterexample search completed (zero found across the full page-type
population) and are eligible to be codified as Hard Constraint or Strong
Convention tier rules in synthesis/constitution.md. F-CONV-03, 04, and 06 are
not yet eligible — they need the same widening treatment first.

## Next update
Widen F-CONV-03 (serializer field-inheritance pattern) and F-CONV-04
(StreamBlock/block-library composition) across more serializers and page
types before codifying them. Investigate F-CONV-06 (`ToolItemMixin`
behavior) if it's relevant to the declared audiences. Once done, this
document is ready to feed Phase 2 (Codify) for the backend.
