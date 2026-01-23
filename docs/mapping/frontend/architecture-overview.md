# Frontend Architecture Overview

> **AI Context Note**: This document serves as both human documentation and AI context for autonomous frontend task execution.

## Project Structure Philosophy

The frontend follows a systematic, layered approach:

```
API Definition → Routing/Paths → Containers (Pages) → Components → Styling
```

### Development Flow

1. **API Layer**: Define data contracts and endpoints
2. **Routing Layer**: Establish URL patterns and navigation
3. **Container Layer**: Create page-level components (containers)
4. **Component Layer**: Build reusable UI components in batches
5. **Styling Layer**: Apply design system rules via Tailwind + design-system.css

## File Structure Patterns

```
frontend/
├── pages/              # Containers (page-level components)
│   ├── HomePage/
│   ├── ArticlePage/
│   └── DevPage/        # Example: dev project showcase
├── components/         # Reusable UI components
│   ├── common/         # Shared across pages
│   ├── forms/          # Form-specific components
│   └── blocks/         # Content block components
├── styles/
│   ├── design-system.css   # Custom CSS rules and variables
│   └── tailwind.config.js  # Tailwind configuration
└── api/                # API integration layer
```

## Component Development Batches

Components are developed in logical batches:

- **Navigation Batch**: Header, nav, breadcrumbs
- **Content Batch**: Article blocks, image galleries, text blocks
- **Form Batch**: Input fields, validation, submission
- **Layout Batch**: Grids, containers, responsive patterns

## Naming Conventions

### Components
- **PascalCase**: `HeroSection`, `ArticleCard`, `NavigationMenu`
- **Descriptive**: Component purpose should be clear from name
- **Scoped**: Group related components in folders

### CSS Classes
- **BEM-influenced**: `.hero-section`, `.article-card__title`
- **Utility-first**: Prefer Tailwind utilities
- **Custom classes**: Only in design-system.css for reusable patterns

## State Management

[TODO: Document state management approach - React Context, Redux, etc.]

## Routing Strategy

[TODO: Document routing approach - React Router, Next.js, etc.]

---

**Last Updated**: 2025-10-06
**AI Context Compatible**: Yes - This document serves as base context for frontend tasks