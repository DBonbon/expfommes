# Content Task: Organize About Pages Structure

## Overview
- **Type**: pages
- **Priority**: Medium  
- **Owner**: Content Team
- **Created**: 2025-10-02
- **Status**: In Progress - Requirements Defined

## Objective
Organize and structure the "About" pages that sit behind the homepage to improve navigation, user experience, and content flow. Create a content hierarchy that connects homepage sections to detailed About pages and deeper articles.

## Problem Statement
- Homepage has compelling bullets/teasers (Hero, What We Do, How It Scales, Why This Will Work)
- Each section needs a "Learn More" destination with dedicated pages and deeper content
- Content exists but is scattered across current about pages and previous discussions
- Need efficient content creation workflow that maintains quality standards

## Content Architecture Goal
```
HOMEPAGE (Hero + 4 sections)
    ↓
ABOUT PAGES (detailed explanations)
    ↓  
DEEP DIVE ARTICLES/CASE STUDIES (examples, proof points)
```

## Current State Analysis

### Homepage Sections (fommes.org/en)
**NEW CONTENT (updated):**
- Hero - Bold claim about influence
- What We Do - Tools → Influencers → Viral → Adoption
- How It Scales - 4-stage adoption model  
- Why This Will Work - 5 strategic pillars
- Without Language That Speaks Equality... - (final updated section)

**OLD CONTENT (still published):**
- Everything after "Without Language That Speaks Equality..."

### Existing About Pages
- `/en/about` - Main about page
- `/en/about/tools` - Tool details
- `/en/about/motivation` - Why this matters
- `/en/about/opportunity` - The opportunity
- `/en/about/join-us` - How to participate

## Phase 1: Content Audit & Site Analysis
- [ ] {content} {audit} Visit fommes.org/en to capture updated homepage content
  - Document current homepage sections and messaging
  - Identify all existing "Learn More" or navigation paths
  - Note any broken or missing links
- [ ] {content} {audit} Visit all existing About pages to inventory current content
  - `/en/about` - Document content and structure
  - `/en/about/tools` - Extract tool-related content
  - `/en/about/motivation` - Capture motivation messaging
  - `/en/about/opportunity` - Document opportunity content
  - `/en/about/join-us` - Review participation content
- [ ] {content} {audit} Map existing content to new homepage structure
  - Identify which existing content aligns with new sections
  - Note content that needs updating or restructuring
  - Document gaps where new content is needed

## Phase 2: Content Mapping & Structure Design
- [ ] {content} {mapping} Create Content Inventory Matrix
  - Homepage Section → Target About Page mapping
  - Existing Content (from live site) documentation
  - Available Content (from previous chats) identification
  - Missing Content (gaps to fill) listing
  - Priority Level assignment
- [ ] {content} {structure} Design page hierarchy and navigation
  - Determine if current 4 about pages should be kept or restructured
  - Plan navigation flow between homepage and about pages
  - Design internal linking strategy between about pages
  - Plan CTAs and "Learn More" destinations
- [ ] {content} {structure} Define naming conventions and URLs
  - Standardize URL patterns (e.g., /about/how-it-works, /about/why-it-works)
  - Ensure SEO-friendly and intuitive navigation
  - Plan breadcrumb and navigation elements

## Phase 3: Content Organization & Creation
- [ ] {content} {organization} Reorganize existing content to match new structure
  - Redistribute current about page content to align with homepage sections
  - Update content to support new messaging framework
  - Ensure consistency across all about pages
- [ ] {content} {creation} Create missing content for homepage sections
  - Write detailed explanations for "What We Do" section
  - Develop "How It Scales" detailed content
  - Create "Why This Will Work" supporting content
  - Expand hero messaging with supporting details
- [ ] {content} {integration} Integrate content from previous chat discussions
  - Extract relevant concepts and frameworks from chat history
  - Adapt chat content to fit about page structure
  - Ensure consistent tone and messaging

## Phase 4: Review & Optimization
- [ ] {content} {review} Content quality and consistency review
  - Ensure all about pages support homepage messaging
  - Verify consistent tone and style across pages
  - Check for content gaps or redundancies
- [ ] {content} {seo} SEO optimization for all about pages
  - Optimize meta descriptions and page titles
  - Ensure proper heading hierarchy (H1-H6)
  - Add internal linking between related pages
- [ ] {content} {ux} User experience and navigation testing
  - Test navigation flow from homepage to about pages
  - Verify mobile responsiveness of content
  - Check accessibility compliance

## Required Decisions & Information Needed
- [ ] **Page Structure Decision**: 1 page per major section, or 1 page per bullet point?
- [ ] **Naming Conventions**: Confirm URL patterns and page naming
- [ ] **Content Access**: Can we view live pages directly, or need curl commands?
- [ ] **Chat Content**: Extract and organize relevant content from previous discussions

## Content Creation Workflow
1. **Site Analysis** - Use curl commands if needed to extract live content
2. **Content Mapping** - Create detailed matrix showing content gaps
3. **Template Creation** - Design consistent structure for all about pages  
4. **Incremental Writing** - Tackle content creation in priority order
5. **Integration** - Connect homepage CTAs to about pages
6. **Testing** - Verify navigation and user experience

## Success Criteria
- Clear navigation path from each homepage section to detailed about page
- Consistent content structure across all about pages
- Improved user engagement with about section
- Better content discoverability and flow
- Efficient content creation process that can be completed incrementally

## Dependencies
- **Technical**: Access to live site content (direct viewing or curl commands)
- **Content**: Previous chat discussions and existing content extraction
- **Design**: Integration with existing design system and navigation
- **Development**: Frontend implementation of navigation improvements

## Priority Order
1. **High Priority**: Content audit and mapping (foundational)
2. **High Priority**: Structure design and navigation planning
3. **Medium Priority**: Content creation and reorganization
4. **Medium Priority**: SEO and user experience optimization

## Estimated Timeline
- **Phase 1 (Audit)**: 2-3 days
- **Phase 2 (Mapping)**: 1-2 days  
- **Phase 3 (Content Creation)**: 1-2 weeks (depending on content volume)
- **Phase 4 (Review)**: 2-3 days

## Next Immediate Actions
1. Determine method for accessing live site content (direct view vs curl)
2. Begin content audit of homepage and existing about pages
3. Extract relevant content from previous chat discussions
4. Create content inventory matrix

## Notes
- Focus on efficient content creation workflow to meet time constraints
- Maintain quality standards while working incrementally
- Ensure content supports overall strategic messaging
- Plan for future content updates and maintenance 

