# Content File Organization Structure

## Directory Architecture

```
/content/
├── homepage/                  # Homepage section content
│   ├── hero.md               # Section 1: Mission & platform positioning
│   ├── tools.md              # Section 2: Creative freedom & capabilities
│   ├── video-clip.md         # Section 3: Business model demonstration
│   ├── why-this-works.md     # Section 4: Strategic evidence
│   ├── long-game.md          # Section 5: Institutional vision
│   └── call-to-action.md     # Section 6: Emotional urgency + action
├── about/                     # About page detailed content
│   ├── main.md               # /about - institutional vision
│   ├── tools.md              # /about/tools - detailed capabilities
│   ├── motivation.md         # /about/motivation - strategic evidence
│   ├── opportunity.md        # /about/opportunity - economic model
│   └── join-us.md           # /about/join-us - getting started
├── tools/                     # Tool documentation & examples
│   ├── gallery-showcases.md  # Visual content creation
│   ├── interactive-articles.md # Rich media articles
│   ├── smart-organization.md # Content management
│   └── format-flexibility.md # Cross-platform compatibility
├── case-studies/             # Proof points & evidence
│   ├── influencer-success/   # Success stories
│   ├── viral-content/        # Content that achieved viral status
│   ├── adoption-metrics/     # Language adoption data
│   └── platform-growth/      # Platform development evidence
├── dev-content/              # Style guides & workflow docs
│   ├── content-style-guide.md    # Tesla/iPhone principles
│   ├── content-creation-workflow.md # Creation & review process
│   ├── file-organization.md      # This document
│   ├── tesla-iphone-principles.md # Core content philosophy
│   └── review-workflows.md       # Quality assurance process
└── archive/                   # Historical versions & iterations
    ├── homepage-iterations/   # Previous homepage versions
    ├── strategic-decisions/   # Decision documentation
    ├── content-evolution/     # Major content changes
    └── deprecated/           # Outdated content for reference
```

## File Naming Standards

### General Rules
- **Lowercase with hyphens**: `content-style-guide.md`
- **Descriptive and specific**: `tesla-iphone-principles.md`
- **No abbreviations**: `motivation.md` not `motiv.md`
- **Logical hierarchy**: Related files grouped in directories

### Version Indicators
- **Date-based**: `homepage-notes-251008.md` (YYMMDD format)
- **Iteration-based**: `hero-v2.md` (for major revisions)
- **Status-based**: `tools-draft.md` (for work-in-progress)

### Content Type Indicators
- **Homepage sections**: Section name only (`hero.md`, `tools.md`)
- **About pages**: Page function (`main.md`, `tools.md`)
- **Documentation**: Purpose-based (`content-style-guide.md`)
- **Case studies**: Outcome-focused (`viral-content-analysis.md`)

## File Header Standards

### Required Header Format
```markdown
# [Content Title]
**Type**: [Homepage Section | About Page | Tool Doc | Case Study | Dev-Content]
**Status**: [Draft | Review | Published | Archive]
**Last Updated**: [YYYY-MM-DD]
**Related**: [Links to related content files]

## Strategic Purpose
[One-sentence explanation of why this content exists]

## Content Standards Applied
- [ ] Tesla/iPhone principles followed
- [ ] Concrete benefits over abstract vision
- [ ] Professional tone maintained
- [ ] Strategic depth demonstrated
- [ ] Clear next action provided

## Change Log
- [Date]: [Brief description of changes]
```

### Optional Header Elements
```markdown
**Homepage Section**: [Which of 6 sections this relates to]
**About Page Connection**: [Which about page this supports/expands]
**Implementation Status**: [Not Started | In Progress | Complete]
**Review Required**: [Yes/No and why]
**Dependencies**: [Other content that must exist first]
```

## Content Relationship Mapping

### Homepage → About Page Connections
```
homepage/hero.md → about/main.md
homepage/tools.md → about/tools.md
homepage/why-this-works.md → about/motivation.md
homepage/long-game.md → about/opportunity.md
homepage/call-to-action.md → about/join-us.md
```

### About Pages → Deep Content
```
about/tools.md → tools/[all tool documentation]
about/motivation.md → case-studies/adoption-metrics/
about/opportunity.md → case-studies/platform-growth/
about/join-us.md → tools/ + case-studies/influencer-success/
```

### Cross-Reference Standards
- **Relative paths**: `../about/tools.md` not absolute paths
- **Descriptive links**: `[Tool Documentation](../tools/gallery-showcases.md)`
- **Bidirectional**: If A links to B, B should reference A
- **Update coordination**: When content moves, update all references

## Archive Management

### What Gets Archived
- **Major content revisions**: When strategic direction changes
- **Deprecated messaging**: Content that no longer aligns with strategy
- **Experimental content**: Tests that didn't make it to production
- **Historical decisions**: Documentation of why certain choices were made

### Archive Organization
```
archive/
├── homepage-iterations/
│   ├── 2025-09-30-initial-structure/
│   ├── 2025-10-08-tesla-iphone-pivot/
│   └── readme.md (explains each iteration)
├── strategic-decisions/
│   ├── tesla-iphone-adoption.md
│   ├── institutional-vs-activist-tone.md
│   └── influencer-focus-rationale.md
└── content-evolution/
    ├── messaging-frameworks/
    ├── tone-experiments/
    └── audience-pivots/
```

### Archive File Naming
- **Date prefix**: `2025-10-08-content-name.md`
- **Reason suffix**: `hero-messaging-pre-tesla-approach.md`
- **Clear context**: File name should explain why it was archived

## Quality Control Through Organization

### Draft Content Management
- **Location**: Stay in appropriate content directory
- **Status**: Clearly marked in header as "Draft"
- **Review tracking**: Who needs to review before publication
- **Dependencies**: What other content must be complete first

### Review Workflow Integration
1. **Creator places in appropriate directory**
2. **File header indicates review status**
3. **Related content links updated when published**
4. **Archive previous version if major change**

### Content Coordination
- **Related updates**: When one file changes, which others need review?
- **Dependency management**: Content that can't be published until prerequisites exist
- **Version synchronization**: Keeping related content aligned

## Development Integration

### Content-Code Relationship
- **Content files inform StreamField structure**
- **File organization mirrors site navigation**
- **Content changes coordinate with technical releases**
- **Version control integrates content and code changes**

### Implementation Notes
```markdown
## Implementation Requirements
**StreamField Components**: [Which components needed]
**Navigation Updates**: [Menu/linking changes required]
**Media Assets**: [Images, videos, other assets needed]
**Performance Considerations**: [Loading, optimization notes]
```

## Scaling Considerations

### Team Growth
- **Clear directory purpose**: New team members understand organization
- **Consistent naming**: Easy to find and create related content
- **Template availability**: Standard structures for common content types
- **Review coordination**: Process doesn't break with more contributors

### Content Volume Growth
- **Subdirectory expansion**: How to organize when categories get large
- **Search and discovery**: Finding content when volume increases
- **Maintenance efficiency**: Keeping organization clean as content grows
- **Archive management**: Preventing clutter while preserving history

### Platform Evolution
- **New content types**: How to integrate new formats into organization
- **Feature additions**: Content organization for new platform capabilities
- **Strategic pivots**: Reorganizing when content strategy evolves
- **Multi-language**: Preparing structure for translated content

This organization system ensures that fommes.org content remains accessible, maintainable, and scalable while preserving strategic context and supporting efficient collaboration.