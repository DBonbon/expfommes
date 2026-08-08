# Project Decisions Log — Fommes / Teki

> **Purpose**: Record architectural and implementation decisions to avoid reinventing the wheel, provide rationale for future contributors, and serve as a reference when evaluating similar future work.
>
> **How to use**: Add this file to the project's shared files so Claude can read and update it at the start of each session.

---

## Index

| ID | Area | Decision | Status |
|----|------|----------|--------|
| D-001 | Architecture | Headless CMS: Wagtail backend + Next.js frontend | ✅ Active |
| D-002 | Infrastructure | Backend runs in Docker (nginx + db + python); frontend runs outside Docker | ✅ Active |
| D-003 | API | All data exposed via REST through `nextjs/api.py` (WagtailAPIRouter) | ✅ Active |
| D-004 | Auth | Custom user model (`customuser.User`) extending Django's AbstractUser | ✅ Active |
| D-005 | Auth | Django Allauth integrated for email-based auth + social (Google) | ✅ Active |
| D-006 | Auth | Email-only login (no username); mandatory email verification | ✅ Active |
| D-007 | Auth | Allauth URLs mounted at `/wt/accounts/`; custom auth API at `/wt/api/auth/` | ✅ Active |
| D-008 | Auth | Allauth default templates used initially; custom templates deferred | ⏳ Pending |
| D-009 | Database | PostGIS (GeoDjango) as the database backend | ✅ Active |
| D-010 | Content | All pages extend `BasePage` from `main/pages/base.py` | ✅ Active |
| D-011 | Content | Each page model has a paired serializer in the same directory | ✅ Active |
| D-012 | Content | Wagtail i18n enabled; 5 languages: en, fr, he, de, jp | ✅ Active |
| D-013 | Blocks | Custom `CustomImageChooserBlock` with full responsive srcset + WebP | ✅ Active |
| D-014 | Blocks | App-specific blocks separated into `blocks_app.py` (FendApp/quiz blocks) | ✅ Active |
| D-015 | Blocks | Page-level StreamBlocks defined in `page_blocks.py` (separate from component blocks) | ✅ Active |
| D-016 | Blocks | CTA blocks enforce mutual exclusivity: page OR URL, not both | ✅ Active |
| D-017 | Media | Static at `/wt/static/`, media at `/wt/media/`, admin at `wt/admin/` | ✅ Active |
| D-018 | Security | CORS, CSRF, and session settings configurable via env vars | ✅ Active |
| D-019 | Workflow | Git flow with GitHub Actions CI/CD | ✅ Active |
| D-020 | Research | Academic umbrella model for unpaid student/researcher collaboration | 🔍 Exploring |
| D-021 | Scripting | Production content scripting via SSH + Django shell (no deploy needed) | ✅ Active |
| D-022 | Scripting | SSH key for Render: `render_ed25519` at `~/.ssh/`; alias `ssh render` configured | ✅ Active |
| D-023 | Content | Page 234 (`website`, slug) is `SectionContentPage`, not `SectionLandingPage` | ✅ Confirmed |
| D-024 | Content | `SectionContentPage` import path: `main.pages.section.section_content` | ✅ Confirmed |
| D-025 | Scripting | Revalidation 500 errors on every publish are a known Next.js cache issue — ignore | ✅ Known |
| D-027 | Content | SectionIndexPage article filtering by author/topic | 🔍 In Progress |
---

## Decisions

---

### D-001 — Headless CMS: Wagtail + Next.js

- **Date**: Project inception
- **Decision**: Use Wagtail as headless CMS (backend) and Next.js as the frontend.
- **Rationale**: Wagtail provides a mature content editing experience and flexible page/block system. Next.js enables SSR/SSG and a modern React frontend. Decoupling allows independent deployment and scaling.

---

### D-002 — Infrastructure Split

- **Date**: Project inception
- **Decision**: Backend (Django/Wagtail) runs inside Docker Compose (nginx + db + python containers). Frontend (Next.js) runs outside Docker, directly on PowerShell.
- **Rationale**: Simplifies local frontend development; avoids Docker overhead for hot-reload. Backend containerised for consistency with production.

