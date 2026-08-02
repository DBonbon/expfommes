# Findings — Phase 1 (Extract)

## Purpose
Structured, ID-tagged findings per SCP Phase 1 (see decisions/0003). This
retrofits and supersedes the narrative version in discovery/inventory.md —
that file's content is preserved below with stable IDs added, not
re-investigated from scratch. New findings (F-TRACE-*) come from the
docker-compose/deploy/nginx/CI review done in this session, which was not
part of the original WP-001a pass.

## Status
Structural Inventory (1.1): retrofitted from WP-001a, IDs assigned.
Entry Doors & Runtime Traces (1.2): partially populated — deployment/runtime
topology confirmed; in-code request traces (e.g. actual page-render hop
sequence) not yet done.
Convention Mining (1.3): deferred per governance/audience-declaration.md —
not needed for the two current declared audiences at general-structure scope.
Decision Archaeology (1.4): not done — no git history or design docs were
available in the reviewed archive.
Anomaly Flagging (1.5): partial — two anomalies noted opportunistically
during 1.1, not from a dedicated pass.

## Verified against commit
Unknown. No .git directory was present in the reviewed archive (see
F-ANOM-02). Re-verify once a clone with git history is available.

## Audience
Per governance/audience-declaration.md: new developer (either side), AI agent
adding a module. General/system scope only — not module-internals depth.

---

## 1.1 — Structural Inventory

### F-INV-01 — Repository is a monorepo with two production-relevant directories
Per user direction, of ~24 top-level directories, only `src/` (backend) and
`frontend/` (frontend) run in production. The remainder (`.circleci`,
`.devcontainer`, `.github`, `.vscode`, `.githooks`, `academic_outreach`,
`all_images`, `archive`, `claude-code`, `codebase-dna`, `components-legacy`,
`content`, `deploy`, `docker`, `docs`, `documentation`, `image-text-generator`,
`media`, `meta`, `outreach`, `paw-data`, `scripts`, `static`, `tasks`, `todo`)
were not inventoried at module depth — out of scope per user direction, not
because they were checked and ruled irrelevant. `deploy/`, `docker/`, and CI
config directories were separately reviewed for F-TRACE findings below.

**Evidence:** directory listing of repository root.

### F-INV-02 — Backend (`src/`) is a Django + Wagtail project
`src/` is a single Django project (`teki/`) with Wagtail-based apps alongside
it: `main` (pages/blocks/snippets/views/serializers — the primary Wagtail
app), `customuser`, `customimage`, `customdocument` (custom Wagtail
user/image/document models), `sitesettings` (Wagtail site-settings pattern),
`fields` (no models.py/apps.py — likely a shared utility module, not a
registered app), `meta` (purpose unconfirmed — no models.py/apps.py found),
`nextjs` (distinct from the top-level `frontend/` — purpose unconfirmed,
has its own `tests/`), `utils` (shared utilities).

**Evidence:** `src/requirements/base.txt` confirms `Django==5.0.7`,
`wagtail==6.1.3`, `wagtail_headless_preview==0.8.0`. Directory listing of
`src/` confirms per-app `models.py`/`apps.py` presence as stated above.

