# Documentation Migration Plan
**Project**: Fommes Documentation Restructuring  
**Created**: 2025-10-29  
**Status**: Planning Phase  
**Priority**: High (Foundation for future work)

---

## Executive Summary

### The Problem
- 24 items at root `/docs/` level (15 markdown files + 9 directories)
- Mixed concerns: AI, deployment, mobile, backend, frontend all intermixed
- Duplicate content and overlapping documentation
- Files misplaced (should be in backend/frontend subdirectories)
- Unclear hierarchy making navigation difficult

### The Goal
Migrate to a clean, organized structure:
```
docs/
├── README.md                    # Main documentation index
├── getting-started-guide.md     # Keep at root
├── setup/                       # Environment, deployment
├── development/                 # Developer guides, process
├── ai-autonomous/               # Move AI docs here
├── frontend/                    # Frontend-specific docs
├── backend/                     # Backend-specific docs
├── todos/                       # NEW: Already created ✓
└── reference/                   # Utilities, cheatsheets, decisions
```

### Success Criteria
- [ ] All files have clear, single location
- [ ] No duplicate content
- [ ] Easy navigation by domain (frontend/backend/ai/etc)
- [ ] Backward compatibility maintained (redirects/notes for moved files)

---

## Phase 1: Discovery & Mapping

### Step 1.1: Inventory Current Structure
**Objective**: Document every file and its current purpose

**Process**:
1. List all 24 root-level items
2. For each file, document:
   - Current location
   - Primary purpose/topic
   - Target audience (developer/admin/content editor)
   - Domain (frontend/backend/AI/deployment/etc)
   - Estimated size/complexity
   - Last modified date

**Output**: `MIGRATION_INVENTORY.md` spreadsheet-style document

**Action Required**: Run inventory script or manual documentation

---

### Step 1.2: Identify Duplicates & Overlaps
**Objective**: Find content that appears in multiple places

**Analysis Categories**:

#### A. **Exact Duplicates**
- Same content in multiple files
- Decision: Keep one, delete others
- Note locations in both old and new files

#### B. **Partial Overlaps**
- Similar content with slight variations
- Decision: Merge into single authoritative document
- Create cross-references where needed

#### C. **Domain Misplacement**
- Frontend docs at root level → move to `frontend/`
- Backend docs at root level → move to `backend/`
- AI docs at root level → move to `ai-autonomous/`

#### D. **Outdated Content**
- Superseded by newer documentation
- Decision: Archive or delete with note

**Output**: `DUPLICATE_ANALYSIS.md` with mappings:
```
DUPLICATE FOUND:
- File A: /docs/deployment-guide.md
- File B: /docs/setup/deployment.md
- Overlap: 80% identical content
- Recommendation: Keep File B, redirect File A
- Priority: Medium
```

---

### Step 1.3: Create Migration Mapping
**Objective**: Define exact source → destination for every file

**Mapping Format**:
```
| Current Path              | New Path                  | Action    | Priority | Blockers | Notes |
|---------------------------|---------------------------|-----------|----------|----------|-------|
| /docs/ai-learning.md      | /docs/ai-autonomous/      | MOVE      | High     | None     | Core AI doc |
| /docs/deploy-old.md       | /docs/archive/            | ARCHIVE   | Low      | None     | Outdated |
| /docs/frontend-guide.md   | /docs/frontend/README.md  | MOVE+MERGE| High     | Duplicate exists | Merge with existing |
```

**Priority Levels**:
- **URGENT**: Blocks current work, creates confusion
- **HIGH**: Important for daily workflow
- **MEDIUM**: Improves organization, not blocking
- **LOW**: Nice-to-have cleanup

**Output**: `MIGRATION_MAPPING.csv` or `.md` table

---

## Phase 2: Decision Framework

### Decision Tree for Each File

```
START → Is this file referenced in active code?
        ├─ YES → HIGH PRIORITY
        └─ NO  → Check next question

        → Does this file have duplicates?
        ├─ YES → Identify canonical version, mark others for merge/delete
        └─ NO  → Single file, easier to move

        → What domain does this belong to?
        ├─ Frontend → /docs/frontend/
        ├─ Backend  → /docs/backend/
        ├─ AI       → /docs/ai-autonomous/
        ├─ Setup    → /docs/setup/
        ├─ General  → /docs/development/
        └─ Archive  → /docs/archive/

        → Is content up-to-date?
        ├─ YES → Keep and move
        ├─ PARTIAL → Mark for review/update
        └─ NO  → Archive with timestamp
```

