# Component Mapping to Design System Classes

## 🎯 **Project Overview & Architecture Decisions**

This document captures the complete frontend styling refactor that eliminated inline styles and established a component-agnostic design system for the Fommes platform.

### **Core Philosophy**
- **Separation of Concerns**: Styling separated from layout logic
- **Component Agnostic**: CSS classes work across any component type
- **Mobile-First**: All responsive behavior starts from mobile and scales up
- **Semantic Structure**: Class names describe purpose, not appearance
- **Self-Contained Typography**: Text elements manage their own spacing

### **Key Architectural Decisions**

#### **1. Semantic Block Hierarchy**
Instead of component-specific styles, we created semantic blocks:
- `.content-block` - Main content sections (Hero, Highlight, etc.)
- `.text-block` - Pure text content (Markdown, CodeBlock captions)
- `.media-block` - Media-focused content (Video, images)
- `.list-block` - Collections and grids (IconBullets, galleries)
- `.composite-block` - Complex combinations (FeatureBlock)

#### **2. Typography System**
- **Responsive by default**: All text scales from mobile to desktop (`text-base md:text-lg`)
- **Self-contained margins**: Each typography class handles its own spacing
- **Hierarchical naming**: `.title-1` through `.title-6`, `.display-hero`, `.display-1`, `.display-2`
- **No external margins**: Components don't add spacing to typography

#### **3. Layout Strategy**
- **Container responsibility**: Parent elements handle spacing between children
- **Internal padding**: Components handle their own internal spacing
- **Stack systems**: Vertical rhythm managed by container classes
- **Responsive breakpoints**: 768px (md:) primary breakpoint for mobile→desktop

#### **4. Grid & Spacing System**
- **CSS Variables**: `--space-sm`, `--space-md`, `--space-lg` for consistency
- **Mobile-first grids**: Start with single column, expand on larger screens
- **Gap-based spacing**: CSS Grid `gap` property for clean layouts

### **Problem-Solution Patterns**

#### **Inline Styles → Semantic Classes**
**Before:** `style="padding: 1rem; margin-bottom: 2rem; font-size: 1.5rem;"`
**After:** `className="content-block title-2"`

#### **Component-Specific CSS → Reusable System**
**Before:** `.highlight-component { ... }`, `.teaser-component { ... }`
**After:** `.content-block`, `.title-3`, `.media-default`

#### **Fixed Sizing → Responsive Design**
**Before:** `text-6xl` (always 60px)
**After:** `text-4xl md:text-6xl` (36px mobile → 60px desktop)

#### **Layout Coupling → Flexible Structure**
**Before:** Hardcoded layouts within components
**After:** Flexbox patterns that adapt to content

### **Responsive Design Rules**

#### **Typography Scaling**
- **Display sizes**: Hero text scales dramatically (text-4xl → text-6xl)
- **Body text**: Subtle scaling (text-base → text-lg)
- **Titles**: Progressive scaling based on hierarchy level

#### **Layout Patterns**
- **Mobile**: Vertical stack (icon/image → title → text → CTA)
- **Desktop**: Horizontal layout (icon/image + content side-by-side)
- **Breakpoint**: 768px (md:) for layout transformation

#### **Grid Behavior**
- **Mobile**: Single column or 2 columns max
- **Desktop**: 3-4 columns based on content type
- **Fictionary cards**: 2 mobile → 4 desktop

### **Color System Integration**
- **Brand Colors**: 
  - Primary: `#4e0256` (deep magenta) - buttons, accents
  - Accent: `#f78b93` (coral-pink) - footer, highlights
  - Authentic logo colors: Pink `#f8a4f9`, Orange `#f07636`
- **Usage**: Consistent application across all components
- **Footer**: Uses accent color background for brand consistency

---

## Layout Hierarchy

```
layout.js
├── header (full-width)
├── page-content (mobile: padding, desktop: padding + margins)
│   ├── page-content-header (page-section)
│   │   ├── title (self-contained margins)
│   │   ├── sub-title (optional, self-contained margins)
│   │   └── intro (optional, self-contained margins)
│   └── page-content-body (page-section stack)
│       ├── content-block (Hero, Highlight, etc.)
│       ├── content-block (...)
│       └── content-block (...)
└── footer (full-width)
```

## Design System Classes

### Layout Structure
- `.layout-header` - Body header (navigation, branding)
- `.layout-main` - Body main (primary content)
- `.layout-footer` - Body footer
- `.page-content` - Mobile: px-md py-0, Desktop: px-lg (responsive padding container)
- `.page-section` - Major page divisions (mb-xl)
- `.page-header` - Page title section (mb-xl)

