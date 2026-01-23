# Frontend Styling Guidelines

> **Context**: Styling approach, tools, and conventions for consistent design implementation

## Styling Philosophy

### Utility-First Approach
- **Primary**: Tailwind CSS utilities for rapid development
- **Custom**: design-system.css for project-specific patterns
- **Component-Scoped**: Minimal custom CSS, prefer utilities

### File Organization

```
styles/
├── design-system.css      # Custom rules, variables, design tokens
└── tailwind.config.js     # Tailwind configuration and extensions
```

## Design System Structure

### design-system.css Purpose
- **CSS Variables**: Design tokens (colors, spacing, typography)
- **Custom Components**: Reusable patterns not covered by Tailwind
- **Legacy Cleanup**: Gradual replacement of old CSS classes
- **Project-Specific**: Patterns unique to Fommes

### What Goes Where

**Tailwind Utilities** (Preferred):
```html
<div class="bg-blue-500 text-white p-4 rounded-lg shadow-md">
```

**design-system.css** (When needed):
```css
.hero-text-layout {
  /* Complex patterns that need custom CSS */
}

.title-1 {
  /* Typography scale not in Tailwind */
}
```

## Current Styling Issues

### Legacy Classes
- **Problem**: Old heading classes mixed with new `title-1` system
- **Solution**: Systematic replacement with design system classes
- **Priority**: Remove legacy classes, standardize typography

### Inline Styles
- **Problem**: Inline styles scattered across components
- **Solution**: Centralize common patterns in design-system.css
- **Priority**: Audit and consolidate inline styles

### Typography System
- **Current**: Mix of legacy headings and new title-* classes
- **Target**: Consistent title-1, title-2, etc. system
- **Implementation**: Replace h1, h2, etc. with semantic title classes

## Tailwind Configuration

### Custom Extensions Needed
[TODO: Document actual tailwind.config.js customizations]

```javascript
// Preliminary - needs analysis
module.exports = {
  theme: {
    extend: {
      colors: {
        // Project-specific colors
      },
      spacing: {
        // Custom spacing scale
      },
      typography: {
        // Custom typography settings
      }
    }
  }
}
```

### Responsive Design Tokens
- **Breakpoints**: Mobile-first breakpoint system
- **Spacing**: Consistent padding/margin scale
- **Typography**: Responsive font sizing

## Component Styling Patterns

### BEM-Influenced Naming
```css
/* Component base */
.article-card { }

/* Component variants */
.article-card--featured { }

/* Component elements */
.article-card__title { }
.article-card__excerpt { }
```

### Tailwind Integration
```html
<!-- Prefer utilities -->
<article class="bg-white rounded-lg shadow-md p-6">
  <h2 class="title-2 text-gray-900 mb-4">Article Title</h2>
  <p class="text-gray-600 leading-relaxed">Article excerpt...</p>
</article>
```

## Mobile Responsiveness

### Mobile-First Strategy
1. **Base Styles**: Mobile design first
2. **Breakpoint Up**: Add complexity for larger screens
3. **Touch-Friendly**: Ensure interactive elements are touch-accessible

### Common Responsive Patterns
- **Stacking**: `flex flex-col md:flex-row`
- **Hiding**: `hidden md:block`
- **Spacing**: `px-4 md:px-6 lg:px-8`

## Styling Maintenance

### Regular Cleanup Tasks
1. **Legacy Class Removal**: Replace old CSS classes
2. **Inline Style Audit**: Move inline styles to design system
3. **Utility Consolidation**: Create reusable patterns
4. **Performance Review**: Remove unused CSS

### Design System Evolution
- **Version Control**: Track design system changes
- **Documentation**: Update docs when patterns change
- **Testing**: Validate changes across components

---

**Analysis Needed**:
1. Document current design-system.css contents
2. Map tailwind.config.js customizations
3. Identify all legacy classes to replace
4. Audit inline styles across components

**Last Updated**: 2025-10-06