### Migration Actions

1. **MOVE**: File moves to new location unchanged
2. **MOVE+RENAME**: File moves and gets better name
3. **MERGE**: Combine with another file, create cross-references
4. **SPLIT**: Break large file into focused smaller files
5. **ARCHIVE**: Move to archive with date stamp
6. **DELETE**: Remove entirely (with git history preservation)
7. **UPDATE**: Significant content rewrite needed

---

## Phase 3: Execution Plan

### Week 1: High Priority / Urgent Files
**Goal**: Resolve blocking issues and most-referenced docs

**Tasks**:
- [ ] Move AI-related docs to `/docs/ai-autonomous/`
- [ ] Consolidate deployment documentation
- [ ] Fix broken internal links in priority files
- [ ] Create redirect notes for moved files

**Deliverable**: Top 10 files migrated, documented

---

### Week 2: Domain-Specific Organization
**Goal**: Move all frontend/backend docs to proper locations

**Tasks**:
- [ ] Audit all frontend-related docs → `/docs/frontend/`
- [ ] Audit all backend-related docs → `/docs/backend/`
- [ ] Create domain README.md files for each directory
- [ ] Update cross-references

**Deliverable**: Clear domain separation achieved

---

### Week 3: Duplicate Resolution
**Goal**: Merge/eliminate duplicate content

**Tasks**:
- [ ] Process all identified duplicates
- [ ] Merge overlapping documentation
- [ ] Create canonical versions
- [ ] Archive superseded files

**Deliverable**: Zero duplicate content

---

### Week 4: Cleanup & Validation
**Goal**: Polish structure and validate links

**Tasks**:
- [ ] Archive outdated documentation
- [ ] Create comprehensive `/docs/README.md` index
- [ ] Validate all internal links
- [ ] Document migration decisions for future reference

**Deliverable**: Clean, navigable documentation structure

---

## Phase 4: Maintenance & Ongoing

### New File Placement Rules

**When creating new documentation:**

1. **Identify domain first**:
   - Frontend feature? → `/docs/frontend/features/`
   - Backend API? → `/docs/backend/api/`
   - AI system? → `/docs/ai-autonomous/`
   - Deployment? → `/docs/setup/`

2. **Check for existing docs**:
   - Search before creating
   - Update existing rather than duplicate

3. **Use consistent naming**:
   - `feature-name-design.md` for design docs
   - `feature-name-implementation.md` for technical
   - `feature-name-worklog.md` for progress tracking

4. **Link immediately**:
   - Add to relevant README.md
   - Cross-reference related docs

---

## Tools & Automation

### Scripts to Create

1. **`scripts/migration_inventory.py`**
   - Scans docs directory
   - Generates inventory report
   - Identifies potential duplicates (by content similarity)

2. **`scripts/find_duplicates.py`**
   - Uses fuzzy matching to find similar content
   - Generates duplicate report
   - Suggests merge candidates

3. **`scripts/validate_links.py`**
   - Checks all markdown links
   - Reports broken links
   - Suggests fixes for moved files

4. **`scripts/move_with_redirect.py`**
   - Moves file to new location
   - Creates redirect note in old location
   - Updates git history

### VS Code Tasks

Add to `.vscode/tasks.json`:
```json
{
  "label": "Migration: Run Inventory",
  "type": "shell",
  "command": "python",
  "args": ["scripts/migration_inventory.py"]
},
{
  "label": "Migration: Find Duplicates",
  "type": "shell",
  "command": "python",
  "args": ["scripts/find_duplicates.py"]
},
{
  "label": "Migration: Validate Links",
  "type": "shell",
  "command": "python",
  "args": ["scripts/validate_links.py"]
}
```

---

## Risk Management

### Potential Issues

**1. Broken Links in Code**
- **Risk**: Code references old doc paths
- **Mitigation**: 
  - Create redirect notes
  - Search codebase for doc references before moving
  - Update import paths

