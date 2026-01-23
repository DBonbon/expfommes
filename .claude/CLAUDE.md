# Project: Fommes

## Purpose
Gender-Equal Language Platform

---

## Tech Stack
- Next.js
- Wagtail (Django CMS)
- React
- Docker-compose
- nginx

---

## Key Commands

### Development
- `docker-compose up`: Start development environment
- `docker-compose down`: Stop development environment
- `make [command]`: Run make commands (see Makefile)

### Testing
- `[test command]`: [description - TO BE FILLED]

### Build/Deploy
- `docker-compose build`: Build Docker images
- `[deploy command]`: [description - TO BE FILLED]

---

## Code Conventions

### Style
- Python: Follow PEP 8, use flake8 for linting
- JavaScript/React: Follow project .editorconfig
- Use type hints in Python where applicable

### Patterns
- Component-based architecture (React)
- Django patterns for backend
- Docker-based development workflow

---

## Workflow Preferences

### Execution Mode
- Recap before execution for changes >5 lines
- Use incremental commits after logical changes

### Testing Requirements
- [Testing approach - TO BE FILLED]

### Commit Strategy
- Incremental commits after each logical change
- Descriptive commit messages
- Follow conventional commits format

---

## Common Tasks

### Docker Management
- Start/stop services
- View logs
- Rebuild containers

### Content Management
- Wagtail admin tasks
- Content migrations
- Image optimization

---

## Project Structure Notes
- Main codebase: `/src` (backend), `/frontend` (Next.js)
- Docker configs: `/docker`, `docker-compose.yml`
- Scripts: `/scripts`
- Documentation: See `/meta/reference/` for project-specific docs

---

## For More Details
- Project context: `@meta/state/project-context.md`
- Decisions: See `/meta/decisions/` for architectural decision records
- Lessons: See `LESSONS.md` for accumulated learnings
