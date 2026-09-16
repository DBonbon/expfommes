# Fommes — Project State
_Generated 2026-09-16 10:26:15_
_Source file: `C:\Users\yrfri\pycharmProjects\fommes\src\meta\decisions.md`, last modified 2026-09-16 10:19:29, 53 decisions_
_Measured against: `C:\Users\yrfri\pycharmProjects\fommes\src\meta\state\goals.md`_

## Summary
- ✅ Done / Active: 41
- ⏳ Pending: 7
- 🔍 Exploring: 4
- ❓ Needs triage (status not in ✅/⏳/🔄/🔍 form): 1

## Open — Pending Implementation
_Grouped by area — this is your priority list._

**Auth**
- D-008 — Allauth Templates Deferred _( ⏳ Pending )_

**Governance**
- D-039 — DecisionPage / DecisionIndexPage / GovUnitPage / GovUnitIndexPage Built _( 🔄 Partial )_
- D-040 — Governance Tree Finalized: Registry-Domain Per GovUnit, Self-Nesting Bodies, Decision Nests Under Domain _( 🔄 Pending implementation )_
- D-046 — Domain/Rule Citation Numbering: `display_order` Rank + `reference` _( 🔄 Pending verification )_
- D-047 — `wagtailautocomplete`: URL-Ordering Bug Fixed; Tier-Filtering Still Open _( 🔄 Pending decision on tier-filtering scope; c… )_

**Media**
- D-029 — SVG Support via Wagtail Images Library _( 🔄 Pending implementation )_

**Scripting**
- D-028 — Async Revalidation to Fix Slow Admin Publish _( 🔄 Pending implementation )_

## Open — Exploring / Not Yet Built
**Content**
- D-027 — SectionIndexPage Article Filtering by Author/Topic _( 🔍 In Progress )_
- D-045 — TopicPage Relationship Sequencing: `topic_key` Field Planned, Pending-Relationship Model Designed But Not Built _( 🔍 Exploring )_

**Infrastructure**
- D-044 — Celery for Async Tasks / Scheduled Jobs — Evaluated, Deferred _( 🔍 Exploring )_

**Research**
- D-020 — Academic Umbrella Model _( 🔍 Exploring )_