---

### D-003 — REST API via nextjs/api.py

- **Date**: Project inception
- **Decision**: All data exposed via REST through `nextjs/api.py` using `WagtailAPIRouter`. All views live in that single file.
- **Rationale**: Centralised API surface. Wagtail's API router handles routing, pagination, and filtering out of the box.

---

### D-004 — Custom User Model

- **Date**: Early project
- **Decision**: Custom user model `customuser.User` extending Django's `AbstractUser`. Lives in `customuser/` with its own `views.py`, `urls.py`, `serializers.py`, `signals.py`.
- **Rationale**: Allows future user profile extension without migration pain. Django best practice to set this at project start.

---

### D-005 — Django Allauth for Auth

- **Date**: 2025-10
- **Decision**: Integrate `django-allauth` for email-based login + Google OAuth.
- **Files modified**: `settings/base.py` (31 lines), `urls.py` (1 line).
- **Rationale**: Mature, battle-tested auth package. Handles email verification, password reset, and social auth in one library.

---

### D-006 — Email-only Login

- **Date**: 2025-10
- **Decision**: `ACCOUNT_AUTHENTICATION_METHOD = 'email'`. No username. Mandatory email verification. Email uniqueness enforced.
- **Rationale**: Simpler UX. Users don't need to remember a username separate from their email.

---

### D-007 — Auth URL Conventions

- **Date**: 2025-10
- **Decision**: Allauth URLs at `/wt/accounts/`. Custom auth API at `/wt/api/auth/`. Login redirect to `/wt/api/auth/google/callback/`.
- **Rationale**: All backend URLs under `/wt/` prefix to avoid clashes with Next.js frontend routes.

---

### D-008 — Allauth Templates Deferred

- **Date**: 2025-10
- **Status**: ⏳ Pending
- **Decision**: Using allauth default templates initially. Custom templates to match site design are a future task.
- **Known issue**: Deprecation warnings for `ACCOUNT_AUTHENTICATION_METHOD` etc. — new format available but not yet migrated.

---

### D-009 — PostGIS Database

- **Date**: Project inception
- **Decision**: `django.contrib.gis.db.backends.postgis` as database engine.
- **Rationale**: Geo-capable from the start. Required for any location-based features. Small overhead vs standard PostgreSQL.

---

### D-010 — BasePage Pattern

- **Date**: Project inception
- **Decision**: All page models extend `BasePage` from `main/pages/base.py`.
- **Rationale**: Centralises common fields (SEO, locale, etc.) and shared panel configuration. Single point of change for all pages.

---

### D-011 — Co-located Serializers

- **Date**: Project inception
- **Decision**: Each page model has a paired serializer in the same directory (e.g. `section_content.py` / `section_content_serializer.py`).
- **Rationale**: Keeps model and its API representation together. Easier to find and maintain.

---

### D-012 — Wagtail i18n

- **Date**: Early project
- **Decision**: `WAGTAIL_I18N_ENABLED = True`. Five languages: `en`, `fr`, `he`, `de`, `jp`.
- **Rationale**: Platform designed for multilingual feminist content. Translation via `wagtail_localize`.

---

### D-013 — CustomImageChooserBlock

- **Date**: Early project
- **Decision**: Custom `CustomImageChooserBlock` that returns full responsive srcset (480, 768, 1024, 1200px), WebP variants, and focal point data via `get_api_representation`.
- **Rationale**: Frontend needs structured image data, not just an ID. Avoids repeated serialisation logic across blocks.

---

### D-014 — App Blocks Separated

- **Date**: Mid project
- **Decision**: FendApp/quiz-specific blocks live in `blocks_app.py`, separate from `blocks.py`.
- **Rationale**: `blocks.py` was growing large. App-specific interactive blocks (QuizBlock, FendAppStreamBlock) have a different lifecycle from content blocks.

---

