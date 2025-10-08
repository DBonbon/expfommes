# Feature Documentation Index

This directory contains the **living memory system** for features in development. Each feature creates compounding knowledge that future features can build upon.

## Philosophy: Knowledge That Builds Upon Itself

This isn't just documentation - it's a **knowledge accumulation platform**:
- Every feature design becomes a reference for future features
- Every work log preserves context that compounds over time  
- Every decision creates precedent for faster future choices
- Patterns emerge and crystallize into reusable frameworks

## Living Memory Structure

```
docs/features/
├── templates/                    # Evolving templates for new features
│   ├── feature-design-template.md
│   └── work-log-template.md
├── patterns/                     # Extracted reusable patterns
│   └── README.md
├── [feature-name]-design.md      # Feature design documents
├── [feature-name]-worklog.md     # Development work logs  
└── README.md                     # This file
```

## Exponential Knowledge Growth

### Phase 1: Individual Feature Documentation
Each feature documents its own journey from problem to solution.

### Phase 2: Pattern Recognition  
After 3-5 similar features, common patterns emerge and get extracted.

### Phase 3: Framework Development
Extracted patterns become reusable frameworks and decision trees.

### Phase 4: Institutional Intelligence
Accumulated knowledge guides decisions automatically.

## How to Use

### 1. Creating New Feature Documentation
```bash
# Via VS Code Task (Recommended)
Ctrl+Shift+P > Tasks: Run Task > Create Feature Design Docs

# Or via command line
python scripts/create_feature_docs.py "Feature Name"
```

### 2. Working with Features
1. **Start**: Fill out the design document with research and planning
2. **Develop**: Log progress in the work log during development sessions
3. **Link**: Reference both files in your todo items
4. **Context**: Use work logs to resume work after interruptions

### 3. Linking to Todo System
```markdown
- [ ] {domain} {type} Feature Name
  - Brief description
  - Design: docs/features/feature-name-design.md
  - Progress: docs/features/feature-name-worklog.md
```

## Active Features

<!-- Add links to active feature docs here -->
*No active features yet*

## Completed Features

<!-- Archive links to completed features here -->
*No completed features yet*

## Templates Available

### Feature Design Template
- Problem statement and user stories
- Technical approach and alternatives
- Implementation plan and code structure
- Testing and deployment considerations

### Work Log Template
- Session-by-session progress tracking
- Context preservation for interruptions
- Code drafts and debugging notes
- Decision history and learnings

## Best Practices

### Design Documents
- **Start simple**: Fill in basic sections first, detail later
- **Research first**: Document alternatives before deciding
- **Update iteratively**: Design docs should evolve as you learn
- **Link everything**: Reference related docs, code, and todos

### Work Logs
- **Log frequently**: After each work session
- **Preserve context**: Note exactly where you stopped
- **Record decisions**: Capture why you chose specific approaches
- **Include code**: Paste important snippets and drafts

### Integration with Todo System
- **Keep todos thin**: One line + link to design doc
- **Update regularly**: Mark progress in both todos and work logs
- **Cross-reference**: Link between todos, design docs, and work logs
- **Archive properly**: Move completed features to archive section

## File Naming Convention

- **Design docs**: `[feature-name]-design.md`
- **Work logs**: `[feature-name]-worklog.md`
- **Use kebab-case**: lowercase with hyphens
- **Be descriptive**: Include key aspects in name

Examples:
- `user-registration-onboarding-design.md`
- `mobile-responsive-navigation-design.md`
- `image-text-generator-optimization-design.md`

## Related Documentation

- **Todo System**: `docs/todos/README.md`
- **Architecture Decisions**: `docs/decisions/`
- **Project Overview**: `README.md`