## Needs Triage
Status text exists but isn't in the normalized ✅/⏳/🔄/🔍 form — can't tell at a glance if these are open or closed. Worth a manual pass.
- **D-033** (Content) — SectionContentPage Footnote Wiring Added _( Applied and verified locally (docker-compose,… )_

## Done / Active — by area
<details><summary>41 decisions</summary>

**API**
- D-003 — REST API via nextjs/api.py _( ✅ Active )_

**Architecture**
- D-001 — Headless CMS: Wagtail + Next.js _( ✅ Active )_

**Auth**
- D-004 — Custom User Model _( ✅ Active )_
- D-005 — Django Allauth for Auth _( ✅ Active )_
- D-006 — Email-only Login _( ✅ Active )_
- D-007 — Auth URL Conventions _( ✅ Active )_

**Blocks**
- D-013 — CustomImageChooserBlock _( ✅ Active )_
- D-014 — App Blocks Separated _( ✅ Active )_
- D-015 — Page StreamBlocks in page_blocks.py _( ✅ Active )_
- D-016 — CTA Mutual Exclusivity _( ✅ Active )_

**Cleanup**
- D-026 — Legacy Page Cleanup _( ✅ Active )_
- D-052 — DecisionIndexPage Source Files Removed _( ✅ Active )_

**Content**
- D-010 — BasePage Pattern _( ✅ Active )_
- D-011 — Co-located Serializers _( ✅ Active )_
- D-012 — Wagtail i18n _( ✅ Active )_
- D-023 — Page 234 is SectionContentPage _( ✅ Confirmed )_
- D-024 — SectionContentPage Import Path _( ✅ Confirmed )_
- D-032 — Footnote Model Is Not Revision-Versioned _( ✅ Known limitation )_
- D-034 — Footnote Numbering Computed Server-Side, Not by the Package _( ✅ Active )_
- D-035 — TopicPage Blank/500 Page: Root Cause Confirmed _( ✅ Confirmed deployed (verified 2026-09-14) )_
- D-037 — SEO System: SeoMixin + wagtail_meta_preview _( ✅ Active )_

**Database**
- D-009 — PostGIS Database _( ✅ Active )_

**Governance**
- D-038 — Rules Registry Redesign: DomainPage Tree Replaces RuleCategory Snippets _( ✅ Active (local, migrated and seeded )_
- D-042 — `unique=True` on Wagtail Page Fields Breaks Under wagtail_localize Aliasing; Composite Constraint With `locale` Not Possible via MTI _( ✅ Resolved for `GovUnitPage`; pattern documen… )_
- D-048 — RulePage → PolicyPage Rename; Field Cleanup _( ✅ Active )_
- D-049 — DecisionPage Absorbs Guideline / Procedure / Architecture Note _( ✅ Active )_
- D-050 — MandatePage Built; `created_gov_unit` Removed (One-Directional Link) _( ✅ Active )_
- D-051 — GovUnitPage Deactivation Cascade; DomainPage Field Renames _( ✅ Active )_
- D-054 — Governance Tree Rebuilt and Re-Validated Post-Rename _( ✅ Confirmed )_

**Infrastructure**
- D-002 — Infrastructure Split _( ✅ Active )_
- D-030 — Email Forwarding: contact@fommes.org → Gmail _( ✅ Active )_
- D-036 — Render Restarts Rebuild From Git; In-Place Shell Edits Are Non-Durable _( ✅ Confirmed )_
- D-041 — Docker Local Dev Silent Logging Traced to `DJANGO_SETTINGS_MODULE=teki.settings.test` _( ✅ Resolved )_

**Media**
- D-017 — URL Namespace _( ✅ Active )_

**Migrations**
- D-053 — Migration Pitfalls During the PolicyPage Rename _( ✅ Resolved )_

**Scripting**
- D-021 — Production Content Scripting via SSH + Django Shell _( ✅ Active )_
- D-022 — SSH Key and Config for Render _( ✅ Active )_
- D-025 — Revalidation 500s on Publish Are a Known Issue _( ✅ Known )_
- D-043 — Bulk Page-Creation Pipeline: Split Into Small, Composable Scripts _( ✅ Active )_

**Security**
- D-018 — Env-driven CORS/CSRF/Session Config _( ✅ Active )_

**Workflow**
- D-019 — Git Flow + GitHub Actions _( ✅ Active )_

</details>

## Drift Flags (heuristic — verify manually, expect noise)
A decision is flagged if it names something (in backticks) that doesn't literally appear anywhere under `C:\Users\yrfri\pycharmProjects\fommes\src`. Decisions describing a rename/removal will always flag their *old* names — that's expected, not a bug. Read before acting.
- **D-008**: ACCOUNT_AUTHENTICATION_METHOD
- **D-015**: DevPageBlock
- **D-026**: DevPageBlock, categories.py
- **D-029**: WAGTAILIMAGES_EXTENSIONS
- **D-034**: FootnoteSerializer, WAGTAIL_FOOTNOTES_REFERENCE_TEMPLATE
- **D-037**: META_PREVIEW_FACEBOOK_DEFAULT_IMAGE, META_PREVIEW_TWITTER_DEFAULT_IMAGE
- **D-039**: DecisionIndexPageSerializer, ModuleNotFoundError, constituting_ref, is_single, lifecycle_status, mandate_summary, permitted_groups, reference_number, restriction_reason, unit_type
- **D-041**: runserver
- **D-042**: after_create_page, copy_for_translation, create_alias
- **D-044**: redis
- **D-045**: PendingTopicRelationship, topic_key
- **D-046**: reference_number, rule_serializer.py
- **D-048**: rule_index.py, rule_serializer.py
- **D-049**: AffectedRuleSerializer
- **D-051**: rule_index_serializer.py, rule_serializer.py
- **D-052**: DecisionIndexPageSerializer, decision_index_serializer.py
- **D-053**: ModuleNotFoundError, field_block.py
- **D-054**: ProtectedError