### D-015 — Page StreamBlocks in page_blocks.py

- **Date**: Mid project
- **Decision**: Page-level StreamBlock definitions (`ArticleBlock`, `PillarBlock`, `HomePageStoryBlock`, `DevPageBlock`, etc.) live in `page_blocks.py`, not in `blocks.py`.
- **Rationale**: `blocks.py` contains reusable component blocks. `page_blocks.py` assembles them into page-specific StreamBlocks. Clear separation of concerns.

---

### D-016 — CTA Mutual Exclusivity

- **Date**: Mid project
- **Decision**: `CTABlock` uses `CTALinkMixin.clean()` to enforce: either `cta_page` OR `cta_url`, never both. Text required if either is set.
- **Rationale**: Prevents broken links. Editor must make an explicit choice.

---

### D-017 — URL Namespace

- **Date**: Project inception
- **Decision**: All backend URLs prefixed with `/wt/`: static at `/wt/static/`, media at `/wt/media/`, admin at `wt/admin/`, API at `/wt/api/`.
- **Rationale**: Clean separation from Next.js frontend routes. All Django traffic identifiable at the proxy level.

---

### D-018 — Env-driven CORS/CSRF/Session Config

- **Date**: During security hardening
- **Decision**: `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS`, `CSRF_COOKIE_SAMESITE`, `SESSION_COOKIE_SAMESITE` all configurable via environment variables.
- **Production guard**: `CSRF_COOKIE_SECURE` and `SESSION_COOKIE_SECURE` forced to `True` when `DEBUG=False`.
- **Rationale**: Local, staging, and production have different origin requirements. Avoids hardcoding domains.

---

### D-019 — Git Flow + GitHub Actions

- **Date**: Project inception
- **Decision**: Git flow branching model; CI/CD via GitHub Actions.
- **Implication**: Feature branches → develop → staging → main/prod. Hotfixes branch from main.

---

### D-020 — Academic Umbrella Model

- **Date**: Ongoing — **Status**: 🔍 Exploring
- **Decision**: Investigating a collaboration model where students/researchers work on Fommes research projects (linguistics, economics, sociology, gender studies, etc.) in exchange for academic credit, not monetary compensation.
- **What Fommes offers**: Research structure, IT infrastructure, guidance/mentorship, publication acknowledgment.
- **Open questions**: Minimum conditions universities require for academic credit; how to formalise the arrangement.

---

### D-021 — Production Content Scripting via SSH + Django Shell

- **Date**: 2026-04-28
- **Decision**: Content creation and page updates on production are done by pasting Python scripts directly into `python manage.py shell` over SSH. No management commands, no deploy cycle needed.
- **How**: `ssh render` → `cd src/src` → `python manage.py shell` → paste script at `>>>` prompt.
- **Rationale**: Avoids deploy delay for content-only changes. Local SSH shell allows large pastes without Render's web shell paste limit.
- **Pattern confirmed working**:
  - Fetch page: `Page.objects.get(id=X).specific`
  - Update: set fields + `save_revision()` + `publish()`
  - Create child: `parent.add_child(instance=page)` + `save_revision()` + `publish()`
  - Slug guard: `Page.objects.filter(slug="x", locale=locale).exists()`

---

### D-022 — SSH Key and Config for Render

- **Date**: 2026-04-28
- **Decision**: SSH key for Render is `~/.ssh/render_ed25519`. Configured in `~/.ssh/config` as alias `render`.
- **Connect command**: `ssh render` (or explicit: `ssh -i ~/.ssh/render_ed25519 srv-d0vnjbgdl3ps73ft30gg@ssh.frankfurt.render.com`)
- **Config entry**:
  ```
  Host render
    HostName ssh.frankfurt.render.com
    User srv-d0vnjbgdl3ps73ft30gg
    IdentityFile ~/.ssh/render_ed25519
    StrictHostKeyChecking no
    UserKnownHostsFile /dev/null
  ```

---

### D-023 — Page 234 is SectionContentPage