### Content Block Types
- `.content-block` - Main content sections (mb-lg py-md) - includes internal vertical padding
- `.composite-block` - Media + text combinations (mb-md px-xs)
- `.text-block` - Pure text content (mb-md)
- `.media-block` - Media-focused content (mb-lg)
- `.action-block` - CTAs (mb-lg text-center)
- `.list-block` - Lists, grids, collections (mb-md)

### Layout Patterns
- `.stack` - Vertical rhythm (space-y-md, 16px gaps)
- `.stack-sm` - Tight vertical (space-y-sm, 8px gaps)
- `.stack-lg` - Loose vertical (space-y-lg, 24px gaps)
- `.stack-xl` - Extra loose vertical (space-y-xl, 32px gaps)

### Media Sizing
- `.media-default` - Mobile: w-full max-h-65vh, Desktop: max-h-80vh

### Typography (Self-Contained Margins)
- `.title-1` - mb-lg text-4xl (Largest titles)
- `.title-2` - mb-md text-2xl (Sub-headings)
- `.title-3` - mb-sm text-xl (Card titles)
- `.title-4` - mb-sm text-lg (Page content intro)
- `.title-5` - mb-xs text-base (Small titles)
- `.title-6` - mb-xs text-sm (Smallest titles)
- `.display-hero` - text-6xl font-bold (Hero)
- `.display-1` - text-5xl font-semibold mb-4 (Page header)
- `.display-2` - text-4xl font-semibold (Content block header)

### Icons
- `.icon-xs` - w-4 h-4 (16px)
- `.icon-sm` - w-5 h-5 (20px)
- `.icon-md` - w-6 h-6 (24px)
- `.icon-lg` - w-8 h-8 (32px)
- `.icon-xl` - w-12 h-12 (48px)
- `.icon-2xl` - w-16 h-16 (64px) - **NEW: For composite components**

## Component Mapping

### A. Layout Structure Components

| Component | Location | Current Class | New Class | Notes |
|-----------|----------|---------------|-----------|-------|
| Layout.js | Layout/ | Custom | `.layout-header`, `.layout-main`, `.layout-footer` | Body structure |
| PageContent.js | Content/ | Custom | `.page-content` | Responsive padding container |
| PageHeader.js | Content/ | Custom | `.page-header` | Page title section |
| StreamField.js | Content/ | Custom | `.stack` | Container for content blocks |

### B. Content Block Components

| Component | Location | Block Type | Mobile Layout | Desktop Layout | Notes |
|-----------|----------|------------|---------------|----------------|-------|
| **Hero** | Composite/ | `.content-block` | **As-is** | **As-is** | Keep current overlay system |
| **Highlight** | Composite/ | `.content-block` | Icon→Title→Text→CTA | Icon + (Title→Text→CTA) | Icons: `.icon-2xl` |
| **FeatureBlock** | Composite/ | `.content-block` | Image→Title→Text→CTA | Image + (Title→Text→CTA) | Images: `.media-default` |
| **Headline** | Composite/ | `.content-block` | Title→Text | Title→Text | Simple text block |
| **IconBullets** | Composite/ | `.list-block` | Icon→Title→Text (per item) | Icon + Title→Text (per item) | Icons: `.icon-2xl` |
| **Logos** | Composite/ | `.media-block` | Stacked logos | Grid of logos | Logo sizing TBD |
| **StandaloneCta** | Composite/ | `.action-block` | Centered CTA | Centered CTA | Simple |
| **Teaser** | Composite/ | `.content-block` | Image→Title→Text | Image + (Title→Text) | Images: `.media-default` |
| **FictionaryItem** | Composite/ | `.content-block` | Dictionary entry layout | Dictionary entry layout | Complex text structure |

### C. Content Components

| Component | Location | Block Type | Layout | Notes |
|-----------|----------|------------|--------|-------|
| **Markdown** | Content/ | `.text-block` | Simple text flow | Replace `px-mb` custom class |
| **RawHtml** | Content/ | `.text-block` | Simple text flow | Simple |
| **CodeBlock** | Content/ | `.media-block` | Code display | Replace `px-mb` custom class |
| **Video** | Content/ | `.media-block` | Media→Title | Replace `px-mb` custom class |
| **SEOInfo** | Content/ | `.text-block` | Hidden/meta | No visual impact |
| **StreamField** | Content/ | Container | `.stack` | Stacks content blocks |
| **WagtailUserbar** | Content/ | N/A | Admin only | No changes needed |

