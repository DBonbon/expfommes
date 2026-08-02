# Fommes — New Hire README

*10-minute orientation. If you need more depth than this, see codebase-dna/discovery/findings.md for the underlying evidence.*

## What this is

A content-driven website with a **headless CMS backend** and a **separate frontend** that renders the pages. The CMS holds and manages content; it does not render the public-facing site directly. The frontend fetches content from the CMS and renders it.

## The two things that actually run in production

This repo contains a lot of directories (docs, scripts, archives, outreach material, etc.) — ignore all of that for now. Only two directories matter for running the app:

### `src/` — the backend
- **Django 5** + **Wagtail 6** (a CMS built on Django)
- Wagtail runs "headless" — meaning it exposes content through an API rather than rendering pages itself
- Sub-apps inside `src/`, each handling one concern:
  - `main/` — the primary Wagtail app: pages, content blocks, snippets, views, serializers. This is where most day-to-day content-modeling work happens.
  - `customuser/`, `customimage/`, `customdocument/` — customized versions of Wagtail's built-in user/image/document models
  - `sitesettings/` — global, site-wide settings (a standard Wagtail pattern)
  - `teki/` — the Django project root: settings, URL routing, WSGI entry point
  - `fields/`, `utils/` — shared code, not registered Django apps themselves

### `frontend/` — the frontend
- **Next.js**
- `pages/` — file-based routing (standard Next.js)
- `containers/` — one folder per page type (HomePage, ArticlePage, AuthorPage, CategoriesPage, ContactPage, and others) — this is likely where you'll spend time if you're building a new page type
- `api/` — the client-side layer that calls out to the backend's content API
- `i18n/` — internationalization/translations
- `cli/` — an internal code-generation tool (`npm run new`) for scaffolding new components/containers — worth knowing this exists before you hand-write boilerplate

## How it runs

**Locally (development):** `docker-compose.yml` at the repo root spins up three services — nginx, the Python/Django backend, and a Postgres+PostGIS database. This is dev-only.

**In production:** it's *not* docker-based. Deployment uses Ansible (see `deploy/`), which provisions the server directly:
- Backend runs under **uWSGI**
- Frontend runs under **PM2** (not `next start` directly)
- **nginx** sits in front of both, terminating SSL and reverse-proxying requests to the right process
- Releases use a symlink-based rollout (so a bad deploy can be rolled back)

**CI/CD:** there are workflow files in both `.github/workflows/` and `.circleci/config.yml`. Which one is actually authoritative isn't confirmed yet — if you're setting up a pipeline change, check with the team before assuming either one is the live system.

## Where to start, depending on what you're doing

- **Adding/changing content structure or CMS behavior** → `src/main/` (models, blocks, serializers)
- **Adding a new page type or UI** → `frontend/containers/`, using `frontend/cli` to scaffold rather than starting from scratch
- **Changing how frontend talks to backend** → `frontend/api/`
- **Local environment issues** → `docker-compose.yml`, `src/Dockerfile`, `frontend/Dockerfile`
- **Deployment issues** → `deploy/` (Ansible), not Docker

## What's known to be a bit messy (heads up, not blockers)

- `frontend/todelete/` — a directory that appears to be exactly what it sounds like. Ask before assuming it's safe to delete.
- Two CI systems exist side by side (GitHub Actions + CircleCI) — confirm which is live before relying on either.
- A stray file `src/=2.12.1` exists at the backend root — almost certainly a leftover from a broken pip install command, not a real config file.

## Going deeper

This README deliberately stops at the "get oriented" level. For a full evidence-backed breakdown of the repository (with file-level citations for every claim above), see `codebase-dna/discovery/findings.md`. For the rules the codebase is expected to follow once they're formally defined, see `codebase-dna/synthesis/constitution.md` (in progress, not yet populated).
