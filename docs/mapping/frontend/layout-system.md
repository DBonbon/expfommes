# Frontend Layout System

> **Context**: Layout patterns and responsive design approach for the Fommes project

## Layout Philosophy

### Separation of Concerns
- **Layout Structure**: Handled by components and containers
- **Visual Styling**: Managed through design-system.css and Tailwind utilities
- **Responsive Behavior**: Mobile-first approach with systematic breakpoints

## Layout Patterns

### Container Pattern
```
Page Container → Section Containers → Content Blocks → Individual Components
```

### Grid System
- **Primary Grid**: CSS Grid for main layout areas
- **Component Grid**: Flexbox for component-level layouts
- **Responsive Grid**: Tailwind breakpoint utilities

## Z-Index Hierarchy

Current z-index system (needs documentation from actual implementation):

```css
/* Preliminary z-index scale - TO BE ANALYZED */
.z-background     { z-index: 0; }
.z-content        { z-index: 10; }
.z-hero-text      { z-index: 20; }    /* Should be BELOW images when scrolling */
.z-navigation     { z-index: 100; }
.z-dropdown       { z-index: 200; }
.z-modal          { z-index: 1000; }
```

### Known Layout Issues
- **Hero Text Z-Index**: Text layout component appears above images during scroll
- **Page Header Margins**: Pages without headers still have header spacing
- **Mobile Stacking**: Icon+text components need responsive stacking patterns

## Responsive Breakpoints

[TODO: Document actual breakpoint system from tailwind.config.js]

```css
/* Preliminary - needs analysis */
sm: 640px   /* Small devices */
md: 768px   /* Tablets */
lg: 1024px  /* Desktop */
xl: 1280px  /* Large desktop */
```

## Mobile-First Patterns

### Stacking Strategy
- **Desktop**: Side-by-side layouts (icon + text horizontal)
- **Mobile**: Stacked layouts (icon top, text below)

### Padding System
- **Mobile**: px-4 (~1rem each side)
- **Tablet**: px-6 
- **Desktop**: px-8

## Layout Components

### Hero Section
- **Structure**: Background image + text overlay
- **Issue**: Text layout z-index conflict during scroll
- **Location**: [TO BE ANALYZED]

### Navigation
- **Structure**: Header with responsive menu
- **Mobile**: Hamburger menu with scroll lock
- **Desktop**: Horizontal navigation

### Content Blocks
- **Highlights**: Icon + text patterns (need mobile stacking)
- **Articles**: Main content with sidebar options
- **Forms**: Validation patterns and responsive layouts

---

**Analysis Needed**:
1. Document actual z-index values in use
2. Map component file locations
3. Document current responsive patterns
4. Identify layout inconsistencies

**Last Updated**: 2025-10-06