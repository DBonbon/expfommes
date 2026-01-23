# Documentation Design plan
**Project**: Fommes site restructuring
**Created**: 2026-01-20
**Status**: Planning Phase  
**Priority**: High
004-symbolic-community-design-netes.md
---
## Executive Summary

### The Problem
- Transform Fommes from a language-focused site to a comprehensive feminist hub with 4 main branches:

- Voices - Community member spaces (any single-axis feminist topic)
- Tools - IT tools available to all
- Projects - Specific instances/events using tools + members
- Knowledge - Educational content on symbolic bias across domains

# COMPREHENSIVE RECAP: Fommes Site Redesign

Let me summarize everything we've decided and what we intend to achieve.

---

## **CONTEXT: THE TRANSFORMATION**

### **FROM (Current State):**
- **Scope:** Focused exclusively on gendered language bias
- **Sections:** Voices (3 authors on language), Fictionary (language tool), Stories (language articles), About, Dev
- **Audience:** Narrow - language activists and researchers

### **TO (New State):**
- **Scope:** Expanded to all single-axis feminism + symbolic bias across domains
- **Structure:** Four distinct branches with clear purposes
- **Audience:** Broader - any single-axis feminist activist, researcher, or interested party

---

## **THE FOUR BRANCHES ARCHITECTURE**

### **BRANCH 1: VOICES (Community/Members)**
**URL:** `/voices/`

**What it is:**
- Platform for single-axis feminist activists and organizations
- Free hosting for individual member spaces
- Members can work on ANY single-axis feminist topic (not just language)

**What members get:**
- Their own "mini-site" at `/voices/[member-slug]/`
- Dynamic menu structure reflecting their page hierarchy
- Ability to create pages and sub-pages (children) as they wish
- Full editorial control over their content

**Current → New:**
- **Keep:** `/voices/` URL structure, existing authors (donbonbon, alina-g, cinas)
- **Expand:** Allow any single-axis feminist topic, not just language
- **Add:** Join/membership process, member directory with discovery

**Technical:**
- Members create their own page tree under their parent page
- Children pages automatically appear in their menu (already working in your current system)
- Member has editor permissions for their section only

---

### **BRANCH 2: TOOLS (IT Tools)**
**URL:** `/tools/`

**What it is:**
- General toolkit available to all community members
- Includes existing and future tools

**Tools to include:**
- **Fictionary** (MOVE from `/fictionary/` to `/tools/fictionary/`)
- **Publication Builder** (MOVE from `/about/tools/publication/`)
- **Enterprise Collaboration** (MOVE from `/about/tools/enterprise-collaboration/`)
- **Search Algorithm** (NEW or from dev)
- **Future tools** as developed

**Current → New:**
- **Consolidate:** All tools under `/tools/` parent section
- **Standardize:** Each tool gets consistent structure (overview, how-to-use, access)
- **Organize:** Tools index page listing all available tools

**Technical:**
- Each tool = ToolPage model
- Tools parent page at `/tools/`
- Some tools may be simple informational pages, others link to functional interfaces

---

### **BRANCH 3: PROJECTS (IT Instances)**
**URL:** `/projects/`

**What it is:**
- Tailored actions where specific tools are customized for specific causes
- "Events" - can be temporary or ongoing
- Hybrid of tool + members + specific objective

**Examples:**
- Research groups using tools for specific questions
- Custom algorithm developed for legal case
- Collaborative project between multiple members using platform tools

**Includes:**
- **Research Collective** (MOVE from `/dev/research-collective/` to `/projects/research-collective/`)
- Other instances from `/dev/` that fit this category
- Future projects as created

**Current → New:**
- **Create new:** Projects parent section didn't exist clearly before
- **Organize:** Dev section content categorized into Projects vs Tools
- **Structure:** Each project shows: description, participants (linked to voices), tools used (linked to tools), status, outputs

**Technical:**
- ProjectPage model
- Relationships to VoicePage (participants) and ToolPage (tools used)
- Status field (planning/active/completed)
- Timeline/updates capability

---

### **BRANCH 4: KNOWLEDGE (Symbolic Bias Work)**
**URL:** `/knowledge/`

**What it is:**
- Educational resource on symbolic bias across domains
- Each domain = mini-site with consistent structure
- Fommes editorial content (not member-generated, though links to member work)

**Domains:**
- **Language** (expand current content)
- **Media** (NEW)
- **Law** (future)
- **Healthcare** (future)
- **Technology** (future)
- [Other domains as developed]

**Each domain mini-site includes:**
- **Overview:** What is this bias?
- **How It Works:** Mechanisms and examples
- **Why It Matters:** Impact evidence
- **Articles:** Curated educational content
- **Tools:** Links to relevant tools in Tools branch
- **Research:** Academic papers, evidence
- **Projects:** Links to active projects addressing this bias
- **Member Work:** Links to voices posts on this topic

