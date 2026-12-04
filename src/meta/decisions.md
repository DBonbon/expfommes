# Project Decisions Log — Fommes / Teki

> **Purpose**: Record architectural and implementation decisions to avoid reinventing the wheel, provide rationale for future contributors, and serve as a reference when evaluating similar future work.
>
> **How to use**: Read the Index first, then only the entries relevant to the task. Add an entry only when a decision is made.

---

## Index

| ID | Area | Decision | Status |
|----|------|----------|--------|
| D-001 | Architecture | Headless CMS: Wagtail + Next.js | ✅ Active |
| D-002 | Infrastructure | Infrastructure Split | ✅ Active |
| D-003 | API | REST API via nextjs/api.py | ✅ Active |
| D-004 | Auth | Custom User Model | ✅ Active |
| D-005 | Auth | Django Allauth for Auth | ✅ Active |
| D-006 | Auth | Email-only Login | ✅ Active |
| D-007 | Auth | Auth URL Conventions | ✅ Active |
| D-008 | Auth | Allauth Templates Deferred | ⏳ Pending |
| D-009 | Database | PostGIS Database | ✅ Active |
| D-010 | Content | BasePage Pattern | ✅ Active |
| D-011 | Content | Co-located Serializers | ✅ Active |
| D-012 | Content | Wagtail i18n | ✅ Active |
| D-013 | Blocks | CustomImageChooserBlock | ✅ Active |
| D-014 | Blocks | App Blocks Separated | ✅ Active |
| D-015 | Blocks | Page StreamBlocks in page_blocks.py | ✅ Active |
| D-016 | Blocks | CTA Mutual Exclusivity | ✅ Active |
| D-017 | Media | URL Namespace | ✅ Active |
| D-018 | Security | Env-driven CORS/CSRF/Session Config | ✅ Active |
| D-019 | Workflow | Git Flow + GitHub Actions | ✅ Active |
| D-020 | Research | Academic Umbrella Model | 🔍 Exploring |
| D-021 | Scripting | Production Content Scripting via SSH + Django Shell | ✅ Active |
| D-022 | Scripting | SSH Key and Config for Render | ✅ Active |
| D-023 | Content | Page 234 is SectionContentPage | ✅ Confirmed |
| D-024 | Content | SectionContentPage Import Path | ✅ Confirmed |
| D-025 | Scripting | Revalidation 500s on Publish Are a Known Issue | ✅ Known |
| D-026 | Cleanup | Legacy Page Cleanup | ✅ Active |
| D-027 | Content | SectionIndexPage Article Filtering by Author/Topic | 🔍 In Progress |
| D-028 | Scripting | Async Revalidation to Fix Slow Admin Publish | 🔄 Pending implementation |
| D-029 | Media | SVG Support via Wagtail Images Library | 🔄 Pending implementation |
| D-030 | Infrastructure | Email Forwarding: contact@fommes.org → Gmail | ✅ Active |
| D-031 | Scripting | Page Tree Extraction Utility | ✅ Active |
| D-032 | Content | Footnote Model Is Not Revision-Versioned | ✅ Known limitation |
| D-033 | Content | SectionContentPage Footnote Wiring Added | 🔄 Applied locally; not yet on production |
| D-034 | Content | Footnote Numbering Computed Server-Side, Not by the Package | ✅ Active |
| D-035 | Content | TopicPage Blank/500 Page: Root Cause Confirmed | ✅ Confirmed deployed (verified 2026-09-14) |
| D-036 | Infrastructure | Render Restarts Rebuild From Git; In-Place Shell Edits Are Non-Durable | ✅ Confirmed |
| D-037 | Content | SEO System: SeoMixin + wagtail_meta_preview | ✅ Active |
| D-038 | Governance | Rules Registry Redesign: DomainPage Tree Replaces RuleCategory Snippets | ✅ Active (local, migrated and seeded; not deployed at time of entry) |
| D-039 | Governance | DecisionPage / DecisionIndexPage / GovUnitPage / GovUnitIndexPage Built | 🔄 Partial |
| D-040 | Governance | Governance Tree Finalized: Registry-Domain Per GovUnit, Self-Nesting Bodies, Decision Nests Under Domain | 🔄 Pending implementation |
| D-041 | Infrastructure | Docker Local Dev Silent Logging Traced to `DJANGO_SETTINGS_MODULE=teki.settings.test` | ✅ Resolved |
| D-042 | Governance | `unique=True` on Wagtail Page Fields Breaks Under wagtail_localize Aliasing; Composite Constraint With `locale` Not Possible via MTI | ✅ Resolved for `GovUnitPage`; pattern documen… |
| D-043 | Scripting | Bulk Page-Creation Pipeline: Split Into Small, Composable Scripts | ✅ Active |
| D-044 | Infrastructure | Celery for Async Tasks / Scheduled Jobs — Evaluated, Deferred | 🔍 Exploring |
| D-045 | Content | TopicPage Relationship Sequencing: `topic_key` Field Planned, Pending-Relationship Model Designed But Not Built | 🔍 Exploring |
| D-046 | Governance | Domain/Rule Citation Numbering: `display_order` Rank + `reference` | ⚠️ Superseded by D-059 |
| D-047 | Governance | `wagtailautocomplete`: URL-Ordering Bug Fixed; Tier-Filtering Still Open | 🔄 Pending decision on tier-filtering scope; c… |
| D-048 | Governance | RulePage → PolicyPage Rename; Field Cleanup | ✅ Active |
| D-049 | Governance | DecisionPage Absorbs Guideline / Procedure / Architecture Note | ✅ Active |
| D-050 | Governance | MandatePage Built; `created_gov_unit` Removed (One-Directional Link) | ✅ Active |
| D-051 | Governance | GovUnitPage Deactivation Cascade; DomainPage Field Renames | ✅ Active |
| D-052 | Cleanup | DecisionIndexPage Source Files Removed | ✅ Active |
| D-053 | Migrations | Migration Pitfalls During the PolicyPage Rename | ✅ Resolved |
| D-054 | Governance | Governance Tree Rebuilt and Re-Validated Post-Rename | ✅ Confirmed |
| D-055 | Governance | `Page.clean()` Does Not Block Publish-on-Create; Use Form-Level `clean()` | ✅ Resolved |
| D-056 | Governance | SpecificationPage / InitiativePage / SpecificationIndexPage | ✅ Active |
| D-057 | Scripting | General-Purpose JSON Page/Relationship Importer | ✅ Used in production — see D-074 |
| D-058 | Scripting | PowerShell → Render: Quick Command Guide | ✅ Active |
| D-059 | Governance | Stored Permanent Numbering: `BODY-TYPE-CHAIN` Codes for All Governance Records | 🔄 Pending production deploy |
| D-060 | Documentation | Wagtail User Guide Forking Scope | ✅ Adopted |
| D-061 | Documentation | Documentation Subsystem Owns Its Detailed Decision Log | ✅ Active |
| D-062 | Admin | Wagtail admin customization playbook: what worked, what didn't, how to test and revert safely | ✅ Active |
| D-063 | Admin | Pages fly-out root is derived from page permissions (`explorable_root_instance`), not a setting | ✅ Confirmed (Wagtail 6.1.3) |
| D-064 | Auth | Members-only redirect to own MemberPage: `RedirectMembersToOwnPageMiddleware`, once per login session, `?dashboard=1` bypass | ✅ Verified locally (2026-10-16) |
| D-065 | Auth | Per-member permission group (`member-own-<user.pk>`) replaces broad Members page permissions | 🔄 Pending implementation |
| D-066 | Admin | Dashboard page count scoped to the member's own subtree | 🔍 Partly observed — not designed, not verified for a second member |
| D-074 | Scripting | Production content round-trip: download, hand-off, import, publish | ✅ Active |

## Audit Log — 2026-09-14

Automated + manual verification pass of this file against the actual codebase (local project files as source of truth). Method: extracted every backtick-quoted identifier per decision, checked presence/absence in source, manually reviewed flagged misses, spot-checked a sample of "confirmed" decisions directly against the code.

**Structural fix**: The index table previously listed only 33 of 53 documented decisions — D-026 and D-028 through D-047 existed as full body entries but were never added to the index. Rebuilt in full below, preserving every original status; body text unchanged.

**Corrections found**:
- **D-017**: text says admin is mounted at `wt/admin/`. Actual `urls.py` mounts `wagtailadmin_urls` at `wt/cms/`. Static/media paths (`/wt/static/`, `/wt/media/`) are correct as written.
- **D-015**: text names the class `DevPageBlock`; the actual class in `page_blocks.py` is `DevBlock`.
- **D-035**: was logged as "fix drafted, not yet deployed via Git." Verified `topic_serializer.py` now has zero references to `group` — the fix is live. Status upgraded to Confirmed deployed.
- **D-050 / D-051 — live bug confirmed and fixed (2026-09-14)**: `mandate.py` was pasted and confirmed to have no `created_gov_unit` attribute — only `record_type`, `status`, `legal_ref`, `person`, `role_title`, `start_date`, `end_date`, `governing_policy`. `signals.py`'s `deactivate_revoked_mandate_unit` — the function D-051 describes as "Verified live" — still read `instance.created_gov_unit`, which does not exist on the model; revoking a Delegation-type Mandate would have raised `AttributeError` inside the `page_published` signal, silently skipping the cascade. Fixed: `unit = instance.created_gov_unit` → `unit = instance.mandated_units.first()`, consistent with D-050's one-directional link. See addendum under D-051 below.

**Confirmed accurate, no action**: D-007 (allauth URL mounts), D-026 (legacy pages genuinely absent — cleanup decision, expected), D-029 (SVG-in-Images still correctly pending — `WAGTAILIMAGES_EXTENSIONS` not in `base.py`), D-045 (topic_key/PendingTopicRelationship correctly still not built), D-048/D-052 (renamed/deleted files confirmed absent as claimed).

**Not covered by this pass**: D-001–D-006, D-009–D-014, D-018–D-022, D-030–D-033, D-036–D-044, D-046–D-047, D-049, D-053–D-054 were not individually re-verified against code this round (status carried over as-is). Re-run the same method on these next.

---

## Audit Log — 2026-09-28

Scripted structural pass (`fix_decisions.py`). Corrected: index now lists every decision entry (D-031 and every entry after D-054 were missing); D-056's index row was labelled D-055 and sat inside pasted chat text (removed); stray line in D-038 removed; unterminated code fence in D-027 closed (original snippet lost); D-039/D-046 pointed to D-057 instead of D-059; D-035 cross-ref D-028 -> D-036; D-017 (`wt/cms/`) and D-015 (`DevBlock`) bodies now match the 2026-09-14 audit findings; non-standard entry headings aligned to `### D-xxx`.

**Guard**: run `python3 fix_decisions.py decisions.md --check` before committing; it fails on missing/duplicate index rows, unbalanced code fences per entry, leaked chat phrases, dangling D-xxx references, truncated status cells and one-sided "Supersedes" links.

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
- **Status**: ✅ Active (test)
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
- **Decision**: Page-level StreamBlock definitions (`ArticleBlock`, `PillarBlock`, `HomePageStoryBlock`, `DevBlock` (renamed from `DevPageBlock`, see D-026), etc.) live in `page_blocks.py`, not in `blocks.py`.
- **Rationale**: `blocks.py` contains reusable component blocks. `page_blocks.py` assembles them into page-specific StreamBlocks. Clear separation of concerns.

---

### D-016 — CTA Mutual Exclusivity

- **Date**: Mid project
- **Decision**: `CTABlock` uses `CTALinkMixin.clean()` to enforce: either `cta_page` OR `cta_url`, never both. Text required if either is set.
- **Rationale**: Prevents broken links. Editor must make an explicit choice.

---

### D-017 — URL Namespace

