# Todo Management Workflow Guide

## Overview

This is a **living memory system** that evolves and grows exponentially with your project. It's designed not just for task management, but as a **knowledge accumulation platform** that builds context, preserves decisions, and creates institutional memory that compounds over time.

### Philosophy: Exponential Knowledge Growth

This system is built on the principle that:
- **Every task teaches something** → Captured knowledge becomes future context
- **Every decision creates precedent** → Design patterns emerge and scale
- **Every solution becomes reusable** → Problems solved once stay solved
- **Context compounds** → Future work builds on documented insights

The todo system stays simple, but the **underlying knowledge base grows exponentially**.

## System Architecture

### File Structure
```
docs/todos/
├── current-sprint.md           # Active work for current sprint/week
├── backlog.md                 # Future tasks and someday/maybe items
├── content-strategy.md        # Content and image-text-generator tasks
├── infrastructure.md          # Deployment and infrastructure tasks
├── campaigns/                 # Long-term marketing initiatives
│   ├── academic-outreach.md
│   └── social-media.md
├── technical/                 # Technical roadmaps
│   ├── frontend-roadmap.md
│   └── backend-roadmap.md
├── archive/                   # Completed work
│   └── completed-tasks.md
├── templates/                 # Templates for new work
│   ├── feature-template.md
│   ├── campaign-template.md
│   ├── bug-template.md
│   └── sprint-template.md
└── reports/                   # Generated reports
    └── weekly-report-*.md
```

### VS Code Integration
```
.vscode/tasks.json            # Automated tasks for todo management
scripts/
├── create_todo.py           # Create new todos from templates
├── archive_todos.py         # Archive completed work
├── weekly_report.py         # Generate progress reports
├── update_sprint.py         # Update sprint progress
└── sync_external.py         # Sync to external tools
```

## Daily Workflow

### 1. Starting a Work Session with Claude

1. **Check Current Sprint**: Open `docs/todos/current-sprint.md` to see active tasks
2. **Use Claude's Todo Tool**: For complex multi-step work, use Claude's `manage_todo_list` tool to break down tasks in real-time
3. **Update Progress**: Mark tasks as completed in both Claude's tool and the markdown files

**Example Claude Session:**
```
Me: "I want to implement the DevPage feature"
Claude: [Creates manage_todo_list with specific implementation steps]
Claude: [Works through each step, marking progress]
Me: [Sees real-time progress in VS Code]
```

### 2. Creating New Work

**Via VS Code Tasks** (Recommended):
1. Press `Ctrl+Shift+P`
2. Type "Tasks: Run Task"
3. Select appropriate task:
   - "Create New Feature Todo"
   - "Create New Campaign Todo"
   - "Create New Bug Todo"

**Manual Process**:
1. Copy appropriate template from `docs/todos/templates/`
2. Fill in details
3. Save to correct location

### 3. Weekly Planning

**Every Monday**:
1. Run `Generate Weekly Todo Report` task
2. Review `docs/todos/reports/latest-weekly-report.md`
3. Update `current-sprint.md` with week's priorities
4. Archive completed work if needed

**Every Friday**:
1. Run `Update Sprint Progress` task
2. Review week's accomplishments
3. Plan next week's focus areas

## Task Organization

### Tagging System

Use consistent tags in curly braces for categorization:

**Domain Tags**:
- `{frontend}` - Frontend development
- `{backend}` - Backend development  
- `{mobile}` - Mobile responsiveness
- `{content}` - Content creation/management
- `{marketing}` - Marketing initiatives
- `{infrastructure}` - Deployment/servers

**Priority Tags**:
- `{urgent}` - Needs immediate attention
- `{high}` - High priority
- `{medium}` - Medium priority  
- `{low}` - Low priority

**Type Tags**:
- `{feature}` - New feature development
- `{bug}` - Bug fixes
- `{enhancement}` - Improvements
- `{research}` - Research tasks
- `{documentation}` - Documentation work

**Example Task**:
```markdown
- [ ] {frontend} {high} {feature} Implement dark mode toggle - Add user preference storage and CSS variable switching
```

### File Guidelines

**current-sprint.md**:
- Keep to 8-12 active tasks maximum
- Focus on work for current week/sprint
- Update daily with progress

**backlog.md**:
- Store future work and ideas
- Organize by priority and effort
- Review weekly for sprint planning