**Current → New:**
- **Create new:** Knowledge parent section (didn't exist)
- **Migrate:** Language-related content from `/stories/` and scattered pages
- **Structure:** Each domain as child of Knowledge with consistent sub-structure
- **Separate:** Fommes editorial voice (Knowledge) from member content (Voices)

**Technical:**
- KnowledgeDomain model (parent for each domain)
- Each domain has standard children pages (overview, how-it-works, etc.)
- Sidebar navigation showing domain structure
- Links to related content in other branches

---

## **SUPPORTING SECTIONS**

### **ABOUT**
**URL:** `/about/`

**What stays:**
- Mission/Vision
- Team
- Contact
- General Fommes information

**What moves OUT:**
- Tools section → to `/tools/`
- Complex "how it works, why it works" → Streamlined or to `/knowledge/`

---

### **STORIES**
**Status:** TO BE DECIDED

**Question for you:** What is this section?
- If member blog posts → Integrate into `/voices/[member]/`
- If Fommes editorial → Integrate into `/knowledge/`
- If general blog → Keep separate or archive

---

### **DEV**
**Status:** TO BE REORGANIZED

**Content categorization:**
- Items that are instances → MOVE to `/projects/`
- Items that are tools → MOVE to `/tools/`
- Items still in development → Keep in `/dev/` or hide until ready

---

## **NAVIGATION STRUCTURE**

### **Main Navigation (Top Level - Always Visible):**
```
[Fommes Logo] | Voices | Tools | Projects | Knowledge | About
```

### **Secondary Navigation (Contextual):**

**In Knowledge sections:**
- **Sidebar navigation** showing:
  - Current domain's sub-pages (Overview, How It Works, etc.)
  - Links to other domains

**In Voices (member pages):**
- **Dynamic in-page menu** reflecting:
  - Member's page hierarchy (children pages they created)
  - Automatically generated from their page tree structure

**In Tools:**
- Simple listing or categorized if many tools

**In Projects:**
- Filters: Active/Completed, By topic, By tools used

---

## **MEMBER AUTONOMY MODEL**

Members get autonomy through:
1. **Content creation:** Can create pages and sub-pages under their space
2. **Dynamic menu:** Their menu auto-reflects their page structure
3. **Editorial control:** Full editing rights over their section
4. **Structure freedom:** They decide how to organize their content

**NOT through:**
- Custom URLs/subdomains (at least initially - technically possible later)
- Custom design/branding (unified Fommes design system)

---

## **DESIGN INSPIRATION REFERENCES**

You mentioned:

**GitBook** (https://gitbook.com/docs)
- For: Overall site and knowledge sections
- Characteristics: Clean sidebar navigation, clear hierarchy, documentation-style

**GitHub People Directory** (https://github.com/orgs/anthropics/people)
- For: Member directory/listing
- Characteristics: Grid/list view, filtering, clear profiles

**Note:** These inform design, but we're focusing on architecture/models first, design second.

---

## **TECHNICAL REQUIREMENTS**

### **What you already have working:**
✅ Wagtail multi-language support (en, he, de, ja)
✅ Author pages with children structure
✅ Serializers exposing children pages
✅ Next.js frontend consuming Wagtail API
✅ Dynamic menu generation from page tree

### **What needs to be built:**
- New page models (KnowledgeDomain, ProjectPage, ToolPage)
- Reorganized URL structure
- Content migration from old to new structure
- Sidebar navigation for Knowledge sections
- Member directory/discovery functionality
- Relationships between branches (projects ↔ members, projects ↔ tools, knowledge ↔ member work)

---

## **CONTENT MIGRATION MAP**

| Current Location | New Location | Action |
|-----------------|--------------|---------|
| `/voices/` | `/voices/` | **KEEP** - expand scope |
| `/fictionary/` | `/tools/fictionary/` | **MOVE** |
| `/about/tools/*` | `/tools/` | **MOVE** & restructure |
| `/dev/research-collective/` | `/projects/research-collective/` | **MOVE** |
| `/dev/*` (other) | `/tools/` or `/projects/` | **CATEGORIZE** & move |
| `/stories/` | **TBD** | **DECIDE** where this belongs |
| Language content (scattered) | `/knowledge/language/` | **CONSOLIDATE** |
| `/about/` (complex pages) | `/about/` (simplified) | **STREAMLINE** |

---

## **DESIGN PRINCIPLES**

1. **Member autonomy** through structure, not just cosmetics
2. **Clear separation** between Fommes editorial (Knowledge) and member content (Voices)
3. **Interconnection** between branches via explicit links
4. **Scalability** - structure works with 10 members or 1000
5. **Discoverability** - clear navigation at each level
6. **Consistency** - each branch has predictable internal structure

---

## **OPEN QUESTIONS NEEDING ANSWERS**

Before we proceed to action plan:

### **1. Stories Section:**
What is `/stories/` and where should it go?

### **2. Dev Section Content:**
Can you list what's currently in `/dev/` (besides research-collective) so we can categorize as Tools vs Projects?

### **3. Priority:**
Which branch should we implement FIRST?
- Knowledge (most new structure)?
- Tools (consolidation)?
- Projects (most complex)?
- Voices (expansion of existing)?

### **4. Migration Strategy:**
- Build new structure alongside old, then migrate?
- Or migrate section by section?

---

## **CONFIRMATION NEEDED**

Does this recap accurately capture:
- ✅ The transformation vision?
- ✅ The four branches structure?
- ✅ The navigation approach?
- ✅ The member autonomy model?
- ✅ What needs to be built/changed?