- **Date**: 2026-04-28
- **Decision/Finding**: Page id=234, slug=`website`, under main homepage, locale=English is a `SectionContentPage` — not a `SectionLandingPage` as initially assumed.
- **URL**: `http://fommes.onrender.com/en/tools/out-of-the-box/website/`
- **Implication**: Children created under it are also `SectionContentPage`.

---

### D-024 — SectionContentPage Import Path

- **Date**: 2026-04-28
- **Decision/Finding**: Confirmed import path for scripting:
  ```python
  from main.pages.section.section_content import SectionContentPage
  ```
- **How confirmed**: `print(type(p).__module__)` on production shell returned `main.pages.section.section_content`.

---

### D-025 — Revalidation 500s on Publish Are a Known Issue

- **Date**: 2026-04-28
- **Finding**: Every `revision.publish()` call triggers a Next.js revalidation webhook that returns 500. Example:
  ```
  ❌ Revalidation failed for /en/tools/out-of-the-box/website/: 500
  ```
- **Impact**: None on the page save itself — page is correctly saved and published. The 500 is a frontend cache invalidation failure only.
- **Action**: Ignore during scripting sessions. Address as a separate frontend task.

---

*Last updated: 2026-04-28*

### D-026 — Legacy Page Cleanup

- **Date**: 2026-05
- **Status**: ✅ Active
- **Decision**: Removed 32 legacy page models and serializers that had no live instances in the database, along with their factories, tests, and all references across the codebase.

**Pages removed:**
- `AboutPage`, `ArticleIndexPage`, `CategoriesPage`, `ContactPage`
- `DevPage`, `DevIndexPage`
- `KnowledgePage` + full `knowledge_section/` (4 sub-types)
- Full `member_section/` (3 sub-types)
- `PlatformPage`, `ProjectIndexPage`, `ToolIndexPage`, `UtilityPage`

**Also removed:**
- `TaxonomyGroup` / `TaxonomyItem` models and serializers — replaced by `TopicPage`
- `DevPageBlock` renamed to `DevBlock`

**Migrations:** Single migration `0194` generated and applied cleanly.

**Collateral changes:**
- `Category` snippet moved from `categories.py` to `main/snippets/category.py`
- Footer API (`FooterAPIViewSet`) switched from `UtilityPage` to `SectionContentPage`
- `fend_app.py` parent changed from `ToolIndexPage` to `SectionLandingPage`
- `article.py` parent changed from `MemberArticleIndexPage` to `SectionLandingPage` / `SectionContentPage`

**Rationale**: Reduce codebase complexity, remove dead models, eliminate migration noise, and align code with actual content structure in production.

### D-027 — SectionIndexPage Article Filtering by Author/Topic

- **Date**: 2026-06
- **Status**: 🔍 In Progress
- **Thread**: https://claude.ai/chat/4d9fed4d-8f63-4288-86c7-80bd46b6aa83

**What was done:**
- Added `show_author_articles` (BooleanField) and `filter_topics` (ParentalManyToManyField to TopicPage) to `SectionIndexPage`
- Migration ran cleanly
- API correctly exposes both fields: `show_author_articles: false`, `filter_topics: [406]`

**Three filtering modes in `get_children`:**
1. `show_author_articles=True` → walk up tree to nearest `AuthorPage` ancestor, return its descendant articles ✅ works
2. `filter_topics` set → return site-wide articles tagged with those topics ❌ blanks the page
3. Fallback → original tree-walk by `page_type` ✅ works

**Open problem:**
Any access to `obj.filter_topics` inside `get_children` blanks the page. Exact cause not identified. The field is correctly exposed in the API (`filter_topics: [406]`) so the M2M and migration are fine.

