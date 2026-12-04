\# Fommes

Wagtail/Django backend in src/. Next.js frontend in frontend/ (separate repo, gitignored here).

Production: Render (backend) + Vercel (frontend). No nginx in production.



\## Where commands run

\- Backend and docker-compose: WSL

\- Frontend dev server (npm run dev): PowerShell

\- Frontend generators (new container/component): WSL



\## Commands

\- Backend tests: docker-compose run --rm python test
- Frontend sync (after any page model, serializer or StreamField change): src/scripts/sync-backend-context.sh (WSL), commit the manifest, then frontend parity must be clean (D-075)

\- Frontend tests: cd frontend \&\& npm run test

\- Backend commit+push: ./.githooks/deploy-release.sh "<msg>" "<msg>" (WSL)

\- Frontend commit: run from frontend/, never from the root. Script: FRONTEND\_SCRIPT\_TBD



\## Rules

\- Work on feature/<kebab-case> branches. Never commit to main or develop.

\- Ask before deleting files or running migrations.

\- Don't touch .gitignore, LICENSE or README unasked.

\- Ask before editing src/teki/settings/base.py or src/teki/urls.py.

\- Never read .env or secrets/.

\- The auth app is named `customuser` (D-004).

\- Edits made in a Render shell are lost on restart (D-036).

\- Debugging: read docs/debug-log.md first. Write "suspect" unless the evidence is clear.

\- src/meta/decisions.md: read only the entries relevant to the task.

- Other decisions.md files (content/, governance/, images/, src/documentation/) are separate per-domain logs: read only when working in that area.