- **Date**: Project inception
- **Decision**: All backend URLs prefixed with `/wt/`: static at `/wt/static/`, media at `/wt/media/`, admin at `wt/cms/` (originally logged as `wt/admin/`; corrected per 2026-09-14 audit), API at `/wt/api/`.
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
# (snippet was cut off in the source file; original lost)
```

---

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

### D-031 — Page Tree Extraction Utility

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
**Status**: ✅ Confirmed deployed (verified 2026-09-14; originally logged 2026-08-03 as 'fix drafted, not yet deployed')
**Finding**: TopicPage detail views (and the /wt/api/nextjs/v1/taxonomy/-adjacent page_by_path calls hitting them) returned a 500/blank page. Production traceback:
  File ".../main/pages/topic_serializer.py", line 78, in get_group
      if obj.group:
  AttributeError: 'TopicPage' object has no attribute 'group'

Root cause: TopicPageSerializer (in main/pages/topic_serializer.py) defines a group SerializerMethodField and get_group() method referencing obj.group. The TopicPage model (main/pages/topic.py) has no group field or relation — likely a leftover from before D-026 (TaxonomyGroup/TaxonomyItem removal), never cleaned out of the serializer when TopicPage replaced them.

Fix: Remove group = serializers.SerializerMethodField(), the get_group() method, and 'group' from Meta.fields in TopicPageSerializer. No model change, no migration needed — group was never a real DB field.

Verification method: ast.parse() confirms syntax validity of the edited file; full confirmation requires the fix to be live through an actual Git-deployed build (see D-036 — in-place shell edits do not persist).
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

---

### D-039 — DecisionPage / DecisionIndexPage / GovUnitPage / GovUnitIndexPage Built

- **Date**: 2026-08-26
- **Status**: 🔄 Partial — core build complete, several fields/mechanisms still open (see below)
- **Thread**: (this conversation)
- **reference_number** → resolved by D-059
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
- **Status**: 🔄 Pending implementation — design settled, file-level fixes applied. Of the three bugs surfaced during verification: #1 (legal_ref M2M-timing) fixed 2026-09-15, #3 (autocomplete routing) resolved via D-047, #2 (GovUnitPage blank-page-on-publish) still open (see below).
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

1. **`DomainPage.clean()`'s `legal_ref` requirement surfaces as a raw, unhandled 500** instead of Wagtail's normal inline form error. Reproduced directly via shell: creating a non-folder `DomainPage` with no `legal_ref` throws `ValidationError` from `full_clean()`, uncaught. — **Confirmed 2026-09-15**: `add_child()` + `print(pk, legal_ref.count())` on a fresh `DomainPage` returned `pk=775`, `legal_ref rows=0` — the M2M-timing gap is real and reproducible on this instance, not just theoretical. `self.pk` is truthy immediately on insert; `legal_ref` isn't populated until a separate, later M2M write. **Fixed 2026-09-15** on both `DomainPage.clean()` and `PolicyPage.clean()`'s tier==1 branch (identical `self.pk and not self.legal_ref.exists()` pattern): guard changed to `self._state.adding` — `if not self.is_constitutional_level and not self._state.adding and not self.legal_ref.exists():` (Domain), `if not self._state.adding and not self.legal_ref.exists():` (Policy, tier==1). `policy.py` confirmed via grep post-edit; `domain.py` per user confirmation, same edit. Not yet re-tested against a live admin create — recommend confirming a Domain/Policy can be created and published successfully with `legal_ref` set before considering this fully closed.
2. **`GovUnitPage` publish produces a blank page in the browser despite the underlying save succeeding correctly** — reproduced as user-reported, but **not yet reproduced via direct shell** (`add_child` + `save_revision().publish()` completes with zero exception). This means the bug is not in the model/`clean()` layer, unlike bug #1. Root cause not identified — investigation was interrupted before completion. One lead worth checking first, not confirmed: D-028's synchronous revalidation call in `main/signals.py` fires on every publish and could plausibly blank the response post-save without affecting the DB write, matching the observed symptom, but this was never actually checked against this specific case.
3. **`wagtailautocomplete`'s admin AJAX endpoint is not registered in `urls.py`** — `AutocompletePanel` widgets (e.g. `RulePage.legal_ref`) have no backing search endpoint, so nothing is selectable. Fix identified, not yet applied: add `path("wt/cms/autocomplete/", include(wagtailautocomplete_admin_urls))`, matching the pattern from `wagtailautocomplete.urls.admin`. — **Resolved, see D-047 (2026-09-05)**: real root cause turned out to be URL *ordering*, not missing registration; the fix above alone didn't work until the path was also moved ahead of the Wagtail admin wildcard route. Confirmed via `urls.py` grep 2026-09-15: `path("wt/cms/autocomplete/", ...)` present ahead of `path("wt/cms/", include(wagtailadmin_urls))`.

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

---

### D-046 — Domain/Rule Citation Numbering: `display_order` Rank + `reference`

- **Date**: 2026-09-05
- **Status**: ⚠️ Superseded by D-059
- **Thread**: (this conversation)
- **Resolves**: the "`reference_number` generation" open item carried forward from D-039/D-040.

**Design**: `display_order` (`PositiveIntegerField`, gap-based `10/20/30…`) already existed on `RulePage`; added identically to `DomainPage` (migration `0226_domainpage_display_order_and_more`). The number shown in a citation is **not** the raw stored value — it's the 1-based rank of a page among same-type siblings after sorting by `display_order` (helper `_sibling_rank()` in `rule_serializer.py`, tie-broken by `pk`). `RulePageSerializer.get_reference()` walks `get_ancestors().type(DomainPage)`, skips any ancestor with `is_folder=True` (Constitution/Principles are not numbered), ranks each remaining ancestor plus the rule itself, and joins with `.`. Example: a rule under `domain-z → domain-e` (both real Domains) with 5 preceding sibling rules → `"3.2.5"`. A rule under a folder (e.g. an Article under Constitution) → bare rank only, e.g. `"3"`, since there's no meaningful domain digit to prepend.

**Confirmed working**:
- `RulePageSerializer.get_reference()` + `display_order` — live-tested via `page_by_path` API response: `"reference": "1.1"`, `"display_order": 10` returned correctly for a real rule.
- `DomainPage.display_order` field, migration, and admin panel — applied and confirmed via docker logs.

**Not yet confirmed** (blocked, not broken):
- `DomainPageSerializer.get_reference()` — written, never tested against real data.
- `get_registry_items()`'s batched per-item `reference`/`display_order` — a version was proposed to keep this to ~3 queries regardless of item count (batch-fetch ancestors/siblings once, rank in Python); unclear whether the batch version or the earlier single-item-rank version is what's actually deployed. The `"1"`/`"2"` bare numbers observed for `registry_items` under "another domain" are **not proof either way** — they're equally explained by a bug in `is_folder` data (see below).
- The `is_folder`-exemption logic itself, against a real Constitution article.
- A sibling set with genuinely different `display_order` values (everything tested so far is still at the default `10`) — needed to rule out "always returns rank 1" as a false positive.

**Blocking issue found**: the Domain titled "another domain" has `is_folder=True` checked, per the user: *"all domains besides constitution level are real domains."* This is very likely user/data error (a real Domain mistakenly flagged as a folder), not a code defect — but it must be corrected before `get_reference()` behavior can be verified on that branch of the tree, since a folder-flagged Domain is deliberately excluded from numbering by design.

**Open questions carried forward, not yet decided**:
- Whether "Principles" (in addition to "Constitution") should also default to `is_folder=True` — only Constitution was explicitly confirmed by the user.
- `RulePage.clean()` only enforces `legal_ref` at `tier=1`; broadening to all tiers was raised and explicitly deferred by the user pending "nested rule legal-ref" thinking.

---

### D-047 — `wagtailautocomplete`: URL-Ordering Bug Fixed; Tier-Filtering Still Open

- **Date**: 2026-09-05
- **Status**: 🔄 Pending decision on tier-filtering scope; core routing bug resolved and confirmed
- **Thread**: (this conversation)
- **Resolves**: bug #3 from D-040 ("`wagtailautocomplete`'s admin AJAX endpoint is not registered in `urls.py`").

**Root cause, confirmed via `django.urls.resolve()`, not inferred**: it was never a missing-registration issue after the first fix attempt — it was **list order** in `urls.py`. `path("wt/cms/", include(wagtailadmin_urls))` is registered before the autocomplete path, and Wagtail admin includes a wildcard catch-all (`route='wt/cms/.*/$'`, `wagtail.admin.views.home.default`) that structurally matches `wt/cms/autocomplete/search/` and wins the match, regardless of whether the autocomplete path exists further down the list. This directly contradicts an earlier assumption in this same conversation — stated then, now corrected — that Django always falls through to try subsequent top-level patterns after a nested-include failure; that's true only when the included urlconf's own patterns genuinely fail to match, not when a broader pattern (like a wildcard) matches first and "wins."

**Fix applied**: moved `path("wt/cms/autocomplete/", include(autocomplete_admin_urls))` to immediately *before* `path("wt/cms/", include(wagtailadmin_urls))` in `urls.py`. Confirmed via repeated `resolve('/wt/cms/autocomplete/search/')`: before the fix, resolved to `wagtail.admin.views.home.default`; after, resolves to `wagtail.admin.auth.decorated_view` (Wagtail's login-required wrapper around the correct view — expected, not a bug) with `route='wt/cms/autocomplete/search/'` matching exactly.

**Two other prerequisites also confirmed necessary and present**: `wagtailautocomplete` in `INSTALLED_APPS` (confirmed `True` via shell), and a server reload picking up model-level `AutocompletePanel` additions (confirmed via docker logs). All three were required together; fixing only one at a time produced no visible change, which cost significant debugging time.

**Confirmed working end-to-end**: `POST /wt/cms/autocomplete/search/` now returns real `200` responses with matching results; the widget genuinely binds a selected item into the underlying form field (confirmed via screenshot showing selected pills, not just a rendered dropdown).

**New issue surfaced, not yet fixed — confirmed via literal Django validation error**, not guessed: `DomainPage.legal_ref` (`limit_choices_to={"tier": 1}`) rejected a real selection with `"Select a valid choice. 674 is not one of the available choices."` The base `AutocompletePanel`/`filter_queryset()` search has no tier awareness at all — it searches all `RulePage` regardless of tier, so the widget lets an editor pick an invalid (tier-0) item, which Django's form validation then correctly rejects at save time. Two separate layers (search vs. save-time validation), only one of which is tier-aware.

**Proposed, not yet applied — pending a scope decision**: a `RulePage.autocomplete_custom_queryset_filter()` staticmethod (using the package's documented custom-filter hook) restricting search to `tier=1`. Flagged as a real design question, not a trivial patch: this same hook would apply globally to *every* `AutocompletePanel` targeting `RulePage` — including `RulePage.legal_ref` itself (self-referential, currently untiered) and `DecisionPage.authority_refs` — not just `DomainPage.legal_ref`. Making it field-specific instead of global would require request-context-aware logic, not a static tier filter. Awaiting user decision on scope before implementing.

**Also still open, unrelated to the routing fix**:
- `GovUnitPage.legal_ref` (FK to `DecisionPage`) — model/panel/serializer code written this session, **never opened or tested in the browser**; all verification so far has been on `DomainPage.legal_ref` only.
- Placeholder/bootstrap `DecisionPage`, to backfill existing `GovUnitPage` rows now that `legal_ref` is required — planned by the user, not yet created.

---


### D-048 — RulePage → PolicyPage Rename; Field Cleanup

- **Date**: 2026-09-09
- **Status**: ✅ Active
- **Thread**: (this conversation)
- **Supersedes**: `RulePage`'s field shape as documented in D-038.

**Decision**: `RulePage` renamed to `PolicyPage` (class, files `rule.py`→`policy.py`, `rule_serializer.py`→`policy_serializer.py`, `blocks/rule_blocks.py`→`blocks/policy_blocks.py`, plus `factories`/`tests` counterparts renamed — those two file *contents* were found already broken/unparseable pre-existing this session and left as-is, out of scope). `RuleIndexPage`→`PolicyIndexPage`, same treatment (`rule_index.py`→`policy_index.py`, etc.). Wagtail `RenameModel` migration used (not drop+recreate), preserving content-type identity.

**Field changes on `PolicyPage`**:
- `policy_type` (Policy/Procedure/Architecture Note/Guideline) — **removed**. `PolicyPage` now represents Policy only; the other three moved to `DecisionPage` (see D-049).
- `tier` — trimmed from 4 values to 3: `0 Constitutive / 1 Principle / 2 Rule` (dropped `3 — Rule (Legal Basis)`). Kept independent of `policy_type`'s old role — tier is purely a hierarchy-level axis now.
- `status` — **automated**. Previously a manually-editable field with 5 choices (draft/internal_review/published/deprecated/superseded); now computed in an overridden `save()` from `self.live` + `self.superseded_by`, down to 3 choices (draft/published/superseded). Removed from admin panels entirely.
- `translated_from`, `default_disclosure_state` — removed (unused, no logic depended on them).
- Standalone `change_reason` field — removed; the existing `RuleChangelogEntry` inline model (unchanged) is now the sole changelog mechanism.
- Help text added to `applies_to`, `audience_scope`, `jurisdiction`, `appealable`, `auto_detectable`, `tier` — clarifying purpose/distinction (e.g. `applies_to` = content type vs `audience_scope` = user group).

**Rationale**: `policy_type` and `tier` were being conflated by editors (unclear which of Guideline/Procedure/etc. belonged at which tier). Rather than force a tier restriction onto `policy_type`, the non-Policy subtypes were moved to a different, more appropriate host record (`DecisionPage`) that doesn't carry Policy's enforcement/tier machinery at all — see D-049 for why.

---

### D-049 — DecisionPage Absorbs Guideline / Procedure / Architecture Note

- **Date**: 2026-09-09
- **Status**: ✅ Active
- **Thread**: (this conversation)

**Decision**: `decision_type` gains three new values: `procedure`, `architecture_note`, `guideline`, alongside the existing `general`/`minutes`. These record types previously lived as `PolicyPage.policy_type` values (per D-038's implicit design and this session's earlier exploration) but were moved to `DecisionPage` because Policy's field set (sanctions, severity, bindingness, tier, `legal_ref` grounding) doesn't apply to them, and adding conditional-visibility logic to `PolicyPage` was judged worse than giving them a leaner, already-appropriate host.

**New field**: `explains_policy` — FK → `PolicyPage`, `on_delete=PROTECT`. Required via `clean()` only when `decision_type` is `guideline` or `procedure`; not used for `general`/`minutes`/`architecture_note`. Deliberately named differently from `PolicyPage.legal_ref` to avoid conflating "which Policy do I explain" with "grounding/authority chain" — two different relationships.

**Fields removed from `DecisionPage`**: `issuing_body` (was a stored FK → `GovUnitPage`; now a Python `@property` deriving the nearest `GovUnitPage` tree-ancestor — matches the existing derived-not-stored pattern used for Domain reference numbers, D-046), `reasons`, `alternatives_considered`, `objections_or_conflicts`, `decision_method`, `process_note`, `authority_refs` (and consequently the `affected_rules`/`AffectedRuleSerializer` usage dropped from the serializer — the underlying `DecisionRuleRelationship` model is explicitly **parked, not deleted**, to be revisited in a dedicated pass), all four implementation fields (`implementation_status/note/due_date/completed_date`).

**Fields automated**: `decision_date` — set to first-publish date in an overridden `save()`. `status` — computed from `self.live` + `superseded_by`/`revoked_by` (draft/current/superseded/revoked), removed from admin panels.

**Verification**: confirmed live via shell test — `issuing_body` property correctly resolved the nearest `GovUnitPage` ancestor ("Steering") on a real Decision nested three levels deep; `decision_date` correctly auto-populated on publish.

**Rationale**: This is a genuine departure from D-039/D-040's framing of Decision as strictly residual ("used where the act is genuinely a particular decision and no more specific record type applies") — a deliberate, explicit revision made this session after discussion, not an oversight. The user's stated reasoning: keeping Guideline/Procedure/Architecture Note on `PolicyPage` was producing a form with many fields irrelevant to those types; `DecisionPage`, once itself simplified (this same decision), is a cleaner-fitting host.

---

### D-050 — MandatePage Built; `created_gov_unit` Removed (One-Directional Link)

- **Date**: 2026-09-09
- **Status**: ✅ Active
- **Thread**: (this conversation)

**Decision**: New page type `MandatePage` (admin label "Mandate") — covers what D-039/D-040 discussed as future Appointment/Delegation record types, but as a **new page type** rather than folding into `DecisionPage.decision_type` (that path was considered and explicitly rejected for these two, unlike Guideline/Procedure/Architecture Note in D-049 — Delegation/Appointment have structurally distinct required fields — `created_gov_unit`/`person`+`role_title` — that don't fit the Decision shape).

**Fields**: `record_type` (delegation/appointment), `status` (active/revoked — **no draft state**, default changed to `active` mid-session after initially building it as `draft`), `legal_ref` (FK → `DecisionPage`, optional — the authorizing Decision, if any), `person`/`role_title` (required only for appointment), `start_date`/`end_date`, `governing_policy` (FK → `PolicyPage`, optional).

**`created_gov_unit` removed**: originally built as a FK → `GovUnitPage` (required for Delegation), this was removed once it was recognized as redundant with `GovUnitPage.legal_ref`, which already points at the Mandate that created it. **The relationship is now one-directional only** — a `GovUnitPage` points at its creating `MandatePage`; there is no field on `MandatePage` pointing back. The reverse relation (`mandated_units`, via `related_name`) is used where the link needs to be read from the Mandate's side (e.g. the revoke-cascade signal, see D-051).

**Consequence for validation**: `MandatePage.clean()`'s Delegation-specific check ("`created_gov_unit` required") was removed entirely, not replaced — there's no meaningful save-time check for "something points back at me," since a Delegation can legitimately exist before any GovUnit links to it (sequential creation across two separate pages is a valid intermediate state, confirmed by design discussion, not a gap).

**Tree position**: `parent_page_types = ["main.GovUnitPage", "main.DomainPage"]` — leaf (`subpage_types = []`).

---

### D-051 — GovUnitPage Deactivation Cascade; DomainPage Field Renames

- **Date**: 2026-09-09
- **Status**: ✅ Active
- **Thread**: (this conversation)

**`GovUnitPage` additions**:
- `is_active` (Boolean, default True) — automated, flipped by a signal (see below), not meant for manual editing.
- `deactivated_by` (FK → `MandatePage`, `on_delete=SET_NULL`) — automated, records which revoked Mandate caused the deactivation.
- `legal_ref` help text corrected — previously stated unconditionally required; now correctly notes the exemption for root/constitutional bodies (no `GovUnitPage` ancestor).

**Cascade signal** (`main/signals.py`, `deactivate_revoked_mandate_unit`): when a `MandatePage` with `record_type="delegation"` is saved with `status="revoked"`, every `GovUnitPage` in its `mandated_units` reverse relation (normally one, per D-050's one-directional link) is set `is_active=False`, `deactivated_by=<mandate>`, and republished — **recursively cascading through all descendant `GovUnitPage`s** (self-nested sub-units), each marked with the same originating Mandate, not an intermediate cause. Deliberately **not** cascaded automatically at a higher level than direct GovUnit descendants — matches the "reassign or cease together" language in the project's governance-records source doc, section 11.

**Verified live**: constructed a test Delegation→GovUnit→grandchild-GovUnit chain, revoked the Delegation, confirmed both the direct unit and its grandchild flipped `is_active=False` with the same `deactivated_by` id, and a sibling body (linked via a different, non-revoked Delegation) remained untouched. Three chained `page_published` signal fires (Delegation→unit→grandchild) completed without error or timeout — the "publish triggers publish" risk flagged back in D-040/D-028 is **confirmed safe in this specific case**, not just theorized.

**2026-09-14 addendum**: the "Verified live" test above could not have exercised the code as it actually shipped — `deactivate_revoked_mandate_unit` in `signals.py` read `instance.created_gov_unit`, an attribute that does not exist on `MandatePage` (confirmed against the live model file), instead of the `mandated_units` reverse relation this decision specifies. Any real revoke would have hit `AttributeError` and the cascade would not have run. Fixed in `signals.py`: `unit = instance.created_gov_unit` → `unit = instance.mandated_units.first()`. Re-running the test tree from D-054 against this corrected line is recommended before trusting a production revoke.

**`DomainPage` changes**:
- `subtitle` → renamed `intro` (data loss accepted — field was empty on all existing rows at time of rename, confirmed by user).
- `is_folder` → renamed `is_constitutional_level` (same field, same behavior, renamed for clarity per user request; existing `True` flags were lost in the migration since Django detected it as drop+add rather than a true rename — user confirmed acceptable, test tree was rebuilt fresh afterward). Moved from `content_panels` to `settings_panels` only — expected to be set once at creation and rarely revisited.
- New `notes` field (TextField, blank, admin-only) — freeform remarks, not published.
- All downstream references updated: `clean()`, `rule_serializer.py`/`policy_serializer.py`'s `get_reference()`, `domain_serializer.py` (3 usages), `rule_index_serializer.py`/`policy_index_serializer.py`.

---

### D-052 — DecisionIndexPage Source Files Removed

- **Date**: 2026-09-09
- **Status**: ✅ Active
- **Thread**: (this conversation)
- **Corrects**: D-040's claim that `DecisionIndexPage`/`DecisionIndexPageSerializer` were "removed entirely."

**Finding**: D-040 documented `DecisionIndexPage` as fully removed. This was only true at the **database schema level** (migration `0225` did drop the table). The actual source files — `main/pages/gov/decision_index.py` and `decision_index_serializer.py` — were left on disk, unreferenced by any other file, confirmed via project-wide grep before deletion.

**Action**: both files deleted this session. No migration impact (schema was already correct); pure dead-code removal.

**Rationale for the correction**: worth recording explicitly since it demonstrates a real gap between "documented as done" and "actually done" — future sessions referencing D-040 should not assume file-level cleanup happened just because the decisions log said "removed entirely."

---

### D-053 — Migration Pitfalls During the PolicyPage Rename

- **Date**: 2026-09-09
- **Status**: ✅ Resolved
- **Thread**: (this conversation)

Two distinct, non-obvious failure modes were hit and resolved while renaming `RulePage`→`PolicyPage`, worth documenting since either could recur on a future rename:

**1. Frozen `default=` callable imports.** Several historical migrations (`0214`, `0219`, `0230`) had frozen a **direct Python import** of the model module (`import main.pages.gov.rule`) to reference default-value callables (`default_applies_to`, `default_audience_scope`, `default_jurisdiction`) used on JSONFields — rather than Django's usual string-based lazy resolution. Renaming the module broke these with `ModuleNotFoundError` at `makemigrations` time, since the import path no longer existed. **Fix**: edited the three affected migration files directly, updating the import statement and every `main.pages.gov.rule.default_*` call site to `main.pages.gov.policy.default_*`. This is a different mechanism from #2 below — a literal Python import, not a Wagtail-internal deferred string reference.

**2. Frozen `PageChooserBlock(page_type=...)` string surviving in an old migration.** A `StreamField` migration from long before this session (`0213`) had a block definition frozen with `page_type=["main.RulePage"]`. Unlike ordinary FK `to="main.RulePage"` references (which Wagtail/Django resolve dynamically and update cleanly on rename), Wagtail's `StreamField`/block deconstruction machinery calls `resolve_model_string()` on this value **every time migration state is recalculated** — including for historical, already-applied migrations, not just the new one being generated. Once `RulePage` no longer existed at all, this raised `LookupError: App 'main' doesn't have a 'RulePage' model` during `makemigrations`, originating from deep inside Wagtail's `field_block.py`, not from anything in `0213` failing to *apply* — it failed to even be *loaded*. **Fix**: edited the single line in `0213` directly, `page_type=["main.RulePage"]` → `page_type=["main.PolicyPage"]`.

