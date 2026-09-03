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

---

### D-037 — SEO System: SeoMixin + wagtail_meta_preview

- **Date**: 2026-08-13
- **Decision**: Confirmed and documented the project's SEO implementation.
  `BasePage` inherits `SeoMixin` (`main/mixins.py`), which is a **custom
  mixin** — not the third-party `wagtail-seo` package. It only borrows the
  admin preview panels (Google/Facebook/Twitter live previews) from
  `wagtail_meta_preview`, and defines its own fields (`og_title`,
  `og_description`, `og_image`, `twitter_title`, `twitter_description`,
  `twitter_image`, `robot_noindex`, `robot_nofollow`, `canonical_link`) and
  fallback logic on top of core Wagtail's `seo_title` / `search_description`.
- **Fallback chain**: resolved via `GoogleSettings` / `FacebookSettings` /
  `TwitterSettings` from `wagtail_meta_preview.utils`, using the library's
  **default** field-priority settings (no `META_PREVIEW_*` overrides
  currently set in `base.py`). Chain: Twitter → Facebook → Google → page
  title, cascading down through blank fields.
- **API surface**: `SeoSerializer` (`main/serializers.py`) reads the
  *computed* `seo_*` properties (not the raw fields), and is exposed to the
  frontend via `BasePageSerializer.get_seo()` as the `seo` key. Verified
  against the actual installed package source
  (`wagtail_meta_preview/utils.py`) — `get_image()` already returns an
  absolute-ready rendition URL string, so the serializer's
  `f"{root_url}{image}"` concatenation is correct, not a bug.
- **Admin UX change**: Added custom `help_text=` overrides on the
  `seo_title` / `search_description` `FieldPanel`s in `SeoMixin.promote_panels`,
  instructing editors to fill in just those two fields (title < 70 chars, no
  site name; description 1–2 sentences, < 160 chars) since they seed the
  entire fallback chain. No migration required — display-only change.