**2. Lost Information**
- **Risk**: Important content deleted or lost in merge
- **Mitigation**:
  - Git history preserves everything
  - Archive rather than delete when uncertain
  - Review phase before finalizing deletions

**3. Merge Conflicts**
- **Risk**: Active work on files being moved
- **Mitigation**:
  - Announce migration plan to team
  - Work on staging branch
  - Merge during low-activity period

**4. Overwhelming Scope**
- **Risk**: Too much work, lose momentum
- **Mitigation**:
  - Break into small weekly sprints
  - Track progress visibly
  - Celebrate small wins

---

## Progress Tracking

### Migration Dashboard

Create `MIGRATION_STATUS.md`:

```markdown
# Documentation Migration Status

## Overall Progress
- Files Processed: 0/24 (0%)
- Duplicates Resolved: 0/X
- Links Validated: 0/Y
- Archives Created: 0/Z

## This Week's Focus
- [ ] Inventory completion
- [ ] Duplicate identification
- [ ] High-priority moves

## Completed
- [x] Migration plan created
- [ ] Inventory script written
- [ ] First batch moved

## Blockers
- None currently
```

---

## Communication Plan

### Stakeholders
- **You**: Primary decision maker and executor
- **Future You**: Needs clear documentation of decisions
- **Claude**: Needs updated context on structure

### Documentation
1. **Update `/docs/README.md`** after each phase
2. **Create `/docs/MIGRATION_LOG.md`** to track decisions
3. **Update project knowledge** for Claude's context

---

## Next Steps

### Immediate Actions (Today)

1. **Review this plan**
   - Agree on phases
   - Adjust timeline if needed
   - Identify any missing concerns

2. **Start Phase 1.1: Inventory**
   - Option A: Run automated inventory script (if we create it)
   - Option B: Manual documentation of current structure
   - **Decision needed**: Which approach?

3. **Set up tracking**
   - Create `MIGRATION_STATUS.md`
   - Add migration todos to `docs/todos/current-sprint.md`
   - Set weekly review cadence

### This Week

- [ ] Complete full inventory
- [ ] Identify top 5 most urgent files
- [ ] Create duplicate analysis report
- [ ] Move first 3-5 files as proof of concept

---

## Appendix

### Proposed Final Structure (Detailed)

```
docs/
├── README.md                           # Main index with links to all sections
├── getting-started-guide.md            # Quick start for new developers
│
├── setup/                              # Environment & deployment
│   ├── README.md
│   ├── local-development.md
│   ├── deployment-guide.md
│   ├── environment-variables.md
│   └── docker-configuration.md
│
├── development/                        # General development guides
│   ├── README.md
│   ├── code-style-guide.md
│   ├── git-workflow.md
│   ├── debugging-guide.md
│   └── testing-strategy.md
│
├── frontend/                           # Frontend-specific
│   ├── README.md
│   ├── architecture.md
│   ├── components/
│   ├── styling/
│   ├── features/
│   └── troubleshooting.md
│
├── backend/                            # Backend-specific
│   ├── README.md
│   ├── models.md
│   ├── api/
│   ├── database/
│   ├── authentication/
│   └── deployment.md
│
├── ai-autonomous/                      # AI system docs
│   ├── README.md
│   ├── ai-context-memory.md
│   ├── learning-patterns.md
│   └── integration-guide.md
│
├── todos/                              # Task management (DONE ✓)
│   ├── README.md
│   ├── current-sprint.md
│   ├── backlog.md
│   ├── campaigns/
│   ├── technical/
│   └── templates/
│
├── reference/                          # Quick references
│   ├── README.md
│   ├── api-cheatsheet.md
│   ├── utilities.md
│   └── design-decisions.md
│
└── archive/                            # Outdated but preserved docs
    ├── README.md
    └── [dated-documents]
```

---

## Success Metrics

**Migration Complete When**:
- [ ] All 24 root items processed
- [ ] Zero duplicate content
- [ ] All internal links valid
- [ ] Clear README.md in each directory
- [ ] Migration decisions documented
- [ ] Team can easily find any document

**Quality Indicators**:
- Average time to find a document < 30 seconds
- Zero "where is the doc for X?" questions
- New docs consistently placed correctly
- Migration maintenance time < 1 hour/month

---

**Let's start with Phase 1.1: Inventory. Ready to begin?**