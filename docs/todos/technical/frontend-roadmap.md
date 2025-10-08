# Frontend Development Roadmap

## Current Focus: DevPages & Mobile Optimization

### DevPage Implementation
- [ ] {frontend} {feature} {dev-pages} Create DevPage and DevIndexPage frontend components
  - [x] Create DevIndexPage container component
  - [x] Create DevPage container component  
  - [x] Set up routing for dev pages
  - [x] Implement styling for dev project showcase
  - [x] Add responsive design for mobile/tablet
  - [ ] Connect to backend API endpoints
  - [ ] Add status indicators for applications (lipsync, image-cloud generator)
  - [ ] Implement project filtering and search functionality

### Mobile Responsiveness Priority Tasks
- [ ] {mobile} {layout} Highlights & Icon-Bullet → stack on mobile
  - Change layout to column (icon on top, text below)
  - Files: `frontend/components/Base/`, `frontend/components/`
- [x] {mobile} {layout} Hero text alignment  
  - Make sure hero text aligns cleanly on mobile (center/left depending on design)
- [x] {mobile} {layout} Apply stacked layout to all icon+text components
  - Ensure the same responsive pattern everywhere
- [x] {mobile} {layout} Baseline mobile margins/padding (use FictionaryPage as reference)
  - Currently pages are over-centered with too much side padding
- [ ] {mobile} {styling} Define consistent horizontal padding system for mobile
  - Example: px-4 (~1rem each side) on mobile, px-6 / px-8 on larger breakpoints
  - Files: `frontend/styles/design-system.css`, `frontend/styles/tokens.css`

### Bug Fixes
- [x] {frontend} {layout} {bug} Fix page header margin issue
  - Pages without page headers (homepage, fictionary page) still have top margins/spacing as if header is present

### Styling & Design System
- [x] {frontend} {styling} Remove legacy heading classes and replace with title-1 or other text classes
  - Continue to remove all legacy sections
- [x] {mobile} {styling} Clean up design-system.css 
  - Remove legacy classes and organize better
  - File: `frontend/styles/design-system.css`
- [ ] {mobile} {styling} Update tailwind.config.js with better documented breakpoints
  - File: `frontend/tailwind.config.js`
- [ ] {mobile} {styling} Audit components for inline styles that should be centralized
  - Priority: `frontend/pages/test-feature.js` - has extensive inline styles
  - Move inline styles to design system classes
- [x] {mobile} {styling} Implement mobile-first approach consistently
  - Review all components for mobile-first CSS patterns
- [ ] {mobile} {styling} Create reusable responsive patterns
  - Stack/unstack, visibility, adaptive spacing patterns

## Medium Priority

### Features
- [ ] {frontend} {feature} Implement dark mode toggle
  - Design toggle component, theme switching logic
  - CSS custom properties for theme variables
- [x] {frontend} {blocks} Create reusable component for image galleries
- [ ] {frontend} {performance} Optimize image loading times
  - Implement proper Next.js Image optimization
  - Add lazy loading for gallery components

### Auth System Frontend
- [ ] {frontend} {feature} {auth} Complete authentication UI
  - Files: `frontend/contexts/AuthContext.js` (partially done)
  - Create auth page containers: login, register, profile, password reset
  - Implement proper error handling and loading states
  - Add email verification flow
- [ ] {frontend} {feature} {auth} User dashboard implementation
  - User profile management interface
  - Account settings and preferences
  - Integration with backend auth endpoints

### Process Improvements  
- [ ] {frontend} {process} {documentation} Create standardized commands/process for new frontend page creation
  - Document frontend steps: container creation, component setup, routing configuration, styling patterns
  - Create CLI tools or templates for rapid page creation

### Testing Infrastructure
- [ ] {frontend} {testing} Set up Jest and React Testing Library
  - Configuration files: `frontend/jest.config.js` exists but needs review
  - Create test utilities and mocks
  - Reference: `docs/issues/epics/frontend_testing.md`
- [ ] {frontend} {testing} Write component tests for Base components
  - Priority: Button, Layout components
- [ ] {frontend} {testing} Add integration tests for key user flows

## Low Priority

### Performance & Testing
- [ ] {mobile} {performance} Reduce bundle size for mobile devices
  - Analyze bundle with webpack-bundle-analyzer
  - Implement code splitting and lazy loading
- [ ] {mobile} {testing} Test user flows on various mobile devices
  - BrowserStack or similar cross-device testing
- [ ] {mobile} {testing} Test responsive behavior across all breakpoints
  - Automated responsive testing setup

### Advanced Features
- [ ] {frontend} {feature} Progressive Web App (PWA) implementation
  - Service worker setup, offline functionality
- [ ] {frontend} {feature} Advanced search functionality
  - Search across different content types
  - Filtering and sorting capabilities
- [ ] {frontend} {feature} Internationalization improvements
  - Complete i18n setup for all components
  - Files: `frontend/i18n/` directory structure exists

### Component Architecture
- [x] {mobile} {styling} Implement mobile-first approach across components
- [x] {mobile} {styling} Create reusable responsive patterns (stack/unstack, visibility, adaptive spacing)
- [ ] {frontend} {architecture} Component composition patterns
  - Higher-order components for common functionality
  - Render props and compound component patterns

### Content Management
- [ ] {frontend} {feature} {content} Rich text editor improvements
  - Enhanced Wagtail block rendering
  - Custom block types for specialized content
- [ ] {frontend} {feature} {content} Image-text-generator integration
  - Frontend interface for the image-text-generator tools
  - Files: `image-text-generator/` directory integration

## Completed
- [x] {mobile} {styling} Fix navigation menu on small screens
- [x] {mobile} {bug} Hamburger menu doesn't open
- [x] {mobile} {bug} Fix Highlights content not rendering on mobile
- [x] {mobile} {docs} Create comprehensive mobile responsiveness documentation
- [x] {frontend} {setup} Component mapping to design system classes
- [x] {frontend} {setup} CSS tokens and design system foundation

## Notes
- Priority focus on mobile responsiveness as per user feedback
- DevPage implementation critical for showcasing projects  
- Legacy styling cleanup ongoing effort
- Auth system partially implemented, needs completion
- Component architecture follows established patterns in `frontend/components/Base/`
- Test infrastructure exists but needs expansion