**Campaign Files**:
- Long-term initiatives (3+ months)
- Include contact tracking and metrics
- Update monthly with progress

**Technical Roadmaps**:
- Domain-specific planning (frontend/backend)
- 3-6 month view of technical work
- Reference during architecture decisions

## Automation Tools

### VS Code Tasks

**Create New Feature Todo**:
- Prompts for feature details
- Creates file from template
- Places in appropriate location

**Archive Completed Todos**:
- Finds files with 90%+ completion
- Moves to archive with timestamp
- Updates completion log

**Generate Weekly Report**:
- Analyzes all todo files
- Creates progress summary
- Identifies focus areas

**Update Sprint Progress**:
- Updates current sprint metrics
- Adds daily standup entries
- Suggests next sprint tasks

**Sync External Tools**:
- Syncs high-level status to Notion/GitHub
- Sends Slack summaries
- Maintains external tool alignment

### Python Scripts

All scripts are in `scripts/` directory and can be run directly:

```bash
# Create new todo
python scripts/create_todo.py feature

# Generate weekly report  
python scripts/weekly_report.py

# Archive completed work
python scripts/archive_todos.py
```

## Integration with External Tools

### Notion Integration
- **Purpose**: High-level project overview and cross-project visibility
- **Sync**: Weekly summary data only, not detailed tasks
- **Setup**: Edit `docs/todos/sync-config.json` with API credentials

### GitHub Issues Integration  
- **Purpose**: Technical tasks and bug tracking
- **Sync**: Frontend/backend tasks only
- **Benefits**: Code-related discussion and PR linking

### Slack Integration
- **Purpose**: Team progress updates
- **Sync**: Weekly summary messages
- **Format**: High-level metrics and completion rates

## Best Practices

### 1. Single Source of Truth
- **Local markdown files** are the authoritative source
- External tools get summaries, not detailed task management
- Always update local files first

### 2. Regular Maintenance
- **Daily**: Update current sprint progress
- **Weekly**: Generate reports and plan next week
- **Monthly**: Review campaign progress and archive completed work

### 3. Task Granularity
- **Current Sprint**: Specific, actionable tasks (1-3 days each)
- **Backlog**: Larger features and ideas
- **Campaigns**: High-level milestones and phases

### 4. Context Preservation
- Include file paths and specific details in task descriptions
- Link related tasks and dependencies
- Document decisions and rationale

### 5. Template Usage
- Always use templates for consistency
- Customize templates for your specific workflow
- Update templates based on lessons learned

## Troubleshooting

### Common Issues

**"VS Code tasks not working"**:
- Ensure Python is installed and in PATH
- Check scripts have execute permissions
- Verify file paths in tasks.json

**"Weekly reports are empty"**:
- Check that todo files are in correct format
- Ensure tasks use `- [ ]` and `- [x]` format
- Verify file locations match expected structure

**"External sync failing"**:
- Check API credentials in sync-config.json
- Verify network connectivity
- Review error messages in terminal output

### Getting Help

1. **Check the scripts**: Most have built-in error messages
2. **Review file formats**: Ensure markdown follows expected patterns
3. **Test with simple examples**: Start with basic todos before complex workflows

## Future Enhancements

### Planned Features
- [ ] GitLab integration for issue tracking
- [ ] Automated todo creation from code comments
- [ ] Timeline visualization for campaign progress
- [ ] Smart task prioritization based on dependencies

### Customization Options
- Add new templates for specific work types
- Modify tagging system for your workflow
- Create custom VS Code tasks for specific processes
- Integrate with additional external tools

## Quick Reference

### File Locations
- **Active work**: `docs/todos/current-sprint.md`
- **Future work**: `docs/todos/backlog.md`
- **Templates**: `docs/todos/templates/`
- **Reports**: `docs/todos/reports/`

### VS Code Commands
- `Ctrl+Shift+P` → "Tasks: Run Task" → Select todo task
- `Ctrl+Shift+P` → "Markdown: Open Preview" → View formatted todos

### Daily Checklist
- [ ] Check current sprint for today's priorities
- [ ] Use Claude's manage_todo_list for complex work
- [ ] Update task progress in markdown files
- [ ] Add daily standup notes (if using sprint format)

This workflow scales from individual development to team collaboration while maintaining simplicity and effectiveness.