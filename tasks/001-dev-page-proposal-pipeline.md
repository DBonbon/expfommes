## 001-dev-page-proposal-pipeline.md
---

# Task 001: Dev Page Project Proposals Pipeline
**Type:** Feature Development & Content Pipeline
**Status:** In Progress
**Created:** 2025-10-27
**Completed:** [TBD]

---

## Goal
Create a systematic pipeline to generate and display project proposals on the Fommes dev page, enabling rapid project documentation from concept to published page.

---

## Context
We've identified:
1. Need for consistent project proposal format on dev pages
2. Existing frontend infrastructure (`PlatformPage.js`, `StreamField`, `PageContent`)
3. Backend Wagtail blocks available (`AppMetaBlock`, `HeadlineBlock`, `HighlightBlock`)
4. Goal to quickly communicate project ideas to Claude and execute
5. Need for backend template/command to populate pages programmatically

Current challenges:
- Struggled with outcome format in previous tests
- Have many project ideas but no systematic way to document them
- Need to define what questions to ask for each project

---

## Execution Steps

### Step 1: Define Project Proposal Content Schema
Create `/meta/templates/project-proposal-schema.md`:

```markdown
# Project Proposal Schema
**Purpose:** Standard questions and structure for documenting new project ideas

## Essential Information
- **Project Name:** [Title]
- **Project Type:** [app|game|quiz|tool|media|tutorial|api|experiment|art|sport]
- **One-line Description:** [Elevator pitch]
- **Problem Statement:** [What problem does this solve?]
- **Target Audience:** [Who is this for?]

## Development Details
- **Status:** [in_development|released|archived]
- **Start Date:** [YYYY-MM-DD]
- **Expected Release:** [YYYY-MM-DD or TBD]
- **Technologies:** [List: Python, React, Django, etc.]
- **Developers:** [Names/Emails]
- **Version:** [e.g., 0.1.0]

## Project Vision
- **Goals & Objectives:** [What are you trying to achieve?]
- **Key Features:** 
  - Feature 1
  - Feature 2
  - Feature 3
- **Unique Value:** [What makes this different/special?]
- **Use Cases:** 
  - Use case 1
  - Use case 2

## Visual & UX
- **Hero Image:** [Path or description]
- **Screenshots/Gallery:** [Paths or descriptions]
- **Icon:** [Path or icon name]

## Call-to-Action
- **Primary CTA:** [Text + Link] (e.g., "Try Demo" → /demo/project-name)
- **Secondary CTA:** [Text + Link] (e.g., "GitHub" → github.com/...)

## Additional Context
- **Related Projects:** [Links to similar projects]
- **Notes:** [Any other relevant information]
```

**Expected result:**
- `/meta/templates/project-proposal-schema.md` created
- Clear template for documenting new projects

---

### Step 2: Create Quick Capture Template
Create `/meta/templates/project-quick-capture.md`:

```markdown
# Quick Project Capture Template
**Purpose:** Minimal template for quickly capturing project ideas

## 3-Sentence Format
1. **What:** [What is this project?]
2. **Why:** [Why does it matter/what problem does it solve?]
3. **Who:** [Who is it for?]

## Quick Details
- Type: [project type]
- Tech: [main technologies]
- Status: [current status]

## Next Steps
- [ ] Expand to full proposal
- [ ] Create backend page structure
- [ ] Design frontend layout
- [ ] Add to project backlog
```

**Expected result:**
- `/meta/templates/project-quick-capture.md` created
- Fast capture method for fleeting ideas

---

### Step 3: Design Frontend Display Format
Create `/meta/state/dev-page-display-spec.md`:

```markdown
# Dev Page Display Specification
**Purpose:** Define how project proposals should be displayed on the website

## Page Structure
```
┌─────────────────────────────────────────┐
│ Page Header                              │
│ - Title: "Development Projects"         │
│ - Intro: Brief description              │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Hero Section (HeadlineBlock)            │
│ - Project Name                           │
│ - One-line description                   │
│ - Hero Image                             │
│ - Primary CTA                            │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Highlight Section (HighlightBlock)      │
│ - Problem Statement                      │
│ - Supporting image/illustration          │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Features (IconBulletsBlock)             │
│ - Key features with icons                │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ Project Meta (AppMetaBlock)             │
│ - Status, dates, technologies            │
│ - Developers, version                    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│ CTA Section (StandaloneCTABlock)        │
│ - Primary & secondary CTAs               │
└─────────────────────────────────────────┘
```

## Existing Components to Use
From `blocks.py`:
- `HeadlineBlock` → Hero section
- `HighlightBlock` → Problem/solution highlights
- `IconBulletsBlock` → Feature lists
- `AppMetaBlock` → Technical metadata
- `StandaloneCTABlock` → Call-to-actions
- `TeaserBlock` → Related projects

## Frontend Rendering
Uses existing pattern:
- Container: `PlatformPage.js`
- Layout: `PageContent` component
- Rendering: `StreamField` component
```

**Expected result:**
- `/meta/state/dev-page-display-spec.md` created
- Clear visualization of page structure
- Mapping of backend blocks to frontend display

---

### Step 4: Create Backend Management Command Template
Create `/meta/templates/create-project-page-command.py`:

```python
# management/commands/create_project_page.py
"""
Django management command to create project proposal pages

Usage:
  python manage.py create_project_page --json project-data.json
  python manage.py create_project_page --interactive
"""

from django.core.management.base import BaseCommand
import json

class Command(BaseCommand):
    help = 'Create a project proposal page from JSON or interactive input'

    def add_arguments(self, parser):
        parser.add_argument(
            '--json',
            type=str,
            help='Path to JSON file with project data'
        )
        parser.add_argument(
            '--interactive',
            action='store_true',
            help='Interactive mode to input project data'
        )

    def handle(self, *args, **options):
        if options['json']:
            self.create_from_json(options['json'])
        elif options['interactive']:
            self.create_interactive()
        else:
            self.stdout.write(self.style.ERROR(
                'Please specify --json or --interactive'
            ))

    def create_from_json(self, json_path):
        """Create page from JSON file"""
        # TODO: Implement JSON parsing and page creation
        pass

    def create_interactive(self):
        """Interactive mode for creating pages"""
        # TODO: Implement interactive input
        pass
```

**Expected result:**
- `/meta/templates/create-project-page-command.py` created
- Template for Django management command
- Ready to be implemented in backend

---

### Step 5: Create JSON Data Template
Create `/meta/templates/project-data-template.json`:

```json
{
  "project_name": "Example Project",
  "project_type": "app",
  "one_line_description": "A brief description of what this project does",
  "problem_statement": "The problem this project solves...",
  "target_audience": "Developers, students, etc.",
  
  "development": {
    "status": "in_development",
    "start_date": "2025-01-01",
    "expected_release": "2025-06-01",
    "technologies": ["Python", "React", "Django"],
    "developers": ["developer@example.com"],
    "version": "0.1.0"
  },
  
  "vision": {
    "goals": "Achieve X, Y, and Z...",
    "key_features": [
      "Feature 1 description",
      "Feature 2 description",
      "Feature 3 description"
    ],
    "unique_value": "What makes this special...",
    "use_cases": [
      "Use case 1",
      "Use case 2"
    ]
  },
  
  "visual": {
    "hero_image": "/path/to/hero.jpg",
    "screenshots": ["/path/to/screenshot1.jpg"],
    "icon": "FaRocket"
  },
  
  "cta": {
    "primary": {
      "text": "Try Demo",
      "url": "/demo/example-project"
    },
    "secondary": {
      "text": "View on GitHub",
      "url": "https://github.com/..."
    }
  }
}
```

**Expected result:**
- `/meta/templates/project-data-template.json` created
- Easy copy/paste template for new projects
- Clear data structure

---

### Step 6: Document the Pipeline Workflow
Create `/meta/state/project-proposal-workflow.md`:

```markdown
# Project Proposal Creation Workflow
**Purpose:** Step-by-step guide for creating new project proposals

## Quick Capture → Full Proposal → Published Page

### Phase 1: Capture the Idea (2 minutes)
1. Copy `/meta/templates/project-quick-capture.md`
2. Fill in 3-sentence format
3. Save to `/projects/ideas/[project-name]-idea.md`

### Phase 2: Expand to Full Proposal (15 minutes)
1. Copy `/meta/templates/project-proposal-schema.md`
2. Fill in all sections
3. Save to `/projects/proposals/[project-name]-proposal.md`

### Phase 3: Create JSON Data (5 minutes)
1. Copy `/meta/templates/project-data-template.json`
2. Fill in data from proposal
3. Save to `/projects/data/[project-name].json`

### Phase 4: Generate Backend Page (2 minutes)
```bash
python manage.py create_project_page --json projects/data/[project-name].json
```

### Phase 5: Verify Frontend Display
1. Visit `/dev/[project-name]` on local dev server
2. Check all sections render correctly
3. Test CTAs and links
4. Review on mobile/desktop

## Claude Interaction Pattern

### Quick Prompt for New Project:
```
I want to create a new project proposal for [PROJECT NAME].

Type: [app/game/tool/etc]
What: [1-sentence description]
Why: [problem it solves]
Who: [target audience]

Please help me create the full proposal using the project-proposal-schema template.
```

### Claude's Response Should Include:
- Filled-out proposal markdown
- Generated JSON data file
- Suggestions for images/icons
- Recommendations for technologies
```

**Expected result:**
- `/meta/state/project-proposal-workflow.md` created
- Clear step-by-step workflow
- Claude interaction patterns defined

---

## Verification Criteria

### Step 1-6 Complete When:
- [ ] All template files created in `/meta/templates/`
- [ ] All specification files created in `/meta/state/`
- [ ] Can copy templates to start new project proposals
- [ ] Have clear workflow to follow

### System Complete When:
- [ ] Backend management command implemented and tested
- [ ] Can generate project pages from JSON
- [ ] Frontend displays all sections correctly
- [ ] Can go from idea to published page in < 30 minutes
- [ ] Have created at least 3 test project proposals

---

## Related Documents
- **Block definitions:** `/mnt/project/blocks.py`
- **Frontend components:** `/mnt/project/combined_main_js.md`
- **Page structure:** `/mnt/project/PageContent_js.js`

---

## Next Steps After Completion
1. Create first real project proposal using this system
2. Gather feedback on display format
3. Iterate on templates based on usage
4. Consider automation improvements (AI-assisted filling)

---

**Last Updated:** 2025-10-27
**Dependencies:** Wagtail backend, React frontend, StreamField system

---

Would you like me to start executing Step 1 by creating the first template file?