- **Open / unresolved**:
  - `seo_og_type` always returns `None` — confirm Next.js frontend defaults
    this to `"website"` rather than sending nothing.
  - `seo_twitter_url` (defined on the mixin) is not included in
    `SeoSerializer` output — confirm intentional (Twitter Cards don't
    strictly require it).
  - Known upstream quirk (not this project's bug): `wagtail_meta_preview`'s
    default `META_PREVIEW_TWITTER_DEFAULT_IMAGE` setting reads the
    `META_PREVIEW_FACEBOOK_DEFAULT_IMAGE` name. Only relevant if a
    project-wide fallback image is configured later.
- **Reference**: Full investigation and admin documentation written up in
  chat: https://claude.ai/chat/4fc2b484-a96e-464d-9ac0-a91701ac02b1

### D-038 — Rules Registry Redesign: DomainPage Tree Replaces RuleCategory Snippets

- **Date**: 2026-08-20
- **Status**: ✅ Active (local, migrated and seeded — not yet deployed to production)
- **Thread**: (this conversation)

**Problem**: The original `RulePage` design classified rules via two flat snippet
FKs (`RuleCategory`, `RuleSubsection`), with all `RulePage` instances
(Constitution items, Principles, and Rules alike) living as **direct,
flat children of one `RuleIndexPage`** (`subpage_types = []` on
`RulePage`). This meant the Wagtail admin page-tree/explorer showed every
single rule as a flat sibling list under "Registry" — unworkable for
content editors past a handful of entries, and structurally opposite of
how any CMS content tree is expected to browse.

**Decision**: Replaced the flat snippet-classification model with a
generic, self-nesting `DomainPage` model that forms a real, multi-level
Wagtail page tree. Classification is now expressed by **where a Rule
sits in the tree**, not by a field.

**New tree shape**:
```
Registry (RuleIndexPage)
 ├── Constitution (DomainPage, is_folder=True)
 │     ├── Article 1 (RulePage, tier=0)
 │     └── ...
 ├── Principles (DomainPage, is_folder=True)
 │     ├── Membership — Core Principle (RulePage, tier=1, legal_ref → Article X)
 │     └── ...
 ├── Membership (DomainPage, is_folder=False, legal_ref → [Principle])
 │     ├── Admission & Eligibility (DomainPage, legal_ref → [Principle])
 │     │     └── [RulePage, tier=2/3, legal_ref optional]
 │     └── ...
 └── ... (6 more top-level Domains)
```

**Model changes**:

1. **`RuleCategory` and `RuleSubsection` snippets deleted entirely.**
   Replaced by `DomainPage` (new file, `main/pages/rules/domain.py`) —
   a `BasePage` subclass, self-nesting (`subpage_types = ["main.DomainPage", "main.RulePage"]`,
   `parent_page_types = ["main.RuleIndexPage", "main.DomainPage"]`).

2. **`DomainPage` fields**: `subtitle`, `is_folder` (BooleanField — marks
   pure organizational containers like "Constitution"/"Principles" folders,
   exempt from the grounding requirement below), `show_in_frontend`
   (BooleanField — admin-only organisation vs. public-rendered), and
   `legal_ref` (ManyToManyField → `RulePage`, `limit_choices_to={"tier": 1}`).
   `clean()` requires `legal_ref` to be non-empty **unless** `is_folder=True`.

3. **`RulePage` relationship fields collapsed into one generic M2M.**
   Previously three separate fields (`principle_refs` M2M limited to
   tier=1, `legal_ref` FK limited to tier=3, `constitution_ref` FK
   limited to tier=0 — the last of these was added and then superseded
   within this same redesign). All three replaced by a single:
   ```python
   legal_ref = models.ManyToManyField(
       "self", symmetrical=False, blank=True, related_name="grounds_norms",
   )
   ```
   No tier restriction on the target — a Tier 1 Principle can point at a
   Constitution item *or* another Principle; a Rule can optionally point
   at anything. Required only for Tier 1 on publish (`clean()`); optional
   at every other tier, since a Rule's grounding is normally satisfied by
   its Domain ancestor's own `legal_ref`, not by a field on the Rule
   itself.

4. **`RulePage.category` field removed** (was: FK to `RuleCategory`).
   Classification is now purely positional — see `domain_path` in the
   serializer, below.

5. **Content field consolidation**: `summary_short` (CharField) removed
   — was a near-duplicate of `body_what`. `body_what` renamed to
   `content` (`RenameField` migration). `body_why`/`body_how` unchanged
   as fields, but relabelled in the admin: "Why (Rationale)" — *"answers
   what purpose does this rule serve"* — and "How (Application)" —
   *"answers what does this look like in practice"*.

6. **`display_order`** (PositiveIntegerField, default `10`) retained
   unchanged — gap-based sibling ordering (10, 20, 30…) for citation
   numbering, independent of page-tree browsing order. No combined
   citation-number method (e.g. `1.2.4`) has been written yet; this
   would need to walk `get_ancestors()` for `DomainPage` instances plus
   this field — deferred, not yet requested.

7. **`RulePage.parent_page_types`** changed from `["main.RuleIndexPage"]`
   to `["main.RuleIndexPage", "main.DomainPage"]` — a Rule may sit
   directly under Registry (Constitution/Principles folders) or nested
   under a Domain.

**Admin UX — `wagtail-autocomplete` added**: The Wagtail tree-based page
chooser was unworkable for `legal_ref` (opens at the site root, requires
manual navigation through ~5 levels for every selection). Replaced with
`AutocompletePanel` (package: `wagtail-autocomplete`) — type-ahead search
by title instead of tree browsing. Registered via
`wagtailautocomplete.urls.admin` in `teki/urls.py`. Not yet filtered by
tier (e.g. `legal_ref` on a Tier 1 page will show all `RulePage`
instances, not just Tier 0/1) — a tier-scoped `AutocompleteView` subclass
would close this gap, not yet built.

**Serializer changes** (`rule_serializer.py`): `get_category`/
`get_subsection`/`get_principle_refs`/`get_constitution_ref`/
`get_number_label` all removed. Replaced by `get_domain_path()`, which
walks `page.get_ancestors().type(DomainPage)` and returns an ordered,
root-first breadcrumb (`[{id, title, url}, ...]`) — this is the frontend's
replacement for the old category/subsection grouping. `get_legal_ref()`
now returns a list (was: single object or null), matching the M2M change.
`get_footnotes()` updated to scan `content` instead of `body_what`.

**Migration path**: No production data existed at time of this change
(confirmed empty `RulePage`/`RuleCategory`/`RuleSubsection` tables) — all
schema changes applied as a clean migration sequence with no data
migration required. A `fixtree` run was needed mid-process after a
queryset `.delete()` on `RuleIndexPage` left the parent page's `numchild`
out of sync with actual child rows (treebeard bookkeeping issue, not a
schema issue) — `python manage.py fixtree` resolved it; worth remembering
if `add_child()` on an existing parent throws
`AttributeError: 'NoneType' object has no attribute '_inc_path'` in future.

**Explicitly deferred / open**:
- Tier-filtered `AutocompleteView` for `legal_ref` (currently shows all tiers)
- Combined citation-number method (`1.2.4`-style) — `display_order` alone
  doesn't compute this yet
- `RuleIndexPageSerializer.get_categories()` — the old category-grouping
  serializer method on `RuleIndexPage` is now dead code (referenced
  `RuleCategory`, which no longer exists) and needs either removal or a
  full rewrite to walk the new `DomainPage` tree via `get_children()`
  recursively. **Not yet fixed — will currently error if called.**
- `DomainPage` has a `serializer_class` pointing at
  `domain_serializer.DomainPageSerializer`, a minimal serializer exposing
  only `subtitle`/`is_folder`/`show_in_frontend` — no domain-specific
  rollup (e.g. "all rules beneath me") has been added to it yet.

**Rationale**: The flat model was chosen initially to minimize rebuild
risk against already-working code (see prior exploration in this thread).
In practice, flat-under-one-container proved unworkable in the Wagtail
admin the moment real content was seeded — confirmed directly by testing
with real domain/subdomain content (7 domains, 21 subdomains, several
dozen rules expected at maturity). The tree-based redesign trades a
larger one-time migration for an admin experience that scales the way
Wagtail's explorer is designed to be browsed, and additionally lets
grounding (`legal_ref`) be decoupled from nesting — a Domain's tree
position is purely organizational, while its legal justification is an
explicit, auditable field, at every level, independently settable.

---
do you find any chat in this project where we reducted an article about opistemologic-legitmacy and on legitimacy?
*Last updated: 2026-08-20*

---

### D-039 — DecisionPage / DecisionIndexPage / GovUnitPage / GovUnitIndexPage Built

- **Date**: 2026-08-26
- **Status**: 🔄 Partial — core build complete, several fields/mechanisms still open (see below)
- **Thread**: (this conversation)

**What was built:**

1. Four new page types under `main/pages/gov/` — consolidated from two earlier
   working names (`rules/` → `gov/` for Decision*, `orgs/` → `gov/` for GovUnit*;
   both now co-located in one directory, no separate Django app):
   - `DecisionPage` / `DecisionPageSerializer`
   - `DecisionIndexPage` / `DecisionIndexPageSerializer`
   - `GovUnitPage` / `GovUnitPageSerializer`
   - `GovUnitIndexPage` / `GovUnitIndexPageSerializer`

2. `GovUnitPage.code` — stable, unique identifier (e.g. `MANAS`, `BOARD`, `DOC`),
   distinct from the editable page title. Intended as the issuing-body component
   of decision reference numbers (see open items).

3. `DecisionPage` fielded out per spec:
   - **Identity**: `decision_type`, `issuing_body` (FK → `GovUnitPage`),
     `decision_date`, `summary_short`, `public_summary`
   - **Decision content**: `decision_text`, `reasons`, `alternatives_considered`,
     `objections_or_conflicts` (all `RichTextField`)
   - **Decision process**: `decision_method`, `process_note`, `source_url`,
     `attachments` (M2M → `CustomDocument`)
   - **Authority/rule relationships**: `authority_refs` (M2M → `RulePage`);
     `affected_rules` via new `DecisionRuleRelationship` through-model
   - **Institutional status**: `status`, `effective_date` (auto-filled from
     `decision_date` in `clean()` if blank), `expiry_date`, `superseded_by`/
     `revoked_by` (self-FK, conditionally required by `status` via `clean()`,
     same pattern as `DomainPage.clean()` in D-038), `status_note`
   - **Implementation**: `implementation_status`, `implementation_note`,
     `implementation_due_date`, `implementation_completed_date`

4. `DecisionRuleRelationship` (new, `main/snippets/decision_rule_relationship.py`)
   — typed through-model (`decision`, `rule`, `relationship_type`: adopts/
   approves/amends/repeals, `note`), structurally following the
   `TopicRelationship`/`topic_graph.py` pattern rather than a new shape.

5. `issuing_body`, `authority_refs`, and `superseded_by`/`revoked_by` all use
   `wagtail-autocomplete`'s `AutocompletePanel`, following the D-038 precedent
   for `legal_ref`. Confirmed against the installed package's changelog that
   `is_single` was deprecated and later removed as a breaking change —
   `AutocompletePanel` now derives single-vs-multiple from the field type
   automatically; only `target_model` is passed.

6. Tree placement set: `DecisionPage` under `DecisionIndexPage`; `GovUnitPage`
   under `GovUnitIndexPage`. Both pairs are flat (index → leaf), not
   recursive/nested — provisional, see open items.

7. `GovUnitPageSerializer` exposes `decisions`: each unit's own decisions,
   filtered by the `issuing_body` FK (`obj.decisions.live().order_by(...)`) —
   independent of tree structure, unaffected by how the nesting question
   below eventually resolves.

**Naming note**: an early file-naming typo (`gov_uni_*.py` instead of
`gov_unit_*.py`, plus a matching typo in one import statement) caused two
`ModuleNotFoundError` failures at `makemigrations`. Fixed via manual rename +
a scripted regex correction (`gov_uni(?!t)` → `gov_unit`, negative-lookahead
to avoid corrupting already-correct occurrences). Resolved; migrations clean.

**Migration status**: Applied cleanly — both tables were empty at migration
time, so the several new required/non-nullable fields triggered no
default-value prompts.

**Explicitly deferred / open:**

- `reference_number` — format decided (`ISSUER-DEC-YEAR-NUMBER`, e.g.
  `MANAS-DEC-2026-0001`, reading `issuing_body.code` dynamically), generated
  on publish, never reused. **Not yet implemented.** Counter mechanism
  undecided: dedicated per-`(issuing_body, year)` counter row vs. simple
  `max(sequence)+1` — cancellation being revoke-not-delete lowers the risk of
  the latter but doesn't code-enforce it against a manual page deletion.
- `visibility` + `restriction_reason` — not built. `permitted_groups` —
  target model undecided; Wagtail's existing `PageViewRestriction`
  (`GROUPS` type, already used in `nextjs/api.py`'s `PageByPathAPIViewSet`,
  backed by plain `auth.Group`) may make a custom field unnecessary — worth
  checking before building one.
- Permission-aware `summary_short`/`public_summary` display logic — depends
  on the above, not started.
- `topic_tags` — parked, no model decision made.
- `DecisionRuleRelationship` has no admin UI wiring (no `InlinePanel`/snippet
  registration) — precedent for how `TopicRelationship` itself is exposed in
  the admin wasn't available to confirm the pattern to mirror.
- `AttachmentSerializer.get_url` assumes standard Wagtail `Document.file.url`
  on `CustomDocument` — unverified against the actual model.
- `DecisionIndexPage` — no fields, no filtering/search logic built.
- `GovUnitPage`'s broader field set from an earlier design session
  (`unit_type`, `purpose`, `mandate_summary`, `constituting_ref`,
  `lifecycle_status`, dates) — status unknown, not confirmed either way.
- Tree structure for `GovUnitPage`/indexes left flat/provisional: a richer
  design (units nesting their own decision index; a `SectionLandingPage`
  conditionally nesting the Rules Registry only when under a `GovUnitPage`)
  was proposed and self-corrected as "not good" mid-discussion — parked for
  a dedicated design pass.
- Group-restricted page creation for the `gov` tree — mechanism explained
  (Wagtail `GroupPagePermission`, tree-location-scoped, natively filters the
  "add child page" UI by permission) but nothing configured. To be walked
  through together for one concrete example before generalizing.

**Rationale**: Built every field with no attached open design question in
one pass, to avoid repeated back-and-forth on settled ground. Every
field/mechanism with a genuine open question (reference number counter,
permitted_groups target, topic_tags, visibility logic, tree nesting,
group permissions) was left out rather than guessed at — consistent with
not assuming behavior without a clear code indication.

---
---

### D-040 — Governance Tree Finalized: Registry-Domain Per GovUnit, Self-Nesting Bodies, Decision Nests Under Domain

- **Date**: 2026-08-31
- **Status**: 🔄 Pending implementation — design settled, file-level fixes applied, two open bugs surfaced during verification (see below)
- **Thread**: (this conversation)
- **Resolves**: the "Tree structure for GovUnitPage/indexes left flat/provisional" open item in D-039.

**Final tree shape**:

```
GovUnit (e.g. "Abuse")
 └── Registry (DomainPage — structurally the "registry root": is_folder=True, no legal_ref needed)
      ├── Decisions (DomainPage, is_folder=True)
      │    ├── Appointments (DomainPage, is_folder=True)
      │    │    └── [DecisionPage, ...]
      │    ├── Mandates (DomainPage, is_folder=True)
      │    │    └── [DecisionPage, ...]
      │    └── General (DomainPage, is_folder=True)
      │         └── [DecisionPage, ...]
      └── Rules (DomainPage, is_folder=True)
           ├── [optional further sub-domains, legal_ref required if not is_folder]
           └── [RulePage, ...]

 ├── Mandate1 (GovUnitPage — self-nested; created via a "mandate" Decision above)
 │    └── Registry (DomainPage)  → same shape, recursively
 └── Mandate2 (GovUnitPage)
      └── Registry (DomainPage)  → same shape

RuleIndexPage (site root, max_count=1)
├── Constitution (DomainPage, is_folder=True, parent=RuleIndexPage — explicit exception,
│                 supreme/amended by supermajority, not owned by any GovUnit)
├── Principles (DomainPage, is_folder=True, parent=RuleIndexPage — same exception,
│                 body ownership deferred, not urgent)
└── [serializer-only: flat GovUnitPage.objects.live() query — every body,
     any depth, independent of tree position]
```

**Key structural decisions**:

1. **`DecisionPage` nests under `DomainPage` only** (`parent_page_types = ["main.DomainPage"]`) — not directly under `GovUnitPage`. Both Decisions and further Domains/Rules organize under a body's own "Registry" Domain, editorially split into sub-domains (Decisions/Rules → Appointments/Mandates/General etc.) — ordinary `DomainPage` self-nesting, no new field or enforcement.
2. **Payoff of this shape**: "which Decisions relate to this Domain" becomes a plain tree descendant query (`get_descendants().type(RulePage, DecisionPage)`), not a relationship-graph join through `authority_refs`/`affected_rules`.
3. **`GovUnitPage` is self-nesting** — a body's mandate-type Decision can create a child `GovUnitPage`, which gets its own independent Registry, recursively. `parent_page_types` gains `main.GovUnitPage`; `subpage_types` gains `main.DomainPage`, `main.GovUnitPage`, `main.SectionContentPage`, `main.SectionIndexPage` — drops `main.DecisionPage` as a direct child.
4. **Registry-root identification is derived, not stored** — no new boolean field. A `DomainPage` is structurally a body's "Registry root" iff its immediate parent is a `GovUnitPage`; ordinary topical sub-domains are always at least one level deeper. Used to gate a `sub_units` serializer field (only populates on that one Domain per body), avoiding state that could drift from actual position.
5. **Own-body Decision rollup (`GovUnitPage.decisions`) reads the `issuing_body` FK, not tree position** — unaffected by nesting depth or Registry sub-structure.
6. **Top-level `RuleIndexPage.bodies` (flat, all bodies, any depth) is intentionally different in scope from a Domain's `sub_units`** (one body's immediate child bodies only) — both correct for their respective callers.
7. **Constitution stays parentless in the body sense, by design** — it's supreme, amended by supermajority vote, not authored by ordinary body decision-making. Principles inherit the same treatment for now; whether they're eventually body-owned (Council, DG, or M2M across several) is explicitly deferred, not urgent.