### D. Card Components

| Component | Location | Block Type | Usage | Notes |
|-----------|----------|------------|-------|-------|
| **ArticleCard** | Cards/ | `.composite-block` | In grids | `.card` + content structure |
| **Card** | Cards/ | `.composite-block` | In grids | `.card` + content structure |
| **IndexPageGallery** | Cards/ | `.list-block` | Gallery container | Grid of cards |

### E. Base Components

| Component | Location | Type | Changes | Notes |
|-----------|----------|------|---------|-------|
| **BaseAvatar** | Base/ | Element | None | Working fine |
| **BaseButton** | Base/ | Element | None | Working fine |
| **BaseCard** | Base/ | Element | None | Working fine |
| **BaseCTA** | Base/ | Element | None | Working fine |
| **BaseEmbed** | Base/ | Element | None | Working fine |
| **BaseIcon** | Base/ | Element | Size adjustments | Use `.icon-2xl` for composites |
| **BaseImage** | Base/ | Element | None | Working fine |
| **BaseLink** | Base/ | Element | None | Working fine |
| **BaseLogo** | Base/ | Element | None | Working fine |

### F. Domain & Other Components

| Component | Location | Block Type | Notes |
|-----------|----------|------------|-------|
| **DetailSnippet** | Domain/ | `.text-block` | Simple content |
| **Game** | Domain/ | `.content-block` | Complex layout |
| **GameDetails** | Domain/ | `.content-block` | Complex layout |
| **Product** | Domain/ | `.content-block` | Complex layout |

## Layout Patterns

### Mobile-First Approach
All composite components follow this pattern on mobile:
1. **Media/Icon** (`.media-default` or `.icon-2xl`)
2. **Header** (`.display-2`, `.title-1`, etc.)
3. **Subheading** (`.title-2`, `.title-3`, etc.)
4. **Intro** (`.title-4`)
5. **CTA** (`.btn` classes)

### Desktop Flexbox Layout
On desktop, components use flexbox:
- **Icons/Images**: Left side
- **Text Content**: Right side, stacked vertically

### Spacing Strategy
- **Between content blocks**: Handled by parent container (`.stack`)
- **Within content blocks**: Typography classes handle their own margins
- **Special cases**: Use stack classes (`.stack-sm`, `.stack-lg`) as needed

## Implementation Phases

### Phase 1a - Foundation ✅
1. Create mapping documentation
2. Add `.icon-2xl` class
3. Keep stack classes (legacy note)

### Phase 1b - Test Component
1. Update one component (Highlight) with `.content-block`
2. Test spacing behavior
3. Decide on stack integration

### Phase 2 - Content Blocks
1. Hero (keep as-is, just add classes)
2. Highlight, FeatureBlock, Headline
3. Markdown, CodeBlock, Video (remove `px-mb`)

### Phase 3 - Lists & Grids
1. IconBullets, IndexPageGallery
2. Card components

## Notes

- **Typography margins**: Self-contained for flexibility
- **Stack classes**: Available but use carefully to avoid double margins
- **Custom classes to remove**: `px-mb`, `content-block` (old), `max-h-component-xl`
- **Hero component**: Keep current behavior, it works well for both mobile/desktop
- **Icons**: Use `.icon-2xl` (64px) for composite components (2 levels up from current)
- **Images**: Use `.media-default` for responsive sizing (w-full max-h-65vh mobile, max-h-80vh desktop)

## TODO List

### High Priority
- **🎯 Large Screen Padding Issue**: Components with shadow/background (like Teaser cards) need internal padding on desktop. The `.content-block` padding is only vertical (py-md). Need to add horizontal padding for shadowed/card components on large screens.
  - **Affected**: Teaser, and likely other card-style components
  - **Solution**: Either update `.content-block` to include `px-md lg:px-lg` OR create `.card-content` variant
  - **Status**: Address after completing all component updates

- **🔧 Video Component API Issue**: Video component not rendering from StreamField
  - **Problem**: API returns `"video": 1` (ID only), but component expects full video object with `url`, `content_type`, etc.
  - **Cause**: Similar to CodeBlock issue - StreamField passes ID instead of expanded video data
  - **Solution**: Backend needs to expand video data in API, or frontend needs to handle video ID resolution
  - **Status**: Backend fix required