**Next to try:**
Access `filter_topics` via a fresh queryset bypassing `obj`:
```python


### D-028 — Async Revalidation to Fix Slow Admin Publish
- **Date**: 2026-06
- **Status**: 🔄 Pending implementation
- **Ref**: https://claude.ai/chat/07a8ffe0-eea4-4ccf-976c-9e8d72f17933

**Problem**: Wagtail admin publish/save is slow on Render (production) but fast locally.

**Root cause (high confidence)**: `main/signals.py` fires synchronous HTTP POST requests to the Next.js revalidation endpoint inside the admin save request cycle. Each call has a 10s timeout; nav-relevant changes trigger one call per locale in addition to the page path call. Locally, `NEXTJS_REVALIDATE_URL` is likely unset, so the function exits early — explaining why the issue doesn't reproduce locally.

**Fix**: Collect all paths to revalidate, then dispatch them in a `daemon=True` background thread (`threading.Thread`). Admin save returns immediately; revalidation runs in the background. No additional dependencies required.

**Files to change**: `src/main/signals.py` only.

**Confidence**: High — the blocking network call pattern is directly visible in the signal handler, and the local-vs-production discrepancy matches exactly.

---

### D-029 — SVG Support via Wagtail Images Library

- **Date**: 2026-06
- **Status**: 🔄 Pending implementation
- **Ref**: https://claude.ai/chat/73721ff7-0a78-47df-a251-bbe59377e3b7

**Decision**: Move SVG asset handling from the Documents library to the Images library.

**Rationale**: Wagtail officially supports SVG in the Images library since v5.0 via `WAGTAILIMAGES_EXTENSIONS`. The `preserve-svg` directive safely skips non-SVG-safe rendition operations. This simplifies the editor experience — one library for all visual assets, with thumbnail previews in the chooser.

**What needs to be done**:

1. **`settings/base.py`** — add `"svg"` to `WAGTAILIMAGES_EXTENSIONS`:
   ```python
   WAGTAILIMAGES_EXTENSIONS = ["gif", "jpg", "jpeg", "png", "webp", "svg"]
   ```

2. **`main/blocks/blocks.py`** — update `CustomImageChooserBlock.get_api_representation` to detect SVG and return a simplified payload (no renditions, no srcset):
   ```python
   if value.filename.endswith('.svg'):
       return {
           "type": "svg",
           "url": value.file.url,
           "title": value.title,
       }
   # else existing rendition logic unchanged
   ```

3. **`main/blocks/blocks.py`** — remove `MediaBlock` entirely. All blocks that were updated to use `MediaBlock` (e.g. `HighlightBlock`) revert to using `CustomImageChooserBlock` directly — which now handles SVG cleanly via the branch above.

4. **`main/blocks/blocks.py`** — review `DiagramBlock`. If it only existed to handle SVG-via-Documents, it can be removed. If it is in active use on any live page, deprecate gracefully.

5. **Any block that has an SVG-specific condition** (e.g. a `diagram` field or SVG check) — audit and simplify now that `CustomImageChooserBlock` handles SVG natively.

6. **Frontend (Next.js)** — update image rendering components to handle the `type: "svg"` response shape: skip `srcset`, render as plain `<img src={url} />`. Ensure no component assumes rendition keys are always present.

**Files to change**:
- `src/teki/settings/base.py`
- `src/main/blocks/blocks.py`
- Frontend image components (Next.js)

**Note**: No migration needed — StreamField block data is JSON. Existing Documents-based SVGs will need to be re-uploaded to the Images library by the editor.

---

### D-030 — Email Forwarding: contact@fommes.org → Gmail

- **Date**: 2026-06-29
- **Status**: ✅ Active
- **Decision**: Replaced Gmail POP3 polling with server-side forwarding rule on privateemail.com.

**Problem**: Inbound emails to `contact@fommes.org` were not arriving in Gmail in real time.
Gmail's POP3 "Check mail from other accounts" feature polls on an irregular schedule (slows down for inactive accounts), causing delays of hours or more for cold inbound mail. Replies to sent mail appeared fine because Gmail fetched on activity.

**Solution**: Created a Filter Rule in privateemail.com (Mail → Filter Rules) that redirects all incoming messages to the personal Gmail address, with no conditions (applies to all messages).

**Settings**:
- Rule name: "forward to gmail"
- Conditions: none (all messages)
- Action: Redirect to → yrfriedman@gmail.com
- POP3 entry in Gmail retained for sending as contact@fommes.org

**Result**: Inbound mail now pushed instantly from Namecheap's server to Gmail on arrival.

---

**D-031 — Page Tree Extraction Utility**

- **Date**: 2026-06-29
- **Status**: ✅ Active
- **Script location on remote**: `~/project/src/scripts/extract_page_tree.py`
- **Script location on local**: `C:\Users\yrfri\pycharmProjects\fommes\scripts\extract_page_tree.py`

**Usage** (from inside SSH session):
```bash
cd src && python manage.py shell < ../scripts/extract_page_tree.py
```

Or to write output to file:
```bash
cd src && python manage.py shell < ../scripts/extract_page_tree.py > /tmp/output.json
```

Then from local PowerShell:
```powershell
scp render:/tmp/output.json C:\Users\yrfri\pycharmProjects\fommes\scripts\output.json
```

**Script accepts a page id argument** — edit the default in the script or pass it via `sys.argv`.

**Remote directory structure**:
```
~/project/src/
  scripts/          ← utility scripts live here
  src/              ← Django app, manage.py lives here