**File-level fixes applied** (found via full review of `main/pages/gov/`, several weeks' drift from what D-039 documented):

- **Stale `serializer_class` import paths** corrected on `rule.py`, `rule_index.py`, `gov_unit.py`, `gov_unit_index.py` — pre-consolidation `main.pages.rules`/`main.pages.orgs` paths updated to `main.pages.gov`.
- **`domain_serializer.py` contained a misplaced `DecisionPageSerializer`**, silently shadowing the real (stub) one via import order — moved to `decision_serializer.py`; `domain_serializer.py` rebuilt with actual `DomainPage` rollup logic; `DomainPage.serializer_class` (previously unset) now points at it.
- **`DecisionIndexPage`/`DecisionIndexPageSerializer` removed entirely** — confirmed dead (no fields, no logic ever built), Decisions no longer parent under an index page at all.
- **`rule_index_serializer.py`'s `get_categories` removed** — referenced `rule.category`/`subsection_ref`/`summary_short`, none of which exist on `RulePage` post-D-038 (already flagged there as dead, never fixed). Replaced by `get_domains` + `get_bodies`.
- **`DecisionPage` fields renamed**: `summary_short` → `summary`, `public_summary` → `public_notice`.
- **`RuleIndexPage.max_count = 1`, `GovUnitIndexPage.max_count = 1`** — both as class-level Wagtail attributes (not nested in `class Meta` — that placement throws `TypeError: 'class Meta' got invalid attribute(s): max_count` on `makemigrations`; corrected).
- **`RuleIndexPage.parent_page_types` / `GovUnitIndexPage.parent_page_types`** both set to `["main.SectionContentPage", "main.SectionLandingPage"]` — exact placement under Governance not yet decided, both allowed until it is.
- **`DomainPageSerializer` rebuilt**: direct-children rollup (filterable by `?type=`) plus `sub_units` (registry-root-only, reference-only listing of a body's own child GovUnits).
- **`GovUnitPageSerializer.decisions` field added** — documented as built in D-039 but actually absent from the real file; now present, reading `issuing_body.decisions.live()`.

**Bugs found during verification, not yet fixed**:

1. **`DomainPage.clean()`'s `legal_ref` requirement surfaces as a raw, unhandled 500** instead of Wagtail's normal inline form error. Reproduced directly via shell: creating a non-folder `DomainPage` with no `legal_ref` throws `ValidationError` from `full_clean()`, uncaught. Suspected (not confirmed) cause: `clean()` calls `self.legal_ref.exists()`, an M2M query, and this may be evaluated at a point in the admin create-flow before the M2M through-rows are committed — worth checking against an edit of an *existing* Domain with `legal_ref` already set, to confirm timing vs. logic as the root cause.
2. **`GovUnitPage` publish produces a blank page in the browser despite the underlying save succeeding correctly** — reproduced as user-reported, but **not yet reproduced via direct shell** (`add_child` + `save_revision().publish()` completes with zero exception). This means the bug is not in the model/`clean()` layer, unlike bug #1. Root cause not identified — investigation was interrupted before completion. One lead worth checking first, not confirmed: D-028's synchronous revalidation call in `main/signals.py` fires on every publish and could plausibly blank the response post-save without affecting the DB write, matching the observed symptom, but this was never actually checked against this specific case.
3. **`wagtailautocomplete`'s admin AJAX endpoint is not registered in `urls.py`** — `AutocompletePanel` widgets (e.g. `RulePage.legal_ref`) have no backing search endpoint, so nothing is selectable. Fix identified, not yet applied: add `path("wt/cms/autocomplete/", include(wagtailautocomplete_admin_urls))`, matching the pattern from `wagtailautocomplete.urls.admin`.

**Rationale**: Authorship is expressed by literal page parentage rather than an ad hoc permissions/exclusion layer on `SectionContentPage` (flagged as hard to maintain). The single Registry stays unified by querying across bodies rather than containing them — same "tree position ≠ what gets displayed" principle as `SectionIndexPage` (D-027) and `NavigationAPIViewSet`.

**Explicitly still open**:
- Bugs #1–#3 above.
- Whether Principles are authored by a specific body or stay body-agnostic — deferred by choice.
- `registry_items`/`get_domains` pagination — confirmed additive, not structural, deliberately parked.
- `SectionContentPage`/`SectionIndexPage` need `main.GovUnitPage` added to their own `parent_page_types` — files not available in this session to edit.
- Consistency between a Decision's tree ancestry and its `issuing_body` FK is not enforced — nothing guarantees they refer to the same body.
- All prior D-039 open items untouched: `reference_number` generation, `permitted_groups`, `DecisionRuleRelationship` admin wiring, group-restricted page creation for the `gov` tree, `GovUnitPage`'s broader deferred field set.

- **Reviewed 2026-09-01**: Confirmed via direct code review that `DomainPage.clean()`
  and `RulePage.clean()` each use a single independent gating condition
  (is_folder / tier respectively) — no combined-condition bug exists; tier=0
  Rules and is_folder Domains already save without `legal_ref` as designed.
  Root cause of the 500 remains the suspected M2M-timing issue, still not
  confirmed. Note: `RulePage.clean()`'s tier==1 branch uses the identical
  `self.pk and not self.legal_ref.exists()` pattern as DomainPage — if
  reproducible, likely shares the same root cause and same fix, not a
  separate bug.

---

### D-041 — Docker Local Dev Silent Logging Traced to `DJANGO_SETTINGS_MODULE=teki.settings.test`

**Date**: 2026-08-31
**Status**: ✅ Resolved

**Finding**: The `python` service in `docker-compose.yml` had `DJANGO_SETTINGS_MODULE=teki.settings.test` (comment: `# For testing`). `teki/settings/test.py` explicitly disables all logging — `logging.disable(logging.CRITICAL)` plus `LOGGING: Dict[str, Any] = {}` — which silences Django's request logger that `runserver` normally prints through. Independently, `web` (nginx) has `access_log off;` in `nginx.conf.template`. Both containers therefore appeared silent simultaneously, making it look like a single Docker-level logging bug (buffering, log driver, container recreation) when it was actually two unrelated, service-level causes.

**Decision**: Local dev `python` service must run under `teki.settings.local`, not `.test`. Changed in `docker-compose.yml`:
```yaml
- DJANGO_SETTINGS_MODULE=teki.settings.local
```

**Rationale**: `.test` is reserved for CI/pytest (`docker-entrypoint.sh`'s `test`/`coverage` cases explicitly pass `--ds=teki.settings.test`). It should never back the interactive `runserver` command.

**Debugging method established** (why this went unsolved for a while): logs from a single service being empty is not sufficient evidence of a Docker logging bug. Before assuming a Docker-layer problem: (1) check whether the request reaches the stack at all by tailing **both** `web` and `python` together, not one in isolation; (2) if both are silent, check the active `DJANGO_SETTINGS_MODULE` and its `LOGGING` / `logging.disable()` config before touching Docker log drivers, buffering flags, or container recreation.

**Open**: audit `docker-compose.yml` / `python.env` for any other service or command still defaulting to `.test` outside CI.

---

### D-042 — `unique=True` on Wagtail Page Fields Breaks Under wagtail_localize Aliasing; Composite Constraint With `locale` Not Possible via MTI

**Date**: 2026-08-31
**Status**: ✅ Resolved for `GovUnitPage`; pattern documented for reuse

**Finding**: `GovUnitPage.code` had a bare `unique=True` (global, locale-unaware). D-012's wagtail_localize setup auto-creates a translated alias of every new page in each of the 5 configured locales (`after_create_page` → `copy_for_translation` → `create_alias` → `add_child().save()` → `full_clean()`). Each alias carries the same `code` as the original, so the DB-level unique constraint failed the moment the first non-English alias was created — **after** the primary page had already saved and published successfully. The resulting 500 is a genuine exception, not a false log, but it fires on the localization step, making it look like the save itself failed.

**Attempted fix that failed**: `Meta.constraints = [UniqueConstraint(fields=["code", "locale"])]` on the child model → `models.E016`. Cause: Wagtail's `Page` uses multi-table inheritance — `locale` lives on the parent `Page` table, `code` lives on the child table. Django does not support a single UniqueConstraint spanning parent+child MTI tables.

**Decision / reusable pattern**: any Wagtail page field that must be unique *per locale* (not globally) should **not** use `unique=True` and should **not** attempt a `Meta.constraints` UniqueConstraint referencing `locale`. Instead, override `clean()` and check manually, scoped to `locale`, excluding `self.pk`:
```python
def clean(self):
    super().clean()
    qs = ModelName.objects.filter(code=self.code, locale=self.locale)
    if self.pk:
        qs = qs.exclude(pk=self.pk)
    if qs.exists():
        raise ValidationError({"code": _("... already exists for this locale.")})
```
This works because Wagtail already calls `full_clean()` on every `save()`, including alias creation via treebeard's `add_child()` — the same point that originally raised the bug now applies the correctly-scoped check. No DB constraint needed.

**Rationale**: Flagged as a recurring risk, not a one-off — with 5 locales project-wide (D-012), any future "business key" field (codes, reference numbers, slugs) on a page model will pass initial testing (single locale) and only fail the first time Localize actually creates an alias for it. The bug is dormant until localization runs, not until save.

**Open**: audit other page models for `unique=True` fields that are conceptually per-locale rather than truly global — they'll work silently until their first non-English alias is created.


### D-043 — Bulk Page-Creation Pipeline: Split Into Small, Composable Scripts

**Date**: 2026-09-02
**Status**: ✅ Active — first script confirmed working (50/50 on production)

**Decision**: Scale content loading as a family of small scripts against one JSON contract (`key`/`title`/`page_type`/`parent_id`|`parent_key`/`fields`), not one monolithic script. Planned stages, run in sequence: (1) create tree, (2) link relations (M2M/FK), (3) ensure media/snippets. Each independently dry-run-able.

**Reference implementation**: `governance_branch_run_v0.py` — the "create tree" stage. Confirmed working end-to-end on production (50/50, zero failures). Its ordering/savepoint/publish pattern is the template for stage (1) of any future run.

**Points to consider when building stages (2) and (3)**:
- M2M fields (e.g. `legal_ref`) aren't handled by stage (1) — target rows may not exist yet in the same run. Needs a relation-linker script that runs after all pages exist.
- Image/document/snippet references and internal rich-text page links are untested — likely need a "media ensure" script before stage (1), so `fields` can reference them by a stable key.
- `save_revision().publish()` must sit inside the same per-page try/savepoint as `add_child()` — a `clean()` failure can fire again inside `save_revision()`, not just `add_child()`; if it's outside the savepoint it kills the whole batch (this bit us this session).
- Whether to keep `manage.py shell < file` or move to a real management command (`manage.py run_pipeline file.json --root-id ID --dry-run`) — worth deciding before stage (2) is built, since the shell-pipe path/paste fragility will otherwise repeat.


---

### D-044 — Celery for Async Tasks / Scheduled Jobs — Evaluated, Deferred

**Date**: 2026-09-02
**Status**: 🔍 Exploring — not implemented, revisit when justified

**Context**: Considered as a more robust replacement for D-028's `threading.Thread` daemon workaround around the synchronous Next.js revalidation webhook call in `main/signals.py`, and as a general mechanism for scheduled/cron-style jobs (e.g. bulk revalidation, report generation), instead of paying separately for Render Cron Jobs.

**What it would add over the current threading approach**:
- Retries with backoff on the revalidation call (currently: fire-and-forget, no retry, silent failure on thread death).
- A task queue with visibility/logging instead of an untracked daemon thread.
- `Celery Beat` for periodic jobs, running inside the existing Django process — avoids Render's separate paid Cron Job service ($1/mo+).

**Cost/complexity findings**:
- Celery itself (the library) is free and open source — no account, no paid tier.
- Requires two additional infrastructure pieces: a message broker (Redis) and a long-running worker process. Both need to be added to `docker-compose.yml` locally and provisioned as separate services on Render.
- Render offers a free Key-Value (Redis-compatible) instance (25MB, non-persistent — acceptable for a broker, queue contents are transient anyway).
- Render **background worker** pricing was unclear from available sources at review time — most pricing breakdowns show workers starting at $7/month (Starter tier), same as web services; a few sources suggested free-tier workers exist. Not confirmed either way — needs a direct check against Render's pricing page before committing, since this is the one piece that may not be free.
- No indication Celery or Render's Redis/worker offerings require a credit card just to provision on free tier.

**Estimated effort if implemented** (from this session's discussion, not yet verified against actual files):
- Local: new `teki/celery.py`, settings additions, converting `signals.py`'s thread call to a `@shared_task`, adding `redis` + `celery worker` services to `docker-compose.yml` — roughly half a day, most of it infra setup rather than code.
- Production: provisioning the Render Key-Value instance + Background Worker service, wiring env vars (broker URL, existing DB vars) — another 1–2 hours, mostly first-deploy debugging.
- Beat (scheduled jobs) on top of the above: another hour or two.

**Decision**: Deferred. Not urgent enough to justify the added infra (broker + worker, in both docker-compose and Render) and the likely ~$7/mo cost, versus the current D-028 threading workaround, which works today. Revisit if: (a) the threading approach causes a reproducible failure (lost revalidation, thread death), (b) a genuine need for scheduled/periodic jobs emerges, or (c) traffic/volume grows enough that a paid worker is justified anyway.

**Open**:
- Confirm Render's actual current background-worker free-tier status (conflicting info as of this session).
- If/when revisited: get `docker-compose.yml` and `main/signals.py` in front of Claude to draft the actual diffs, rather than the abstract plan above.


### D-045 — TopicPage Relationship Sequencing: `topic_key` Field Planned, Pending-Relationship Model Designed But Not Built

- **Date**: 2026-09-02
- **Status**: 🔍 Exploring — design agreed, nothing implemented yet
- **Thread**: https://claude.ai/chat/d56e8a4c-3ecc-43e3-80a3-fbd137ca893c

**Context**: `TopicPage`s are created independently of each other and often in sequence; a known relationship (e.g. "A causes B") can exist before both topics do. `TopicRelationship` (see `topic_graph.py`) requires two real FKs, so it cannot express a claim where one side doesn't exist yet.

**Design agreed (not yet built)**:
1. All topics for a given batch/cluster should be created first, before attempting any relationship linking, wherever practical.
2. For the general forward-reference case: a separate `PendingTopicRelationship`-style model, keyed by a stable text identifier rather than a FK, to hold relationship claims until both topics exist. A periodic resolver (piggybacking on existing Render cron per D-021/D-044) would promote resolvable pending claims into real `TopicRelationship` rows. **Conceptual only — model not created, resolver not written, admin/script entry point undecided.**
3. New field planned on `TopicPage`: `topic_key` — `CharField(unique=True)`, auto-suggested from title (Wagtail-slug-style UX) but editable, needed because Wagtail slugs are only unique within a parent, not project-wide, and `TopicPage` can live under multiple different parent types. **Not yet migrated.**
4. **Immediate next step, in place of building the above right away**: test relationship-creation mechanics using only topics that already exist — user supplies a list of existing `TopicPage`s plus the relationships between them, Claude drafts a script creating the corresponding `TopicRelationship` rows. This does not require `topic_key` yet.

**Parked within this thread** (not urgent, noted for later):
- `TopicRelationship` admin UX is cumbersome for pages with 6+ relationships — no fix designed.
- `wagtail-autocomplete` (already installed per D-038) as a likely improvement to the `TopicRelationship` page-picker.
- Point 2 of the original ask — a cron job to scan article body content for curated trigger terms and auto-insert topic links — not started; explicitly deferred until point 1 (relationships) is settled. Requires a curated per-topic trigger-term list (to avoid over-linking common words) rather than raw string matching.

**Rationale**: Mirrors D-043's own finding for the governance pipeline (M2M/relation linking must be a separate stage from tree creation) — same principle, independently arrived at for `TopicPage`, before D-043 was cross-referenced.

---