**General lesson for future renames**: a source-code grep for the old class name is **not sufficient** on its own — frozen migration content (direct imports for defaults, and StreamField block `page_type=`/model-string arguments) must also be checked. Both pitfalls here were only surfaced by actually running `makemigrations` and reading the traceback, not by static grep, since grep for `RulePage` in `--exclude-dir=migrations` mode (used throughout this session for source files) necessarily misses migration-internal content by design.

---

### D-054 — Governance Tree Rebuilt and Re-Validated Post-Rename

- **Date**: 2026-09-09
- **Status**: ✅ Confirmed
- **Thread**: (this conversation)

**Decision**: Full test tree (Governance → Public Registry/Bodies and Groups → Constitution/Council/Steering → Domains/Policies/Decisions/Mandates, plus a new Guideline and Appointment) rebuilt from scratch against the post-D-048–D-051 model shapes, and 10 edge-case validations re-run and confirmed passing: Tier-1 Policy without `legal_ref`, non-root GovUnit without `legal_ref`, duplicate GovUnit `code`, Appointment without `person`/`role_title`, Delegation with no extra fields (now correctly succeeds — no `created_gov_unit` check per D-050), Guideline/Procedure without `explains_policy`, Architecture Note without `explains_policy` (correctly succeeds — no requirement), `PolicyPage.status` auto-set to "published" on publish, `DecisionPage.decision_date` auto-set on publish.

**Note on the deletion step required to rebuild**: deleting the prior tree required clearing `PROTECT`-guarded FKs (`GovUnitPage.legal_ref`/`deactivated_by`, `MandatePage.legal_ref`/`governing_policy`/`person`, `DecisionPage.explains_policy`/`superseded_by`/`revoked_by`, `PolicyPage.superseded_by`) via bulk `.update(...)` before a bulk `.delete()` per model — Wagtail's normal `page.delete()`/treebeard cascade path failed with `ProtectedError` even when deleting top-level pages first, because sibling `GovUnitPage`s at the same tree level held `PROTECT`ed references to `MandatePage`s that a naive top-down delete order didn't account for. Worth remembering as the standard cleanup pattern for this tree going forward, rather than re-deriving it each time.

### D-055 — `Page.clean()` Does Not Block Wagtail's Publish-on-Create Path; Use Form-Level `clean()` for Required-Field Enforcement

- **Date**: 2026-09-16
- **Status**: ✅ Resolved — all four instances found and fixed
- **Thread**: (this conversation)

**Decision**: Cross-field required-field validation on a Page model (e.g. "field X is required unless flag Y is set") must be implemented in a `base_form_class` (`WagtailAdminPageForm.clean()`), not in the model's own `clean()` method — for any page type reachable via Wagtail's admin "create and publish" flow, not just the one this was first found on.

**What happened**: `GovUnitPage.clean()` raised `ValidationError` when `legal_ref` was empty and `is_constitutional_level` was `False`, exactly as intended when tested via `full_clean()` in a script. But in the live admin, creating a new `GovUnitPage` and clicking **Publish** (not "Save Draft") let the save through with the invalid state — no `legal_ref`, no error shown — while **Save Draft** on the same data correctly raised the error inline. The page row was created either way.

**Root cause**: Wagtail's create-with-publish view (`wagtail.admin.views.pages.create.CreateView`) inserts the page row into the database first, then calls `full_clean()` — and on this path, a raised `ValidationError` isn't caught and surfaced as an inline form error the way it is on the `WagtailAdminPageForm`-mediated Save Draft path. It instead propagates as an uncaught `ValidationError` at the Django level (visible in the local Werkzeug/debug traceback as raised from `full_clean()` inside `CreateView`), producing a blank/broken response — while the row from the initial insert is left behind in the database, already invalid. Model-level `clean()` is therefore **not a reliable gate** on this specific Wagtail flow, even though it behaves correctly under direct `full_clean()` calls (e.g. from a script) and under the Save Draft path.

**Fix**: move the cross-field check out of the model's `clean()` and into a `WagtailAdminPageForm` subclass's `clean()`, wired up via `base_form_class` on the page model:

```python
class GovUnitPageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get("is_constitutional_level") and not cleaned_data.get("legal_ref"):
            self.add_error(
                "legal_ref",
                _("Required — every non-constitutional Governmental Unit must reference its Delegation Act.")
            )
        return cleaned_data


class GovUnitPage(HeadlessPreviewMixin, BasePage):
    base_form_class = GovUnitPageForm
    ...
```

Form-level `clean()` runs *before* the page row is inserted, on both Publish and Save Draft, and surfaces as a normal inline field error either way — no orphaned invalid rows, no broken response. The model's own `clean()` is left in place only for checks that don't need this guarantee (e.g. `GovUnitPage`'s `code`-uniqueness check, which doesn't have this failure mode since it isn't reachable via the same allow-through path — worth re-confirming if similar symptoms ever appear elsewhere).

**Known other instances of the same pattern — confirmed and fixed too**: `DomainPage.clean()`, `DecisionPage.clean()`, and `MandatePage.clean()` all had the identical shape (a cross-field required check raised from model-level `clean()`). All three were moved to the same `base_form_class`/form-level `clean()` pattern and verified via a local script that instantiates each model's real admin form class (`get_edit_handler().get_form_class()` — the same class `CreateView` uses) and drives it through both the blocking case and the exempting case:

- `DomainPage`: `legal_ref` required unless `is_constitutional_level` — blocks correctly; exempt case passes.
- `DecisionPage`: `explains_policy` required for `decision_type` in (`guideline`, `procedure`) — blocks correctly; `general` type passes without it.
- `MandatePage`: `person`/`role_title` required when `record_type == "appointment"` — blocks correctly; `delegation` type passes without them.

All 6 cases (3 models × blocking/exempting) returned the expected result with zero orphaned page rows.

**Also audited, not yet acted on**: `PolicyPage.clean()` has a similar-shaped Tier-1 `legal_ref` check, but it's gated behind `if self.pk`, so it can never fire on initial creation (only on a later edit) — meaning it isn't provably exposed to this bug the way the other four were, but relies on that pk-gate as an accidental safety net rather than a deliberate one. Worth moving to the same form-level pattern for consistency, not yet done. `topic_graph.py`'s `TopicRelation.clean()` was also checked — it's a plain Django model, not a `Page`, so the confirmed root cause (specific to `wagtail.admin.views.pages.create.CreateView`'s save ordering) doesn't apply to it directly; not flagged as broken, but its actual edit path (snippet CRUD vs. `InlinePanel` formset) wasn't independently traced.

**General lesson for future page-model validation**: any `ValidationError` raised from a Page model's `clean()` that depends on more than one field (i.e. isn't naturally caught by a single field's own `blank=False`) should be treated as a form-level concern by default — implement it in a `base_form_class`, and reserve model-level `clean()` for checks that have been specifically confirmed to work across *all* the admin's save paths (Publish, Save Draft, and any scripted `full_clean()`/`save_revision().publish()` usage), not just the one path it happened to be tested against.

**Cleanup required alongside this fix**: orphaned invalid page rows created by the broken path must be deleted, not left in place — e.g. local id 776 ("abc" under a `GovUnitPage`) and production id 677 (an invalid Spokesperson Office attempt), both created via Publish with a validation state that should have blocked them.

---

### D-056 — SpecificationPage / InitiativePage / SpecificationIndexPage

- **Date**: 2026-09-18
- **Status**: ✅ Active
- **Thread**: https://claude.ai/chat/b8b029d1-e834-48b5-9a26-2451f4f59025

**Decision**: New page types `SpecificationPage` and `InitiativePage`, kept as **two separate types**, not folded into `DecisionPage.decision_type` (same reasoning as D-050's Mandate decision, not D-049's Guideline/Procedure/Architecture Note merge — `InitiativePage.sequence`/`dependencies` and the parent/child Specification→Initiative structure are structurally distinct from a Decision's shape, not just a labeling difference).

**Purpose**: Represents a desired capability/outcome Fommes has decided is worth pursuing, distinct from the governance/technical mechanisms that implement it — modeled after Wikimedia Movement Strategy's Recommendation→Initiative split and W3C's specification/implementation separation. Not limited to governance use (self-governance capability, member-environment capability, scaling capability, etc.).

**Fields — `SpecificationPage`**: `summary`, `body`, `status` (draft/proposed/adopted/on_hold/superseded/completed — **not automated**, plain editable field, unlike `DecisionPage.status`/`PolicyPage.status`), `priority` (critical/high/normal/later), `legal_refs` (M2M → `DecisionPage`, the adopting Decision(s)), `status_ref` (FK → `DecisionPage`, the Decision responsible for the current status, if any), `supersedes` (self FK).

**Fields — `InitiativePage`**: same shape plus `sequence` (optional int) and `dependencies` (self M2M, `symmetrical=False` — "A depends on B" isn't reciprocal). `status` adds `active` on top of Specification's choices.

**Relationship fields kept as plain `ManyToManyField`, not a snippet**: unlike `DecisionPolicyRelationship` (which needs a snippet because it carries its own `relationship_type`/`note` data), "this Decision adopted this Specification" has no extra attributes — untyped M2M is sufficient. Establishes the general rule going forward: snippet only when the relationship itself carries data; plain M2M (see also `DecisionPage.attachments`) otherwise.

**Tree position**: `SpecificationIndexPage` (`max_count_per_parent = 1`, not `max_count` — see below) is a child of `GovUnitPage`, sibling to `PolicyIndexPage`'s role; `SpecificationPage` is a child of `SpecificationIndexPage`; `InitiativePage` is a leaf child of `SpecificationPage` (`subpage_types = []`). `GovUnitPage.subpage_types` updated to include `SpecificationIndexPage`.

**`max_count` vs `max_count_per_parent` — real bug caught before deploy**: `PolicyIndexPage.max_count = 1` was found, via live shell check (`PolicyIndexPage.objects.live().count()` → 1 across the whole site), to be restricting Policy indexes to **one site-wide**, not one per `GovUnitPage` as intended — `max_count` is a site-wide cap in Wagtail; `max_count_per_parent` is the per-parent one. `SpecificationIndexPage` was built correctly with `max_count_per_parent = 1` from the start. **`PolicyIndexPage`'s existing `max_count = 1` was left unchanged** — flagged, not fixed, since correcting it affects live Policy-index behavior across all units and wasn't part of this session's scope; worth a deliberate look before any `GovUnitPage` besides the first ever needs its own Policy index.

**Verified live**: shell-tested against real `GovUnitPage` id=751 ("Steering") inside a `transaction.atomic()` block that raised to force rollback — created the full chain (Index→Specification→Initiative), confirmed `can_create_at()` gating, correct parent/child tree shape at each level, `InitiativePage`'s empty `subpage_types` holding as a true leaf, and confirmed via a follow-up existence check that the rollback left no residual pages (id=782–784 did not persist).

**Explicitly deferred, not decided**:
- **Decision↔Specification/Initiative status automation** — no signal equivalent to D-051's Mandate-revoke→`GovUnitPage.is_active` cascade was built. If a Decision referenced via `legal_refs`/`status_ref` is later superseded or revoked, `SpecificationPage.status`/`InitiativePage.status` do **not** change automatically; it's a manual edit. Not built because the mapping is ambiguous (six-valued status vs. Mandate's binary active/revoked) and wasn't specified — left as a future decision if/when needed, not an oversight.
- **A dedicated Decision↔Mandate relationship type** — user noted this may be added later; current model (`MandatePage.legal_ref` as a plain optional FK) stays as-is for now.


### D-057 — General-Purpose JSON Page/Relationship Importer

- **Date**: 2026-09-18
- **Status**: 🔶 In progress (tested locally as a stdin script; not yet a
  management command, not yet run against production)
- **Thread**: https://claude.ai/chat/6109d412-7496-4f7b-bd64-2d9c186272e1

**Decision**: Built one model-agnostic import script instead of a script
per page type. Field routing (plain vs. FK/M2M vs. RichTextField) is
derived at runtime from each model's real Django field definitions via
`model_cls._meta.get_field()` — no hand-maintained per-model field list to
go stale. Covers two JSON sections: `pages` (create/update any BasePage
subclass registered in the `main` app) and `relationships` (create rows on
any model with FK fields to pages, e.g. `TopicRelationship`, generalized
from the existing production `import_topics.py` pattern).

**Current location** (not yet committed to git):
- `src/scripts/tmp/import_pages.py` — the importer
- `src/scripts/tmp/import.json` — current test payload
- `src/scripts/tmp/import_output.txt` — importer's own run log (written
  each run)

**Run pattern**: `docker-compose exec -T python python manage.py shell 
src/scripts/tmp/import_pages.py` — deliberately a stdin script, not a
management command, matching D-021/D-031/D-043's existing
`manage.py shell <` convention, and per explicit instruction not to
register it as a command until it's proven out.

**Key design choices**:
- Whole batch runs inside one `transaction.atomic()`; `COMMIT = False`
  (top of file) rolls everything back and only logs what would have
  happened — same code path as a real run, not a simulated one.
- `PUBLISH = False` by default — pages created as drafts (`live=False`)
  unless explicitly set.
- Fail-fast: any validation error or any Wagtail/model `clean()` error
  aborts the whole batch, nothing partial is written. Chosen over the
  topic script's skip-and-continue style since no preference was stated
  and this suits governance/legal content better — flagged as a
  reversible choice, not settled doctrine.
- `parent_ref` (tree placement) resolves single-pass, parent before
  child, by design — not a limitation to fix, a simplifying constraint
  matching how content projects naturally order a page tree.
- `client_key` (relation content, both in `pages[].fields` and
  `relationships[].fields`) resolves in a second pass after all pages
  exist, so forward references are fine there.

**Verified so far**: dry run against local DB, 7-page batch (DomainPage +
DecisionPage), real Wagtail validation errors (duplicate slug, duplicate
title) surfaced and fixed via JSON edits, not script edits.

**Not yet verified**: `relationships` section (0 relation rows exercised
against DB so far), `action: "update"` path, `--publish`/live-page
creation, `full_clean()`-triggered `clean()` on a model that actually has
conditional requirements (e.g. `DomainPage.clean()`'s `legal_ref`
requirement).

**Open**: whether/when to promote this to a real management command or a
production deploy script — explicitly deferred until confidence is
higher.


### D-058 — PowerShell → Render: quick command guide

- **Status**: ✅ Active

Run these from your local project root:

```text
PS C:\Users\yrfri\pycharmProjects\fommes>
```

**1. Open Render shell**

```powershell
ssh render
```

**2. Copy one file to Render**

```powershell
scp src/scripts/tmp/dummy.py render:/opt/render/project/src/src/scripts/
```

**3. Copy several files in one connection**

```powershell
scp src/scripts/tmp/import_pages.py src/scripts/tmp/import.json render:/opt/render/project/src/src/scripts/
```

General form:

```powershell
scp FILE1 FILE2 FILE3 render:/opt/render/project/src/DESTINATION/
```

**4. Run a Python script directly on Render**

```powershell
ssh render "cd src && python scripts/dummy.py"
```

**5. Run a Django management command**

```powershell
ssh render "cd src && python manage.py COMMAND"
```

Example:

```powershell
ssh render "cd src && python manage.py show_branch_tree --slug governance"
```

**Typical copy → run workflow**

```powershell
scp src/scripts/tmp/import_pages.py src/scripts/tmp/import.json render:/opt/render/project/src/src/scripts/
ssh render "cd src && python scripts/import_pages.py"
```

This lets you **copy and run from PowerShell without manually logging into and out of Render**.

---

### D-059 — Stored Permanent Numbering: `BODY-TYPE-CHAIN` Codes for All Governance Records

- **Date**: 2026-09-18
- **Status**: ✅ Deployed and verified in production (confirmed via SSH `prod_check.py`, 2026-09-18)
- **Thread**: (this conversation)
- **Supersedes**: D-046 (derived sibling-rank numbering). **Resolves**: the `reference_number` open item from D-039/D-040 for Decisions.

**Decision**: Every numbered governance page carries a **stored, permanent `number`**, assigned once at first publish, never changed, never reused. Its citation code is built from stored numbers: `BODY-TYPE-CHAIN`.

| Type | Code | Number counts per |
|---|---|---|
| Domain | `MANAS-DOM-1.2` | parent (folders unnumbered, skipped in chains) |
| Policy | `MANAS-P-1.2.4` | parent Domain |
| Decision | `MANAS-D-12` | body (nearest `GovUnitPage`) |
| Mandate | `MANAS-M-3` | body |
| Specification | `MANAS-S-1` | body |
| Initiative | `MANAS-I-1.3` | specification (spec number + own number) |

No year, no zero padding. Pages with no `GovUnitPage` ancestor (e.g. Constitution) have no `BODY-` prefix. `display_order` no longer affects codes (now inert; candidate for removal).

**Mechanism** (`main/pages/gov/numbering.py`): `NumberedPageMixin` (abstract; `number_kind`, `number_scope` = `parent`|`body`) + `ReferenceCounter` table (`scope`, `last_value`; `select_for_update`), so a deleted page's number is never reissued. Rules that matter:
- The **database value is authoritative in `save()`**: a stale revision (saved before numbering, or before first publish) must not wipe or re-issue a number. Verified by mutation test (without the guard, publishing an old revision renumbered 5 → 6).
- `exclude_fields_in_copy = ["number"]`: a copied page gets a fresh number in its own scope.
- A translation/alias takes the number of its source (shared `translation_key`), so a page has the same code in every locale.
- `unique=True` deliberately **not** used (D-042); uniqueness lives in the counter table.

**Backfill** (migrations `0239`–`0242`): existing live/ever-published pages numbered per scope — Domain/Policy by `(display_order, pk)`, Decision by `(decision_date, pk)`, others by `pk`; translations harmonised to their source; counters set to the highest number in use. Never-published drafts stay unnumbered until first publish. Domain codes may differ once from the old derived ones (folder siblings no longer count).

**Verified locally**: migrations applied on the docker Postgres DB; read-only state check clean (no duplicates, no unnumbered live pages); rolled-back scenario suite passes (numbering per parent/body, folders, drafts, stale revisions, no reuse, copy, translation, initiative chain, registry). Also verified in a scratch Wagtail 6.1.3 project, including mutation tests of each safeguard.

**API impact**: `reference` format changes (`MANAS-1.2.4` → `MANAS-P-1.2.4`); a folder Domain's `reference` is now `null`; new `number` field on Policy/Domain/Decision/Mandate/Specification/Initiative; `registry_items` entries carry `number`/`reference` (Decisions also `decision_date`).

**Known limitations / deferred**:
- Moving a page to a different parent does **not** renumber it — possible duplicate codes; also changes its prefix/chain (body code and domain chain are derived from position, not frozen).
- Concurrent-publish behaviour tested single-threaded only.
- No read-only `number` panel in the admin yet (FieldPanel `read_only=True` is available in Wagtail 6.1).
- Decision list ordering (by date) left to the frontend.
- `_sibling_rank` / `_gov_unit_code` in `policy_serializer.py` are now dead code; still present, not yet removed.

**D-059 addendum (2026-09-18)**: pages with no `GovUnitPage` ancestor had only a bare `P-n` code, so policies in different foundational folders collided (`P-3` in Constitution, Social Contract and Stewardship Agreement). Fixed without a new field: with no body, the code is prefixed by the top folder's slug in upper case (`CONSTITUTION-P-3`). Derived at read time, so no migration. Renaming a folder's slug changes every code under it.


---

### D-060 — Wagtail User Guide Forking Scope

- **Date**: 2026-09-23
- **Status**: ✅ Adopted

**Decision**

This workstream has one responsibility:

> **Create and maintain the mechanism for extracting/forking the official Wagtail User Guide into the Fommes documentation structure.**

It does **not** determine Fommes documentation content, page types, components, governance semantics, or backend capabilities.

**Source**

The upstream source is the official Wagtail User Guide repository:

`wagtail/guide`

The extraction mechanism must preserve enough source information to identify exactly which upstream revision was used.

**Extraction pipeline**

```text
Official Wagtail User Guide
        ↓
fetch / clone
        ↓
pin source revision
        ↓
extract source documents
        ↓
normalize source material
        ↓
map selected material through a Fommes-controlled manifest
        ↓
write into the Fommes documentation source structure
```

**Implementation**

The first utility will be:

`src/scripts/documentation/fetch_wagtail_guide.py`

Its responsibility is limited to:

1. Fetch or clone the official Wagtail User Guide.
2. Update the local upstream copy when requested.
3. Allow selection of an upstream tag, branch, or commit.
4. Record the exact commit SHA used.
5. Locate the upstream guide source documents.
6. Produce a machine-readable inventory of those documents.

The fetch script must **not** rewrite, summarize, interpret, or adapt the documentation.

A subsequent extraction/mapping step will use the resulting upstream source and inventory to fork selected Wagtail guidance into the Fommes documentation structure.

**Version principle**

Do not assume that the Wagtail User Guide has a release/tag corresponding exactly to the installed Wagtail package version.

The extraction process must therefore record the actual upstream guide revision used rather than infer it from the Fommes Wagtail version.

**Boundary**

This workstream does **not**:

* inventory the Fommes backend;
* determine which Fommes page types exist;
* determine which blocks or fields Fommes exposes;
* explain when Fommes objects or components should be used;
* generate Fommes backend reference documentation;
* redesign the Administrator Guide architecture;
* decide Fommes governance or permission semantics.

Those concerns belong to their respective documentation workstreams.

**Immediate next step**

Implement `fetch_wagtail_guide.py` and use its output to inspect the upstream Wagtail User Guide structure before designing the extraction/mapping script.

---

### D-061 — Documentation Subsystem Owns Its Detailed Decision Log

- **Date:** 2026-09-23
- **Status:** ✅ Active
- **Related:** D-060

**Decision:** Documentation-specific architecture and maintenance decisions are maintained in:

`src/documentation/decisions.md`

The central decision log remains authoritative for system-wide and backend decisions. Detailed decisions concerning documentation composition, source ownership, extraction/adaptation workflows, review mechanisms and documentation-specific automation belong to the documentation decision log and should not be duplicated here.

Documentation decisions may reference central decisions where the documentation implementation depends on a broader system decision.

This establishes `src/documentation/decisions.md` as the canonical decision history for the documentation subsystem.

*Last updated: 2026-09-28*


## Index rows (append after the last row in the index table)



---

## What changed from the earlier draft, and why

The draft given earlier (D-062–D-066) was written against `AuthorPage`/
`AuthorsPage`, which was the live model at the time. Mid-session you
renamed these to `MemberPage`/`MembersIndexPage`, and several more steps
happened after the draft (the broad `Members` page-permission rows were
actually deleted, the signal was actually patched, six real users were
actually backfilled). A reader opening the old draft after the rename
would hit page titles, class names and "pending" statuses that no longer
match the code — that mismatch, not the content itself, is the likely
source of confusion for another instance picking this up cold.

This revision:
- Uses `MemberPage`/`MembersIndexPage` throughout, with the old names
  noted once for history.
- Separates **confirmed-via-shell-or-diff** facts from **assumed/expected**
  ones, and says so explicitly rather than using soft words like
  "probably".
- Gives the exact current file contents for the two files this feature
  depends on, so a future reader doesn't have to reconstruct them from
  a chat transcript.
- States precisely which users were fixed, which are still open, and
  why, with their database IDs.
- Replaces D-064/D-065's "pending" status with what's actually true now.
- Adds D-067 for the locale-aware follow-up that's about to start, kept
  separate so it doesn't get tangled with what's already working.

Use this file in place of the D-062–D-066 block from the earlier draft —
same index slots, corrected bodies.

---

## Index rows (replace the D-062–D-066 rows from the earlier draft with these)

```
| D-062 | Admin | Wagtail admin customization playbook: what worked, what didn't, how to test and revert safely | ✅ Active |
| D-063 | Admin | Pages fly-out root is derived from page permissions (`explorable_root_instance`), not a setting | ✅ Confirmed (Wagtail 6.1.3) |
| D-064 | Auth | Members-only redirect to own MemberPage: `RedirectMembersToOwnPageMiddleware` | 🔄 Loaded; end-to-end redirect test still not recorded |
| D-065 | Auth | Per-member permission group (`member-own-<user.pk>`) scopes the Pages fly-out to the member's own MemberPage; wired into registration | ✅ Active for single-locale members; known gap for multi-locale members (see D-067) |
| D-066 | Admin | Dashboard page count scoped to the member's own subtree | 🔍 Open — not designed |
| D-070 | Admin | Members can reach the dashboard: sidebar "Dashboard" link + site name for the welcome line | ✅ Working locally; production site name still to set |
```

---

### D-062 — Wagtail Admin Customization: What Worked, What Didn't, and How to Test and Revert Safely

*(Unchanged from the earlier draft — no model names in this entry, nothing to correct.)*

- **Date**: 2026-09-28
- **Status**: ✅ Active (reference / playbook)
- **Thread**: (this conversation)

**Why this exists**: Several hours were lost on admin tweaks that looked simple (a redirect, a menu item, a colour). This entry records the environment facts, the pitfalls, and the method that finally worked, so the next admin change starts from here instead of from scratch.

**Environment facts (verified)**:
- Wagtail **6.1.3**, Django 5.0.7, container `fommes-python-1`, code at `/home/app/web`, local admin at `http://localhost:8081/wt/cms/`, settings module `teki.settings.local`.
- Central hooks live in `src/teki/wagtail_hooks.py`. The documentation app has its own `src/documentation/wagtail_hooks.py` — **not to be touched** by member/permission work. All revert commands were path-scoped (`git checkout -- <one file>`) so the documentation tree and other modified files were never affected.
- `runserver` auto-reloads when `wagtail_hooks.py` or `settings/base.py` is saved (logs show "…changed, reloading"). `docker-compose restart python` also re-runs the entrypoint (migrations, collectstatic, ~6–7 s) and is normally unnecessary.

**What worked**:
- Registering a menu item through `@hooks.register('register_admin_menu_item')` returning `wagtail.admin.menu.MenuItem(...)`. A test item ("Connection Test") appeared in the sidebar after the reload, proving the hook → admin pipeline works on this instance.
- Filtering the menu by name inside `construct_main_menu` (`menu_items[:] = [i for i in menu_items if i.name != "explorer"]`). Wagtail's docs say the callable must modify the list **in place**.
- Django middleware placed directly after `AuthenticationMiddleware` in `MIDDLEWARE` (see D-064).

**What did not work / pitfalls**:
1. **CSS injection via `insert_global_admin_css`**: a test rule on `.sidebar-main` produced no visible change even after Ctrl+Shift+R. The real selector for the Wagtail 6.1 sidebar background was never identified. Do not guess selectors — inspect the element in the browser first.
2. **Replacing "Pages" with a plain `MenuItem` ("My page")**: works as a link to `wagtailadmin_explore` for the member's page, but the fly-out tree is lost. "Pages" is a special `ExplorerMenuItem` that renders `PageExplorerMenuItemComponent`; a plain `MenuItem` is only a link. Rejected and reverted (see D-063).
3. **Items appended in `construct_main_menu`** do not get their `is_shown` check applied (Wagtail docs). Prefer `register_admin_menu_item` for additions.
4. **Searching for loose sidebar `.scss`/`.css` files** in the container returns nothing — Wagtail's admin CSS is bundled/compiled. Not a way to find selectors.

**Method that works (follow this order)**:
1. **Read the installed source, not upstream `main`.** `docker-compose exec python python manage.py shell -c "import inspect; import wagtail.admin.wagtail_hooks as m; print(inspect.getsource(m.ExplorerMenuItem))"`. A plain `python -c` fails with `AppRegistryNotReady` — always go through `manage.py shell`.
2. **Keep experiments uncommitted and in one appended block.** Before reverting run `git diff <file>` and confirm the diff contains only that block, then `git checkout -- <file>`, then check `git diff --stat <file>` is empty and `docker-compose logs --tail=15 python` shows a clean reload.
3. **Verify with more than the browser**: (a) shell, e.g. `PagePermissionPolicy().explorable_root_instance(user)`; (b) Django test client — `Client(HTTP_HOST='localhost')`, `force_login(user)`, `get('/wt/cms/')`, print `status_code` and `Location`; (c) the browser (private window for a second user); (d) `docker-compose logs`.
4. **Paste one shell block at a time.** Pasting several heredocs while a command was still running garbled terminal input more than once this session. After writing any file: `cat -n <file>` and `docker-compose exec python python -m py_compile <path relative to /home/app/web>` — and if an assertion/patch script reports an error but a following `cat -n`/`git diff` shows the file is actually correct, trust the direct file read over the script's own error message; re-verify with `cat -n` rather than assuming the patch failed.
5. **Single-line edits with `sed -i` worked** when followed by `grep -n` / `git diff` to confirm exactly one line changed. For anything larger, rewrite the whole file with one heredoc.
6. **Tooling limit**: Claude cannot reach the local admin, containers or browser. The loop is always: Claude writes → you apply through WSL → you report shell output, logs or a screenshot.

**Data-loss guardrail**: before deleting any permission or group rows, print them and store them in the decision log.

---

### D-063 — Pages Fly-Out Root Is Derived From Page Permissions, Not a Setting

*(Unchanged from the earlier draft — findings are about Wagtail internals, not this project's model names.)*

- **Date**: 2026-09-28
- **Status**: ✅ Confirmed on Wagtail 6.1.3 (source read + shell + browser)
- **Thread**: (this conversation)

**Finding**: In `wagtail/admin/wagtail_hooks.py` (6.1.3), `ExplorerMenuItem.get_context()` and `render_component()` both compute `start_page = page_permission_policy.explorable_root_instance(request.user)` and pass `start_page.id` to `PageExplorerMenuItemComponent`. The sidebar "Pages" root is therefore the **highest common ancestor of the pages on which the user holds page permissions**. There is no per-user or per-menu setting.

**Options considered**:
- **A — per-member group with page permissions on the member's own page only (chosen; see D-065).** Wagtail-native, no hacks.
- **B — subclass/replace `ExplorerMenuItem` to pass a different `start_page_id`.** Possible but undocumented and tied to 6.1.3 internals. Kept only as a fallback.
- **C — replace "Pages" with a "My page" link.** Rejected: loses the fly-out (D-062).

**Confirmed finding (not theoretical)**: a user's root is the common ancestor of **every** page they hold permissions on, from **every** group they belong to, combined. This directly caused the gap found in D-065 below: a per-member grant alone could not narrow the root while the shared `Members` group still held permissions on a shallower page.

---

### D-064 — Members-Only Redirect to Own MemberPage: `RedirectMembersToOwnPageMiddleware`

- **Date**: 2026-09-28, revised 2026-10-16
- **Status**: ✅ Verified locally. Shell test and browser check both done on 2026-10-16.
- **Supersedes**: the 2026-09-28 body, which listed the redirect as untested and flagged a stale `AuthorPage` import.

**Files**:
- `src/customuser/middleware.py` (untracked in git, so there is no `git checkout` revert for it).
- `src/teki/settings/base.py`: one line in `MIDDLEWARE`, after `AuthenticationMiddleware` (and therefore after `SessionMiddleware`, which the session flag needs). Confirmed by `grep` on 2026-10-16.

**Behaviour now**: on `GET` of `reverse("wagtailadmin_home")` for an authenticated non-superuser whose groups, ignoring `member-own-*`, equal `{"members"}`:
1. If the URL carries `?dashboard=1`, no redirect (dashboard is shown).
2. Otherwise, if the member has a `MemberPage` (default locale first, any locale as fallback) and `request.session["member_home_redirected"]` is not set: set the flag and redirect to `wagtailadmin_explore` for that page.
3. Otherwise the normal dashboard.

The flag is per session, so logout and login redirects again. Before this change the redirect fired on every visit to `/wt/cms/`, which made the dashboard unreachable for members.

**Corrections to the earlier body**: the file already imported `main.pages.member.MemberPage` (the `AuthorPage` import was no longer there). The `member-own-*` filter works: `rami` has groups `Members` and `member-own-19` and is redirected.

**Verification (shell, `Client(HTTP_HOST='localhost')`, user `rami`, id 19, page 862)**:
- Before the change: two requests to `/wt/cms/` gave `302 /wt/cms/pages/862/` both times.
- After the once-per-login change: `302`, then `200`, then `200`.
- With `?dashboard=1`: `200`; plain `/wt/cms/` on a fresh client: `302 /wt/cms/pages/862/`.
- Browser check reported as working by the user.

**Not tested**: behaviour across a real logout/login cycle in the browser was not reported separately; it relies on Django flushing the session at logout.

---

### D-065 — Per-Member Permission Group (`member-own-<user.pk>`) Scopes the Pages Fly-Out; Wired Into Registration

- **Date**: 2026-09-28 (designed against `AuthorPage`), **re-implemented and confirmed working 2026-10-01** (against `MemberPage`, post-rename)
- **Status**: ✅ Active for members with a single `MemberPage`. ⚠️ Known gap for members with `MemberPage`s in more than one locale (see D-067, next steps).
- **Thread**: (this conversation)
- **Supersedes**: the `AuthorPage`-era version of this decision — the mechanism is identical, only the target model changed.

**Decision**: each member gets a personal group `member-own-<user.pk>` holding page permissions **only on their own `MemberPage`(s)**. The shared `Members` group keeps every non-page permission and holds **no page permissions at all**.

**File — `src/customuser/member_permissions.py`** (confirmed via `cat -n`, 41 lines, matches exactly what was written):

```python
from django.contrib.auth.models import Group, Permission

OWN_GROUP_PREFIX = "member-own-"
OWN_PAGE_PERMISSIONS = [
    "add_page",
    "change_page",
    "publish_page",
    "lock_page",
    "unlock_page",
]


def own_group_name(user):
    return f"{OWN_GROUP_PREFIX}{user.pk}"


def grant_own_page_permissions(user):
    """Give the user page permissions on their own MemberPage(s) only,
    through a personal group. Safe to call repeatedly."""
    from main.pages.member import MemberPage
    from wagtail.models import GroupPagePermission

    pages = list(MemberPage.objects.filter(user=user))
    if not pages:
        return None

    group, _ = Group.objects.get_or_create(name=own_group_name(user))
    perms = list(
        Permission.objects.filter(
            content_type__app_label="wagtailcore",
            content_type__model="page",
            codename__in=OWN_PAGE_PERMISSIONS,
        )
    )
    for page in pages:
        for perm in perms:
            GroupPagePermission.objects.get_or_create(
                group=group, page_id=page.pk, permission=perm
            )
    user.groups.add(group)
    return group
```

`bulk_delete_page` is deliberately **not** granted, so a member cannot delete their own member page.

**Signal wiring — `src/customuser/signals.py`** (confirmed via `git diff`, two insertions, nothing else changed):

```diff
@@ around line 140 (inside create_author_page_for_user, "already has" branch)
         existing_author_page = MemberPage.objects.filter(user=user).first()
         if existing_author_page:
             logger.info(f"User {user.username} already has an MemberPage")
+            from customuser.member_permissions import grant_own_page_permissions
+            grant_own_page_permissions(user)
             return

@@ around line 161 (after save_revision().publish())
         author_page.save_revision().publish()
         
         logger.info(f"Created MemberPage '{author_page.title}' for user {user.username} with ownership")
+
+        from customuser.member_permissions import grant_own_page_permissions
+        grant_own_page_permissions(user)
```

Effect: **every new member registering from now on gets this automatically** — no recurring script, no manual step. This was explicitly confirmed as the design intent, not left ambiguous: the signal is what fires on `post_save` for every new `User`, so the grant runs on every registration going forward.

**Removed from `Members` (one-time, confirmed via shell, 18 rows deleted)**: `GroupPagePermission` rows for page **12** ("Voices", English tree), page **59** ("Voices", French tree), and page **419** ("a3") — each with `add_page`, `change_page`, `publish_page`, `lock_page`, `unlock_page`, `bulk_delete_page`. This had to be done because a user's fly-out root is the common ancestor of **all** pages they hold permissions on from **all** their groups (D-063) — the per-member grant alone could not narrow the root while these broad rows were still present on `Members`. **These rows are not restorable from this log alone** (no snapshot of their exact IDs beyond page/codename was kept) — if they ever need to be recreated, they must be rebuilt manually per page/permission, not restored from a backup command.

**Backfill performed (one-time, confirmed via shell, 2026-10-01)** — run once for users who existed before this fix, not a recurring job:

| user id | username | MemberPage(s) | fly-out root after fix |
|---|---|---|---|
| 11 | alib | *(none)* | `None` — no page to grant, correctly a no-op |
| 12 | Cinas | 108 (en), 109 (fr) | `Root` — multi-locale gap, see D-067 |
| 14 | yariv | 196 | `yariv` — correct |
| 15 | new-member | 847 | `new-member` — correct |
| 16 | user | 848 (en), 850 (fr) | `Root` — multi-locale gap, see D-067 |
| 17 | sud | 852, 854 | `Root` — multi-locale gap, see D-067 |
| 19 | rami | 862 | `rami` — correct (first user fixed, confirms the mechanism) |

**Root cause of the `Root` cases, confirmed not assumed**: each of these users has a `MemberPage` in more than one locale tree (English Home Page and French Home Page are separate branches). The grant gives permissions on all of a user's pages; the common ancestor of pages in two different locale trees is the site root. This is the same shape of problem the broad-`Members`-rows fix solved, now recurring at the individual-user level for multi-locale members. See D-067 for the planned fix (a per-user default-locale field).

---

### D-066 — Dashboard Page Count Scoped to the Member's Own Subtree

*(Unchanged from the earlier draft — still genuinely open, no new information this session.)*

- **Date**: 2026-09-28
- **Status**: 🔍 Open — not designed, blocked on nothing in particular, just not started
- **Thread**: (this conversation)

**Finding**: the Wagtail dashboard "Pages" summary shows the project-wide total, not the pages a member can see or own. Images and Media counts are also global.

**Goal**: a Members-only user sees the number of pages under their own `MemberPage` instead of the project total.

**Not decided**:
- Candidate mechanism is the `construct_homepage_summary_items` hook — **unverified** against Wagtail 6.1.3 docs/source (no source read was done for this hook, unlike `ExplorerMenuItem` in D-063).
- Whether the count includes the member's own page itself.
- Whether to scope by the "Members only" group check (D-064) or by `explorable_root_instance` directly (which would then also cover D-067's locale-aware root automatically, once that's built).

#### D-066 status note, 2026-10-16

- **Status**: 🔍 Partly observed. Design not started.
- **Observation (screenshot)**: the `rami` dashboard showed **12 pages**, while `admin` shows **329**. Images were 27 for both, and media files were 0 for `rami` versus 1 for `admin`.
- **Suspected, not verified**: the pages count follows the user's page permissions or explorable root, so a members-only user already gets a scoped count without a hook. The reason media differs was not looked into.
- **Still open**: check a second member, ideally one with several pages and one with only the `MemberPage`, and compare the number with the real count under their `MemberPage`. Images are not scoped and a hook would still be needed if that matters. `construct_homepage_summary_items` remains unread against 6.1.3.

---

### D-067 — Per-User Default Locale Field, to Fix the Multi-Locale Fly-Out Root Gap

- **Date**: 2026-10-01
- **Status**: ✅ Mechanism implemented and confirmed working end-to-end via shell. Not yet applied to real (non-test) users; not yet wired to any frontend-facing way for a member to set it themselves.
- **Thread**: (this conversation)
- **Resolves**: the multi-locale gap found in D-065 (`Cinas`, `user`, `sud` — and any future member with pages in more than one locale — previously stuck at fly-out root `Root`).

**Problem restated precisely**: `grant_own_page_permissions` grants permissions on *every* `MemberPage` a user owns. A user with pages in two locale trees ends up with permissions spanning both trees, and the fly-out root (D-063's "common ancestor of all permitted pages") falls back to the site root. This is not a bug in the grant function — it's doing exactly what it's told — the fix has to be about *which* page(s) get the grant, not how the grant itself works.

**Agreed design (not yet implemented)**:
1. New field on the custom user model (`customuser.User`) — name not yet fixed, something like `default_locale` or `preferred_locale`.
2. **Type**: a choice field restricted to Wagtail's currently *active* locales (`wagtail.models.Locale.objects.all()`), not a free-text language code — a user cannot be set to a locale that isn't an enabled site locale.
3. **Default value**: English, for every user, unless explicitly changed.
4. **`grant_own_page_permissions` changes** to filter `MemberPage.objects.filter(user=user, locale=user.default_locale)` (or equivalent) instead of `filter(user=user)` — granting permissions on **one** locale's page only, narrowing the fly-out root to that specific page even for users with translations.
5. **Explicitly out of scope for this pass**: how a member actually sets/changes this field from the frontend. That needs its own request/endpoint design and is deliberately deferred — "we don't need to worry on this" was the stated position. For now the field is set manually (admin or shell) for testing.

**Implemented (confirmed via shell output, 2026-10-01)**:
1. **Field added**: `customuser.User.default_locale` — `CharField(max_length=10, default="en")`, storing a language code. Migration `customuser/0006_user_default_locale.py`, applied cleanly. `clean()` override added validating the value against `wagtail.models.Locale`'s currently active codes (raises `ValidationError` if the active-locale set is non-empty and the value isn't in it; if the active-locale set is empty, the check is skipped rather than blocking everything — worth a second look later, not a problem seen in practice yet).
2. **`member_permissions.py` updated**: `grant_own_page_permissions` now resolves `Locale.objects.filter(language_code=user.default_locale).first()` and filters `MemberPage.objects.filter(user=user, locale=locale)` when that locale exists, falling back to the old "all of the user's pages" behaviour only if the stored code doesn't match any active `Locale` row (defensive fallback, not the expected path).
3. **Test, confirmed working end-to-end**:
   - `sud` (user id 17) before: `default_locale='en'`, fly-out root `Root` (holding permissions on both the English page 852 and French page 854).
   - Set `default_locale='fr'`, deleted the existing `GroupPagePermission` rows on `sud`'s personal group (`member-own-17`), re-ran `grant_own_page_permissions(sud)`.
   - After: fly-out root = `sud`'s French `MemberPage` (854), not `Root`, not the English page. **Mechanism proven.**
   - `sud` was left at `default_locale='fr'` with the French-page grant in place — a deliberate leftover from testing, not reverted, since all current users are test data and reverting wasn't asked for.

**Confirmed, necessary manual step when changing the field on an existing user**: simply updating `default_locale` is not enough on its own — the user's personal `member-own-<pk>` group can already hold `GroupPagePermission` rows from a previous grant (e.g. the original ungated grant that covered all locales, or a prior locale choice). Those stale rows must be deleted before re-running `grant_own_page_permissions`, or the old and new locale's permissions coexist and the root stays wide. This was required and confirmed in the `sud` test above, not optional.

**Not yet decided / not yet done**:
- Exact field name was kept as `default_locale` (not revisited) — fine as-is unless a reason to rename comes up.
- **Automatic re-grant on change** — currently changing `default_locale` does nothing by itself; the stale-row cleanup above has to be done by hand each time (as it was for `sud`). Not built as a `save()` override or signal yet. This is the main piece of real work left before this field is safe to let anyone (admin or, later, a member via frontend) change casually — right now changing it silently leaves the fly-out root wrong until someone remembers to clean up and re-grant.
- **No frontend-facing way to set this field exists yet** — by design, explicitly deferred (per the original request: "we don't need to worry on this" for now). Needs its own endpoint/request design later.
- **Not applied to other existing test users** (`Cinas`, `user` — both still at the English default, so their fly-out root is presumably still `Root` from D-065's multi-locale gap, unconfirmed by a fresh check since this field was added). Left alone on explicit instruction — "I don't care for current users... as long as it works as expected I'm fine."

**How to advance from here, in order**:
1. **Build the automatic re-grant**, likely as a `User.save()` override or a `pre_save`/`post_save` signal on `customuser.User` that detects a changed `default_locale` and re-runs the stale-cleanup-then-grant sequence done manually above for `sud`. This closes the main gap before the field can be trusted with real, changing data.
2. Once that exists, decide whether to backfill `Cinas`/`user` (or leave them, since they're test data and not currently a stated priority).
3. Only after 1 and 2: design the frontend-facing way for a member to actually set their own `default_locale` (new endpoint/request, as flagged as a separate later task from the start).
4. Revisit D-066 (dashboard page count) — still open, unrelated to this field, no new information since it was logged.


---

### D-068 — Articles Allowed Under SectionLandingPage / SectionContentPage (Not Only MemberPage); Follow-Ups Open

- **Date**: 2026-10-06
- **Status**: 🔄 Applied and working locally (move in admin confirmed). Not yet deployed. **Follow-ups below are open — see "REMINDER".**
- **Thread**: (this conversation)

**Problem**: In the Wagtail admin, bulk-moving a set of pages (ArticlePages plus an Article Index) offered only `MemberPage`s as the new parent ("Choose a page (Member)"). Landing and content pages could not be chosen, although articles are meant to live anywhere inside a member's own branch.

**Finding (from the code, not assumed)**: Wagtail allows a parent/child pair only when **both** sides agree: the parent's `subpage_types` must list the child **and** the child's `parent_page_types` must list the parent. With several pages selected, the move chooser narrows to parent types accepted by every selected page type. At the time:
- `ArticlePage.parent_page_types = ['MemberPage']` (only).
- `SectionLandingPage.subpage_types` and `SectionContentPage.subpage_types` did not list `ArticlePage`.
- `MemberPage.subpage_types` already listed `ArticlePage`.

So `MemberPage` was the only valid type — by design as written, not a bug in the move screen. A grep of every `parent_page_types`/`subpage_types` in `src/main/pages` found no other one-sided pair.

**Decision / change (three class attributes, no schema change — Wagtail does not store these in migrations)**:
- `src/main/pages/article.py`: `parent_page_types = ['MemberPage', 'SectionLandingPage', 'SectionContentPage']`
- `src/main/pages/section/section_landing.py`: `'ArticlePage'` added to `subpage_types`
- `src/main/pages/section/section_content.py`: `'ArticlePage'` added to `subpage_types`

Deliberately **not** changed: `MembersIndexPage` (articles still not allowed directly under it), `SectionIndexPage` (stays a leaf, `subpage_types = []`), `GovUnitPage`.

**Verification**: the move that failed now works (confirmed by the user). Output of `ArticlePage.allowed_parent_page_models()` was not recorded here.

---

#### ⚠️ REMINDER — open follow-ups from this change (do not forget)

1. **GovUnit bodies**: articles must also be placeable inside a `GovUnitPage` body, under section pages. As of this entry `GovUnitPage.subpage_types` lists `SectionContentPage` and `SectionIndexPage` but **not** `SectionLandingPage`; and `ArticlePage` is not yet allowed in a gov-unit branch's chain unless it sits under a `SectionLandingPage`/`SectionContentPage` that itself sits there. Decide the exact chain (GovUnit → SectionLanding/SectionContent → Article; SectionIndex as the listing page), then amend `gov_unit.py`, `section_landing.py` (its `parent_page_types` currently has no `GovUnitPage`) and `article.py` together — both sides, or the chooser will hide it again. Update the NOTE comment on `ArticlePage.parent_page_types` ("gov-unit-authored articles ... not yet designed") when this is done.
2. **Multiple authors**: authorship is currently expressed by tree position (the article's `MemberPage` ancestor). Needs design for secondary/co-authors on normal articles and for gov-unit-authored articles — not decided; no field exists for it.
3. **Filtering and counts must be re-checked for nested articles** (suspected affected, not yet verified):
   - `MemberPage.get_articles()` / `article_count` use `child_of` → likely skip articles nested under landing/content pages (`descendant_of` would include them).
   - `ArticleSerializer.get_author` takes the direct parent's title → for a nested article this would be the landing/content page, not the member.
   - `SectionIndexPage` filtering modes (D-027: author's own articles via the member ancestor, topic-filtered, tree-walk fallback) — verify with nested articles, with several authors, and inside gov-unit branches.
   - Member permissions (D-065): page permissions on the own `MemberPage` should apply to descendants — verify a member can create/move articles under their own landing/content pages.
4. **Docs**: the Administrator Guide section on moving articles should state the real rule (articles go under a member page, landing page or content page; move pages of different types separately if their allowed parents differ).


---

### D-069 — Custom Admin Logo (Sidebar + Login Page): Template Override Needs a `TEMPLATES` `DIRS` Entry

- **Date**: 2026-10-14
- **Status**: ✅ Working locally (reported working after the `DIRS` fix; sidebar and login page were not reported separately). Production not yet verified — see "Before deploy".
- **Thread**: (this conversation)

**Decision**: Replace Wagtail's default logo with the Fommes logo through Django template overrides in the central `teki` app, with `teki/templates` registered in `TEMPLATES[0]["DIRS"]`.

**Files** (all under `src/teki/`):
- `templates/wagtailadmin/base.html` — extends `wagtailadmin/base.html`, overrides `{% block branding_logo %}` with `logo-50.png` (sidebar).
- `templates/wagtailadmin/login.html` — extends `wagtailadmin/login.html`, overrides `branding_logo` with `logo-165.png` (login page).
- `static/images/logo-50.png`, `static/images/logo-165.png`.
- `settings/base.py` — one line added to `TEMPLATES[0]["DIRS"]`: `os.path.join(BASE_DIR, 'templates')`.
- `templates/wagtailadmin/logo.html` (created early on) is not a Wagtail template and has no effect; safe to delete.

**How Wagtail 6.1.3 picks the logo (read from the 6.1.3 source)**: `wagtailadmin/base.html` renders `<template data-wagtail-sidebar-branding-logo>{% block branding_logo %}{% endblock %}</template>`. The sidebar component (`WagtailBranding.tsx`, compiled into `sidebar.js`) draws the default animated Wagtail logo when that element is empty and injects its HTML when it is not. The default logo is therefore not an image file in the project.

**Why the first attempts failed (consistent with the fix working; no shell check of the resolved template path was ever recorded)**: `teki` is listed after `wagtail.admin` in `INSTALLED_APPS`. The `app_directories` loader searches in that order, so Wagtail's own `base.html` / `login.html` were found first. Wagtail's docs require the overriding app to come before `wagtail.admin`. Fix chosen: a `DIRS` entry (the filesystem loader runs before the app loader) instead of reordering `INSTALLED_APPS`, which would change precedence project-wide.

**Pitfall that cost an hour**: `BASE_DIR` in `base.py` is `dirname(dirname(__file__))` of `src/teki/settings/base.py`, i.e. `src/teki`, not `src`. The first `DIRS` attempt (`os.path.join(BASE_DIR, 'teki', 'templates')`) pointed at `src/teki/teki/templates`, which does not exist, and silently did nothing. Check what `BASE_DIR` resolves to before adding path entries.

**Observation, not changed**: the existing `DIRS` entry `os.path.join(BASE_DIR, 'customuser', 'templates')` resolves to `src/teki/customuser/templates`, while `customuser` lives at `src/customuser`. Whether that entry is intended or needed was not checked (customuser templates may still be found through the app loader).

**Before deploy (unverified)**: `stage.py` / `prod.py` use `CompressedManifestStaticFilesStorage`. Admin pages now call `{% static 'images/logo-50.png' %}`; if `collectstatic` has not run on deploy with these files, `static()` raises and every admin page extending `base.html` fails. Confirm `collectstatic` runs in the Render build before deploying.

**Debugging note**: browser cache and a container restart were ruled out early; the cause was only found by reading `base.py` (app order, then `BASE_DIR`). Read the settings first for template/static problems.


---

### D-070 — Members Can Reach the Dashboard: Sidebar Link and Site Name

- **Date**: 2026-10-16
- **Status**: ✅ Working locally (user confirmed in the browser). Production: the site name must be set there too, see "Before deploy".
- **Related**: D-064 (redirect), D-062 (hooks method), D-066 (dashboard counts).

**Problem**: after login a members-only user is sent to their own page, and nothing in the UI told them a dashboard existed. Their welcome line also read "Welcome to the localhost Wagtail CMS".

**Changes**:
1. **Sidebar "Dashboard" item for members-only users.** Appended block at the end of `src/teki/wagtail_hooks.py`: `MemberDashboardMenuItem(MenuItem)` with an `is_shown()` that returns `True` only for authenticated, non-superuser users whose groups, ignoring `member-own-*`, equal `{"members"}` (same rule as D-064). Registered with `@hooks.register("register_admin_menu_item")`, label "Dashboard", URL `reverse("wagtailadmin_home") + "?dashboard=1"`, `name="member-dashboard"`, `icon_name="home"`, `order=50`. Registered through `register_admin_menu_item`, not `construct_main_menu`, so `is_shown` is honoured (D-062, pitfall 3).
2. **Redirect bypass**: one added line in `src/customuser/middleware.py`, `and not request.GET.get("dashboard")`, so clicking the item never bounces back to the member's page.
3. **Site name**: Settings → Sites → site id 1 (`localhost:8081`, default site, root page "Home Page") had an empty **Site name**; set to `Fommes`. This is a database value, not code.

**Why the welcome line differed (consistent with the fix working; the Wagtail source was not read)**: `admin` has the tree root as its explorable root, which belongs to no site, so the line used `WAGTAIL_SITE_NAME`. A member's root is a page under the site, whose empty `site_name` falls back to the hostname.

**Verification (shell, 2026-10-16)**:
- `rami` with `?dashboard=1`: `200`, and `member-dashboard` is present in the page.
- `rami` plain `/wt/cms/`: `302 /wt/cms/pages/862/`.
- `admin` plain `/wt/cms/`: `200`, `member-dashboard` absent.
- Browser: link visible for the member, dashboard opens without a bounce, welcome line shows the new name (user confirmed "both work as expected").

**Revert**: the hooks block is the last block of `src/teki/wagtail_hooks.py` (remove it, or `git diff` that file and revert it). For the middleware, remove the single `dashboard` line. It is untracked, so there is no `git checkout`.

**Before deploy**:
- Set the Site name in the production admin (Settings → Sites). A local database value does not carry over.
- No new static files or settings were added.

---

### D-071 — ArticlePage Image Findings From the Guide Screenshots

- **Date**: 2026-10-16
- **Status**: 🔍 Open — observed locally while generating guide pictures; nothing changed
- **Related**: documentation log (Getting started stories with generated screenshots)

1. **Cover image cannot take library images.** Seeding an article with a library image in `cover_image` failed with `Cannot assign "<CustomImage: …>": "ArticlePage.cover_image" must be a "Image" instance`. The field points to `wagtailimages.Image`, while the project's image model is `customimage.CustomImage` (`WAGTAILIMAGES_IMAGE_MODEL`). In the editor the field shows as a drop-down (`---------`) instead of an image chooser. Suspected fix: point the foreign key at the project image model (`get_image_model_string()`), which needs a migration. Not verified.
2. **Gallery cards skip carousel images.** In the Section Index gallery, articles starting with an Image with Text block show their picture; the article with only a carousel shows none (confirmed on the generated picture). In the copy of `article.py` seen, `get_first_image()` checks `image_text`, `image_carousel` and `teaser`, while `ArticleBlock` names the carousel `carousel_image` and stores its images under `slides`. Suspected fix: check `carousel_image` and take `value["slides"][0]["image"]`. Check the current `article.py` first.


### D-071 — `page_kind`: Code-Defined Page Type Sent to the Frontend

- **Date**: 2026-10-27
- **Status**: 🔄 Applied and verified locally (docker); pending production deploy and backfill
- **Thread**: (this conversation)

**Decision**: Every page carries a `page_kind` value (home, hub, content, listing, detail, docs, search, form, dashboard, utility, error). It is set in code only, has no admin panel (`editable=False`), and is serialized as `page_kind` (frontend: `pageKind`).

**Mechanism**:
- `PageKind` (`TextChoices`) and `BasePage.page_kind` (`CharField(max_length=20, choices, blank=True, default="", editable=False)`) live in `main/pages/base.py`. Migration: `main/0248_page_kind`.
- Each page model declares `PAGE_KIND = PageKind.X`. `BasePage.save()` copies it into `page_kind`. `BasePage.PAGE_KIND` defaults to `""`.
- `BasePageSerializer.Meta.fields` includes `"page_kind"`.
- A new page type needs only its own `PAGE_KIND` line. `BasePage` changes only when a new kind is invented (new choice, new migration).

**Mapping**: home: HomePage, SectionLandingPage, GovLandingPage. hub: SectionContentPage. content: ArticlePage, PolicyPage, DecisionPage, ProjectPage, ToolPage, TopicPage, DomainPage, GovUnitPage, MandatePage, InitiativePage, SpecificationPage. listing: SectionIndexPage, FictionaryIndexPage, PolicyIndexPage, GovUnitIndexPage, SpecificationIndexPage, MembersIndexPage. detail: MemberPage, FictionaryPage, FendAppPage. form: LoginPage, RegisterPage, PasswordResetPage, PasswordResetConfirmPage, EmailVerificationPage, VerificationSentPage, ProfilePage. No kind: DirectoryPage (navigation node). dashboard, docs, search, utility and error are defined but unused by any backend page.

**Verified locally (shell)**: every page type returned the correct `page_kind` through its serializer (first instance of each type). Existing rows were backfilled with `Model.objects.update(page_kind=Model.PAGE_KIND)`. Rows still blank afterwards: 7 DirectoryPage (intended) and about 60 rows of legacy types no longer in the code (UtilityPage, PlatformPage, AboutPage, Knowledge*, Member*, Dev*, ToolIndexPage and similar). Not investigated further.

**Production deploy requires**: (1) the migration runs on deploy; (2) the backfill is run once afterwards, because existing rows stay `""` until re-saved; (3) the change goes through git (D-036).

**Not yet done**: a drift-script check for page models without `PAGE_KIND` (a new page left untagged gets `""` silently); frontend use of `pageKind`.

---

### D-073 — ToolPage and FictionaryPage Serializers: Declared Fields Missing from `fields`

- **Date**: 2026-10-27
- **Status**: 🔄 Fixed locally; pending deploy
- **Found while**: verifying D-069.

**Finding**: DRF refuses a serializer that declares a field not listed in `Meta.fields`. `FictionaryPageSerializer` declared `topics` (not listed). `ToolPageSerializer` declared `topics` and `children` (neither listed, own `fields` list empty), and its `ChildPageSerializer` had `model = Page` with no `fields`. Established: `git show HEAD:...base_serializer.py` has no `topics`, and `git diff HEAD` showed both serializer files untouched, so the failure predates D-069. Not checked: whether the live API returned errors for these two page types.

**Fix**: `'topics'` added to `FictionaryPageSerializer.Meta.fields`. `"topics"` and `"children"` added to `ToolPageSerializer.Meta.fields`. `ChildPageSerializer` given `fields = ['id', 'title', 'url', 'full_url']` (same list as the FictionaryIndexPage child serializer; chosen, not specified by the original code).

**Commit**: keep separate from D-072.
---

### D-074 — Production Content Round-Trip: Download, Hand-Off, Import, Publish

- **Date**: 2026-12-04
- **Status**: ✅ Active — first full run on production (governance batch: 90 pages created, page 638 updated, all published)
- **Supersedes**: D-057's "not yet run against production" status. Corrects D-058 step 4: the importer must run through `manage.py shell`, not `python scripts/import_pages.py`.

**Package**: `src/scripts/content_io/` (tracked). One command, run in WSL from the project root; nothing writes without `--commit`:
```bash
src/scripts/content_io/content.sh handoff                        # agent package -> src/scripts/tmp/handoff/
src/scripts/content_io/content.sh download [--root 3]            # prod page content -> src/scripts/tmp/prod_download/
src/scripts/content_io/content.sh import FILE.json               # dry run on prod (FILE looked up in src/scripts/tmp/)
src/scripts/content_io/content.sh import FILE.json --commit [--publish]
src/scripts/content_io/content.sh publish --from ID [--extra ID,ID] [--commit]
# add --local to import/publish to run against the local docker DB
```
Scripts and the JSON are streamed over the same ssh connection (tar via stdin), so nothing has to be deployed or copied to Render, deploys cannot wipe anything, and every step hits one instance. Package contents: `export_import_schema.py`, `extract_page_content.py`, `import_pages.py` (D-057), `publish_pages.py`, `content.sh`, `HANDOFF_README.md`.

**Flow before each upload**:
1. Any model change the content needs: on `develop`, migrate, release first. The importer validates against the code running on prod (this run: `MandatePage.mandate_text`, migration 0249; decision types `architecture`/`strategy`/`practice`/`determination`, migration 0250).
2. `content.sh handoff` and give the agent the whole `src/scripts/tmp/handoff/` folder: README, dictionary, template, schema (from local code) and `import_targets.json` (from PROD — ids differ between environments).
3. Put the agent's JSON in `src/scripts/tmp/` (one-off; clean when done).
4. `content.sh import FILE.json` until the dry run ends `DRY RUN — nothing committed` with no `VALIDATION FAILED`; then `--commit` (drafts).
5. `content.sh publish --from <first new id> [--extra <updated ids>] --commit`. Never re-run the import to publish (creates duplicates).

One file holds the whole cascade (GovUnit → Domain → Policy/Decision/Mandate): parents before children via `parent_id`/`parent_ref`; cross-links by `client_key` may point forward — the importer creates all pages, then links them.

**Removed (replaced by the package)**: `src/scripts/topic_import/` and `src/scripts/gov/` (per-type importers, superseded by D-057's general importer; `gov/conventions-gov-pages.md` was stale, pre-D-048), `src/scripts/extract_page_content.py`, and the untracked `tmp/` predecessors (`pull_prod.ps1`, `create_to_update.py`, old payloads, `import_pages.prev.py`, `governance_branch_run_v0.py`). Recoverable from git history where tracked. User guide: `src/scripts/content_io/README.md`.

**Gotchas confirmed this run**:
- Manual `scp` copies are wiped by every deploy (D-036), and an empty importer output meant the script was not on the instance (a real run always prints `Mode: …` first). `content.sh` avoids both by streaming.
- Local DB already migrated on a feature branch → the same column added again on `develop` fails locally with "already exists"; fix with `migrate main <name> --fake` (local only).
- Footnotes on `update` are only added, never removed — re-importing a page duplicates them.
- The importer ignores `_schema_fingerprint`; a file written against an older schema is caught only when a field or choice no longer exists.

---

### D-075 — Frontend-Sync Pipeline: Backend Manifest → Frontend Parity Check

- **Date**: 2026-12-04
- **Status**: ✅ Active, released 2026-12-04: backend v0.3.110, frontend v0.5.91. Frontend counterpart: Log 013 in `frontend/meta/decisions/decisions.md`.
- **Completes**: D-071's "not yet done" items (drift check for page models without `PAGE_KIND`).

**Decision**: Every page type and StreamField block the backend can send must have a working frontend renderer, and a script (not a manual review) proves it. The backend only describes itself (manifest); the frontend repo owns the comparison and every fix.

**Pipeline**:
1. `manage.py export_manifest` writes `src/meta/upload/backend-manifest.json` (tracked): per page type its API fields (`kind`: stored / method / computed), `page_kind` (from `PAGE_KIND`, `""` = none), and per StreamField the block names plus `block_classes` (API name → block class, e.g. `cta` → `CTABlock`). Rewritten only when content changes (`generated_at` alone does not count).
2. `export_manifest --check` fails when the saved manifest no longer matches the code. `teki/tests/test_export_manifest.py` runs it, so any model/serializer/StreamField change without a re-sync fails the backend tests. This is the automatic trigger.
3. `src/scripts/sync-backend-context.sh` (WSL; `.ps1` equivalent) regenerates the manifest, then runs the frontend parity check (`--no-parity` to skip it). The old full source dump (`backend-source-export.txt`, made for uploading to Claude) is deleted: the manifest carries `page_kind`, so nothing reads it.
4. Frontend: `npm run parity` (= `node scripts/diff-backend-frontend.js`, default manifest `../src/meta/upload/backend-manifest.json`). Must end `PARITY: clean.` / exit 0.

**Rule**: every field the backend sends is consumed by the frontend. A backend field change therefore always means a frontend change.

**Failing checks**: MISSING_REGISTRATION, MISSING_FILE, STUB, STALE_REGISTRATION, KIND_NOT_IN_DICT, KIND_MISMATCH, DICT_UNKNOWN_TYPE, DICT_INVALID, CSS_KIND_MISSING, BACKEND_KIND_MISSING (page type without `PAGE_KIND`), UNHANDLED_BLOCK (block a page can send that `StreamField.js` has no `case` for), UNCONSUMED_FIELD (field the container receives but never reads: its name must appear at least twice in the container folder outside propTypes, comments and JSX attribute names, i.e. received and used), STREAMFIELD_NOT_RENDERED (a StreamField not passed to `<StreamField streamField={…}>`).
**Exceptions, each with its reason in the script**: `CONTAINER_RENDERED_FIELDS` (StreamFields a container renders itself: PolicyPage content/body_why/body_how/examples, ProjectPage meta) and `NOT_READ_BY_CONTAINER` (SectionIndexPage show_author_articles/filter_topics and Policy/DomainPage display_order: the backend already applies them; ArticlePage first_image: already rendered in `body`; DomainPage show_in_frontend: `pages/[...path].js` returns 404 when off).
**Warning only**: UNUSED_BLOCK_CASE.

**Conventions confirmed**:
- DirectoryPage is navigation-only (D-071): no container, no page kind, reported as NAVIGATION_ONLY, never a problem.
- All API props arrive camelCase (`api/wagtail.js` converts snake_case); the field check matches either form. `page_kind` therefore arrives as `pageKind`, but the frontend does not use it: `utils/pageKinds.json` owns the kind (frontend AI-RULES); the backend `PAGE_KIND` is only compared against it (KIND_MISMATCH).

**Workflow**: change backend → backend tests fail until `src/scripts/sync-backend-context.sh` is run → commit the new manifest with the change → fix the frontend until `npm run parity` is clean.

**What is automatic and what is manual**:
- Automatic, and only this: `teki/tests/test_export_manifest.py` fails when a page model, serializer or StreamField changed and `backend-manifest.json` was not regenerated. It does not run by itself: it runs with the backend tests.
- Manual: regenerating the manifest, running the parity check, fixing the frontend, committing both repos. No script edits frontend code.

**How to sync (manual steps)**:
1. After the backend change, in WSL from the project root: `src/scripts/sync-backend-context.sh` (PowerShell: `src\scripts\sync-backend-context.ps1`, add `-Pause` for right-click runs; `--no-parity` / `-NoParity` to only regenerate the manifest). The Docker `python` container must be running; if it is not, the script starts a one-off one.
2. Commit `src/meta/upload/backend-manifest.json` with the backend change.
3. If the script does not end `PARITY: clean.`, fix the frontend: each report heading names the fix (table in frontend Log 013). In `frontend/`: `npm run parity` until clean.
4. Release each repo as usual (`deploy-release.sh`, backend from the root, frontend from `frontend/`).

**How to adjust it**:
- What the manifest describes: `src/teki/management/commands/export_manifest.py` (page fields from each page's `serializer_class`, `page_kind` from `PAGE_KIND`, StreamField block names and classes). A page type without `serializer_class` is skipped with a message.
- What the frontend checks, and its exceptions: the lists at the top of `frontend/scripts/diff-backend-frontend.js` (`NOT_READ_BY_CONTAINER` with a reason per field, `CONTAINER_RENDERED_FIELDS`, `NAV_ONLY_PAGE_TYPES`, `NON_MODEL_CONTAINERS`). See frontend Log 013.
- Limits: the field check reads code, it does not render pages, so look at a changed page in the browser. Sub-fields inside a block (e.g. a new field of `HeroBlock`) are not checked; after a block change, check its component by hand.
- `src/scripts/content_io/` (D-074) is a separate pipeline (content import), not part of this sync.

**Found and fixed while finishing it**:
- The manifest was stale (generated 2026-10-30; missing e.g. `MandatePage.mandate_text`, `DecisionPage.decision_type_label`).
- `cta` blocks (CTABlock: `{text, url}`) in GovUnitPage, SectionContentPage and TopicPage bodies were dropped silently: `StreamField.js` had no case. Added, rendered with the `CTA` atom.
- The backend repo still tracked 137 files under `frontend/` (including `frontend/.env`) despite `frontend/` in `.gitignore`. Every backend checkout (e.g. the `release/v0.3.107` → `main` switch on 2026-12-04 01:08) wrote those old copies over the frontend repo's working tree, which looked like uncommitted frontend changes. Untracked with `git rm -r --cached frontend` (files stay on disk). The overwritten frontend state was stashed in the frontend repo, not discarded. `frontend/.env` remains in backend git history.

**Frontend made to consume every field (first full pass)**: new `components/Composite/ChildPages` renders `children` (Article, FendApp, GovLanding, Home, Member, Project, SectionContent, SectionLanding, Tool). `topics` via `TopicsFooter`; `footnotes` via `Footnotes` plus the inline-marker index (Article, Topic, Policy). Article: tags and categories as chips. Home: intro. Member: article count. Decision: `decision_type_label`, reference. Domain: intro (it read a `subtitle` the API never sends), constitutional-level badge, notes. GovUnit: `legal_ref`, `draft`, and body now goes through StreamField (before, every block was rendered as a paragraph, so CTA/video/FAQ blocks broke). Mandate: `mandate_text`. Policy: bindingness, examples (received but never rendered), cross links, footnote list, rich text through `Paragraph` so footnote markers work. Specification: requirements with assessment, progress, version, current/superseded, version list. `number` is the fallback reference where `reference` is empty. Each changed container's test renders it with sampled API data and checks every field appears.