### F-INV-03 — Frontend (`frontend/`) is a Next.js project
Confirmed via `frontend/package.json` (`"name": "frontend_nextjs"`).
Structure: `pages/` (Next.js file routing, includes `pages/api/`),
`containers/` (one subfolder per page type: HomePage, ArticlePage,
AuthorPage, CategoriesPage, ContactPage, FictionaryPage, AboutPage,
NotFoundPage, PasswordProtectedPage, PureHtmlPage, ArticleIndexPage,
AuthorsPage, BasePage, FictionaryIndexPage), `api/` (API client layer,
distinct from `pages/api/`), `contexts/`, `i18n/` + `public/locales/`
(internationalization), `cli/` (custom scaffolding tool — `cli/bin.js`
referenced by `package.json`'s `"new"` script), `stories/` + `.storybook/`,
`test-utils/` + `__mocks__/`, `styles/`, `config/jest/`, `scripts/transforms/`,
`todelete/` (see F-ANOM-01), `public/` (static assets).

**Evidence:** `frontend/package.json`, directory listing of `frontend/`.

### F-ANOM-01 — `frontend/todelete/` directory
A directory literally named `todelete/`, containing `forms/` and
`navigation/` subfolders, exists in the frontend tree. Not confirmed as dead
code — flagged as an anomaly pending investigation, not ruled on.

**Evidence:** directory listing of `frontend/`.

### F-ANOM-02 — No git history available in reviewed archive
The archive provided for analysis did not include a `.git` directory,
preventing commit-hash verification (see "Verified against commit" above)
and blocking Decision Archaeology (1.4) entirely. A stray file,
`src/=2.12.1`, was also observed — likely an artifact of a malformed
`pip install package=version` command (missing a second `=`), not a real
config file.

**Evidence:** absence of `.git/` in the archive; presence of `src/=2.12.1`.

---

## 1.2 — Entry Doors & Runtime Traces

### F-TRACE-01 — Local development topology (docker-compose)
`docker-compose.yml` at repo root defines three services: `web` (nginx,
image `nginx:latest`), `python` (custom image `frojd/company_project_python`,
built from `src/Dockerfile`), and `db` (`postgis/postgis:12-2.5-alpine`).
This is dev-only orchestration — production does not use docker-compose
(see F-TRACE-02).

**Evidence:** `docker-compose.yml` service definitions.

### F-TRACE-02 — Production deployment is Ansible-based, not containerized
`deploy/` is a full Ansible playbook set (not docker-compose): provisions a
real host (`deploy/stages/prod.yml` — host `prod1`, domain `fommes.org`),
installs an nginx config from a Jinja2 template (`deploy/files/nginx.conf.j2`)
that terminates SSL (Let's Encrypt paths referenced) and reverse-proxies to
two backend processes — uWSGI for the Django/Wagtail backend (
`deploy/files/uwsgi.ini.j2`, `deploy/files/uwsgi-service.j2`) and PM2 for the
Next.js frontend (`deploy/files/pm2_config.yml.j2`, `deploy/files/pm2-service.j2`
— i.e. frontend runs via `pm2`, not `next start` directly in production).
Deployment uses a symlink-based release pattern (`deploy/tasks/*-after-symlink.yml`,
`deploy/rollback.yml` — Capistrano-style releases, implemented in Ansible).

**Evidence:** `deploy/stages/prod.yml`, `deploy/files/nginx.conf.j2`,
`deploy/files/uwsgi-service.j2`, `deploy/files/pm2-service.j2`,
`deploy/tasks/*-after-symlink.yml`, `deploy/rollback.yml`.

### F-TRACE-03 — Headless CMS architecture confirmed
`wagtail_headless_preview` is present in `src/requirements/base.txt`,
confirming Wagtail operates as a content API (headless) rather than
server-rendering pages directly, consistent with a Next.js frontend
consuming it. The exact API contract (REST vs GraphQL, endpoint shape) is
not yet traced — this is the next open item under 1.2.

**Evidence:** `src/requirements/base.txt` entry `wagtail_headless_preview==0.8.0`.

### F-TRACE-04 — Two parallel CI systems present
Both `.github/workflows/` (five workflows: `ci-backend.yml`,
`ci-frontend.yml`, `deploy-staging.yml`, `deploy-production.yml`,
`test-staging-deploy.yml`) and `.circleci/config.yml` exist in the same
repository. Which is actually active/authoritative is not confirmed from
static inspection alone — flagged as an open question (see
state/known-unknowns.md).

**Evidence:** `.github/workflows/` file listing, `.circleci/config.yml`
presence.

### Open item — full request trace not yet done
None of the findings above trace an actual request hop-by-hop through code
(e.g. "render a page" from Next.js `pages/[slug].js` through the headless
API call to a specific Wagtail view/serializer and back). This is the
highest-priority remaining Phase 1 work — see Next steps.

---

## 1.3 — Convention Mining
Deferred. Per governance/audience-declaration.md, neither current audience
(new developer, general scope; AI agent, general scope) requires
module-type-specific convention mining (e.g. Wagtail block patterns, Next.js
container patterns). Revisit when backend-specific and frontend-specific
audiences are declared.

## 1.4 — Decision Archaeology
Blocked. No git history, PR descriptions, or design docs were available in
the reviewed archive (F-ANOM-02). Revisit if a full clone with history
becomes available.

## 1.5 — Anomaly Flagging
Partial — see F-ANOM-01 and F-ANOM-02 above. No dedicated anomaly-flagging
pass has been run; these were incidental findings from 1.1/1.2.

---

## Confidence
All findings above are Observation level (per operations/confidence-model.md)
— derived from config file contents and directory structure, not inference
about intent or design rationale. No patterns, conventions, or rules have
been claimed from this data; that is Phase 2 (Codify) work, not this
document's job.

## Next update
Highest priority: trace one full request end-to-end (F-TRACE-03's open item)
to produce the first real F-TRACE entry with named files/functions at each
hop — this is what the developer-guide render (Phase 3) depends on most
directly. Also worth resolving F-TRACE-04 (which CI system is authoritative)
since it affects any future contributor-facing documentation.