### Medium Priority
- **📋 CodeBlock Copy Utility**: Add copy-to-clipboard button for code blocks
  - **Feature**: Small copy icon in top-right corner of code blocks
  - **Implementation**: JavaScript copy functionality with visual feedback
  - **Status**: Frontend enhancement

- **📝 Markdown Component Testing**: Cannot test Markdown component
  - **Issue**: Markdown block not added to blocks.py StreamField definitions
  - **Action**: Add MarkDown block to appropriate StreamBlock classes
  - **Status**: Backend configuration needed

- **🎨 Design System Refinements**:
  - Review spacing consistency across all updated components
  - Test responsive behavior on various screen sizes
  - Validate typography hierarchy consistency

---

*Last updated: September 3, 2025*
*Status: Phase 2 - COMPLETE! All major components updated ✅*

## 🎉 **COMPLETION SUMMARY**

### ✅ **Successfully Updated Components:**
1. **Highlight** - Content block with responsive image/text layout
2. **Headline** - Text-centered component with icon and CTA
3. **Teaser** - Card-style content with hover effects
4. **IconBullets** - Responsive list with mobile-first icon layout
5. **Markdown** - Text content with semantic spacing
6. **CodeBlock** - Code display with language header
7. **Video** - Media component with responsive sizing
8. **FeatureBlock** - Complex layout with image, text, and customizable styling
9. **FictionaryItem** - Dictionary-style content with structured data

### 🎯 **Hero Component** - Preserved
- **Decision**: Kept as-is with inline styles due to complex positioning logic
- **Reason**: Works well for both mobile/desktop, sophisticated overlay system
- **Status**: No changes needed

### 🏗️ **Design System Achievements:**
- **Semantic Classes**: All components use `.content-block`, `.text-block`, `.media-block`, `.list-block`
- **Typography System**: Consistent `.title-1` through `.title-6`, `.display-hero`, etc.
- **Responsive Layout**: Mobile-first approach with consistent breakpoints
- **Spacing Strategy**: Typography self-contained margins + semantic block spacing
- **Icon System**: Standardized icon sizing with `.icon-2xl` for larger components

### 🔧 **Backend Fixes Applied:**
- **VideoBlock**: Added `get_api_representation()` for proper video data serialization
- **StreamField**: Added support for both `"code"` and `"code_block"` types

### 🎨 **Visual Improvements:**
- **Mobile Menu**: Fixed transparency issue - now solid white background
- **Hero Typography**: Made responsive (text scales properly mobile→desktop)
- **Fictionary Cards**: Added borders and centered titles
- **Footer**: Applied brand accent color background
- **Grid Spacing**: Fixed missing CSS variables for proper card spacing

### 📁 **File Structure**
- **CSS**: `frontend/styles/design-system.css` - All semantic classes
- **Tokens**: `frontend/styles/tokens.css` - CSS variables and spacing
- **Components**: Individual `.js` files updated with semantic classes
- **Documentation**: `docs/component-mapping.md` - This file

### 🔮 **Future Maintenance Guide**

#### **Adding New Components**
1. **Choose semantic block type**: `.content-block`, `.text-block`, `.media-block`, or `.list-block`
2. **Use typography classes**: `.title-1` through `.title-6`, `.display-*`
3. **Follow mobile-first**: Start mobile layout, add `md:` breakpoints
4. **Avoid custom margins**: Let typography classes handle spacing

#### **Modifying Existing Components**
1. **Check documentation**: Reference this file for current class usage
2. **Test responsiveness**: Verify mobile and desktop layouts
3. **Maintain semantic structure**: Don't break the block hierarchy
4. **Update documentation**: Keep this file current with changes

#### **Common Patterns**
- **Content blocks**: Always wrap in appropriate semantic block class
- **Typography**: Use hierarchy (`.title-1` > `.title-2` > `.title-3`)
- **Icons**: Use `.icon-2xl` for prominent display, `.icon-md` for inline
- **Media**: Use `.media-default` for responsive images/videos
- **Grids**: Use `.grid-index` for responsive card layouts

#### **Troubleshooting**
- **Spacing issues**: Check if CSS variables are defined in `tokens.css`
- **Responsive problems**: Verify mobile-first approach with proper breakpoints
- **Typography scaling**: Ensure responsive classes like `text-base md:text-lg`
- **Grid spacing**: Confirm `gap: var(--space-md)` has corresponding CSS variable

---

*Last updated: September 4, 2025*
*Status: **COMPLETE** - Production-ready responsive design system ✅*
*Next focus: New feature development with established patterns*
