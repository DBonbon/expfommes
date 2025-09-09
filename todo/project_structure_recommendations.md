# Project Organization Recommendations

## Current Challenge
- Multiple scattered todo lists across the project
- Need for ongoing project tracking (academic outreach, social media campaigns)
- Current single-file structure insufficient for complex, multi-phase projects

## Recommended Structure

### 1. Hierarchical Todo Organization
```
todo/
├── project_todo.md (current main list)
├── campaigns/
│   ├── academic_outreach.md
│   ├── social_media.md
│   └── template_campaign.md
├── ongoing_projects/
│   ├── content_strategy.md
│   ├── partnerships.md
│   └── community_building.md
├── technical/
│   ├── backend_roadmap.md
│   ├── frontend_roadmap.md
│   └── infrastructure.md
└── archive/
    └── completed_projects/
```

### 2. Campaign-Specific Structure (Example: academic_outreach.md)
```markdown
# Academic Outreach Campaign

## Campaign Overview
- **Objective**: Build academic partnerships for publishing at Fommes
- **Timeline**: Ongoing, quarterly reviews
- **Success Metrics**: X partnerships, Y publications

## Phases
### Phase 1: Research & Identification
- [ ] Identify target academic institutions
- [ ] Research contact information for department heads
- [ ] Create prospect database

### Phase 2: Initial Outreach
- [ ] Draft email templates
- [ ] Create presentation materials
- [ ] Send initial contact emails (batch 1)

### Phase 3: Follow-up & Relationship Building
- [ ] Track responses and engagement
- [ ] Schedule meetings with interested parties
- [ ] Develop partnership agreements

## Contact Tracking
### Contacted
- [ ] Dr. Smith (University A) - Sent: 2025-09-04, Status: Awaiting response
- [ ] Prof. Johnson (University B) - Sent: 2025-09-04, Status: Interested

### To Contact
- [ ] Dr. Williams (University C) - Target date: 2025-09-10
- [ ] Prof. Davis (University D) - Target date: 2025-09-12

## Resources
- Email templates: `/campaigns/templates/academic_outreach_email.md`
- Presentation deck: `/campaigns/assets/fommes_academic_partnership.pdf`
```

### 3. Enhanced Tagging System
**Current**: `{frontend} {styling}`
**Proposed**: `{domain} {priority} {status} {timeline} {assignee}`

Examples:
- `{marketing} {high} {in-progress} {ongoing} {team}`
- `{dev} {medium} {blocked} {sprint-2} {alice}`
- `{content} {low} {planning} {q4-2025} {unassigned}`

### 4. Status Tracking
- `planning` - Task identified, not yet started
- `in-progress` - Actively working on
- `blocked` - Waiting for dependency
- `review` - Completed, awaiting approval
- `done` - Fully completed

### 5. Integration Tools Recommendation
Consider implementing:
- **GitHub Issues/Projects** for technical tasks
- **Notion/Airtable** for campaign management
- **Trello/Asana** for ongoing project tracking
- **Google Sheets** for contact/prospect tracking

## Next Steps
1. Audit all existing todo lists in the project
2. Categorize tasks into appropriate buckets
3. Migrate to new structure
4. Implement regular review cycles (weekly/monthly)
5. Set up automation for recurring tasks

## Benefits of New Structure
- Better visibility into ongoing campaigns
- Systematic tracking of outreach efforts
- Scalable for future projects
- Clear separation of concerns
- Historical tracking and learnings