```
---

### D-032 — Footnote Model Is Not Revision-Versioned

- **Date**: 2026-07
- **Finding**: `wagtail_footnotes.models.Footnote` has `page = ParentalKey("wagtailcore.Page", related_name="footnotes")` — a direct FK to the live `Page` row, not part of the StreamField/revision JSON. Creating a `Footnote` via `Footnote.objects.create(page=page, uuid=..., text=..., locale=page.locale)` takes effect immediately, independent of `save_revision()`/`publish()`.
- **Implication**: Footnotes can be created/edited programmatically (SSH + Django shell on production, or `docker-compose exec python python /home/app/web/manage.py shell` locally) without touching the page's draft/live state. Only the `<footnote id="...">` reference embedded in a rich text block's source is part of the versioned StreamField content and needs `save_revision()` to persist as a draft.
- **Gotcha confirmed**: `locale` has no default on `Footnote` (inherited from `TranslatableMixin`) — must be set explicitly (`page.locale`) or creation fails.
- **Gotcha confirmed**: `Footnote` is `Orderable`, ordered by `sort_order` (`Meta.ordering = ["sort_order"]`, inherited, nullable, no default). Rows created via the admin's `InlinePanel` formset get `sort_order` assigned automatically; rows created via direct script (`.objects.create()`) do not, leaving `sort_order=NULL` and producing unreliable list order when mixed with admin-created rows on the same page. This affects `Footnote.objects.all()` ordering only — not the API's `index` field (see D-034), which is computed independently from actual appearance in `body`.

---

### D-033 — SectionContentPage Footnote Wiring Added

- **Date**: 2026-07
- **Finding**: `ArticlePage.content_panels` included `InlinePanel('footnotes', label='Footnotes')` and `ArticlePageSerializer` exposed footnotes via a `get_footnotes()` method; `SectionContentPage` and `SectionContentPageSerializer` had neither, despite both page types using `RichTextBlockWithFootnotes`-backed blocks (`ConceptTaggedRichTextWithFootnotes`, confirmed via live block introspection) in `body`.
- **Decision**: Added `InlinePanel('footnotes', label='Footnotes')` to `SectionContentPage.content_panels`. No migration required — the panel only exposes the existing `page.footnotes` related manager in the admin form.
- **Status**: Applied and verified locally (docker-compose, page 375/459). **Not yet applied to production** (page 410 still on the pre-fix version).

---

### D-034 — Footnote Numbering Computed Server-Side, Not by the Package

- **Date**: 2026-07
- **Finding**: `wagtail_footnotes`'s only numbering mechanism is a Django-template context variable (`index`, passed to `WAGTAIL_FOOTNOTES_REFERENCE_TEMPLATE`), confirmed via the package's own README. This never executes on a headless site (D-001) — content is served via `get_api_representation()`, not `render()`.
- **Decision**: Added `FootnotesSerializerMixin` to `main/serializers.py` (co-located with the existing `SeoSerializer`, per D-011). It scans every block in `body` for `<footnote id="uuid">` tags, in document order, with one running counter across the whole StreamField (not reset per block — so a page with footnotes split across multiple `paragraph` blocks numbers continuously, e.g. 1–4 then 5–8), assigns each unique `uuid` a 1-based `index` by order of first appearance (deduplicating repeat references to the same footnote), and returns `{uuid, text, index}` per footnote — replacing the previous ad hoc `FootnoteSerializer` that exposed the raw, page-agnostic DB `id` instead.
- **Applied to**: `SectionContentPageSerializer` (verified via live API response, page 459 — order-of-appearance matched `index` exactly). `ArticlePageSerializer` (mixin applied, not yet independently verified against a live response).
- **Explicitly out of scope**: `Footnote` rows that exist on a page but are never referenced in `body` are silently excluded from the returned list — treated as a backend content-hygiene issue, not something this mixin resolves.
- **Frontend implication (advised, not implemented in this codebase)**: the inline `<footnote id="uuid">` tag carries no number — the frontend must resolve `uuid → index` via the `footnotes` array (explicit lookup), not via CSS `counter-increment` on DOM order, since a repeated reference to the same footnote would double-count under pure DOM-order counting while the backend's `index` correctly assigns one number per unique `uuid`.

---
### D-035 — TopicPage Blank/500 Page: Root Cause Confirmed
**Date**: 2026-08-02/03
**Status**: ✅ Confirmed (fix drafted, not yet deployed via Git as of this entry)
**Finding**: TopicPage detail views (and the /wt/api/nextjs/v1/taxonomy/-adjacent page_by_path calls hitting them) returned a 500/blank page. Production traceback:
  File ".../main/pages/topic_serializer.py", line 78, in get_group
      if obj.group:
  AttributeError: 'TopicPage' object has no attribute 'group'

Root cause: TopicPageSerializer (in main/pages/topic_serializer.py) defines a group SerializerMethodField and get_group() method referencing obj.group. The TopicPage model (main/pages/topic.py) has no group field or relation — likely a leftover from before D-026 (TaxonomyGroup/TaxonomyItem removal), never cleaned out of the serializer when TopicPage replaced them.

Fix: Remove group = serializers.SerializerMethodField(), the get_group() method, and 'group' from Meta.fields in TopicPageSerializer. No model change, no migration needed — group was never a real DB field.

Verification method: ast.parse() confirms syntax validity of the edited file; full confirmation requires the fix to be live through an actual Git-deployed build (see D-028 — in-place shell edits do not persist).
---
### D-036 — Render Restarts Rebuild From Git; In-Place Shell Edits Are Non-Durable
**Date**: 2026-08-03
**Status**: ✅ Confirmed
**Finding**: A topic_serializer.py fix applied directly via Render's web/SSH shell (nano, saved, verified with ast.parse) was lost the moment the service was restarted from the Render dashboard. Post-restart traceback showed the original, unedited get_group code (if obj.group:) — not even the interim broken edit — confirming the running container was recreated from the last deployed Git image, discarding all shell-made filesystem changes.
Timeline evidence:
  22:17:46 — Handling signal: term / Worker exiting
  22:17:48 — Shutting down: Master
  22:18:11 — Fresh traceback showing original `if obj.group:` code
  
  Implication: On this Render setup, SSH/web-shell edits to application code are not durable and must never be treated as the actual fix — they vanish on any restart, redeploy, or scaling event. Only changes committed to Git and deployed through the normal pipeline (D-019 git flow + GitHub Actions) persist.

  Action: Any code-level bugfix (as opposed to one-off content edits per D-021, which only touch DB rows and are unaffected by this) must go through: local edit → commit → push → PR → CI → merge → deploy. SSH shell may be used only for quick verification/diagnosis, never as the deployment mechanism for code changes.

---
