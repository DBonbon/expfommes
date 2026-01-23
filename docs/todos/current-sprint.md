# Current Sprint - Week of October 2, 2025

## Sprint Goal
Complete mobile responsiveness improvements and populate comprehensive todo system

## Active Tasks

### High Priority (This Week)
- [x] {frontend} {bug} Fix page header margin issue - Pages without page headers (homepage, fictionary page) still have top margins/spacing as if header is present
- [ ] {mobile} {layout} Highlights & Icon-Bullet → stack on mobile - Change layout to column (icon on top, text below)
  - Files: `frontend/components/` - update icon+text components for responsive stacking
- [ ] {mobile} {styling} Define consistent horizontal padding system for mobile - Example: px-4 (~1rem each side) on mobile, px-6 / px-8 on larger breakpoints
  - Files: `frontend/styles/design-system.css`, `frontend/styles/tokens.css`
- [ ] {backend} {feature} {dev-pages} Complete DevPage backend URL routing
  - File: `src/main/urls.py` - add DevPage and DevIndexPage URL patterns
  - Reference: DevPage model already exists at `src/main/pages/dev.py`

### Medium Priority (If Time Permits)
- [ ] {frontend} {feature} {enhancement} Implement Lucide React icon system with modern effects
  - Replace boring icons with Lucide React library and add hover effects (scale, glow, float)
  - Files: Install `lucide-react`, create reusable Icon component, update all icon usage
  - Reference: `docs/todos/features/lucide-react-icon-system.md`
- [ ] {mobile} {styling} Clean up design-system.css - Remove legacy classes and organize better
  - File: `frontend/styles/design-system.css` - remove unused classes, improve organization
- [ ] {mobile} {styling} Update tailwind.config.js with better documented breakpoints
  - File: `frontend/tailwind.config.js` - add clear breakpoint documentation
- [ ] {mobile} {styling} Audit components for inline styles that should be centralized
  - Focus on: `frontend/pages/test-feature.js` and similar files with inline styles
- [ ] {frontend} {feature} {dev-pages} Create DevPage frontend components
  - Create: `frontend/containers/DevPageContainer.js`, `frontend/containers/DevIndexPageContainer.js`
  - Update: `frontend/pages/[...slug].js` for routing

### Low Priority (Future)
- [ ] {backend} {feature} {auth} User Registration Onboarding
  - Automatic workspace creation with email notifications and user guidance
  - Design: docs/features/user-registration-onboarding-design.md
  - Progress: docs/features/user-registration-onboarding-worklog.md
  - Context: Auth system partially implemented in `src/customuser/` and `frontend/contexts/AuthContext.js`
- [ ] {backend} {process} Create standardized commands/process for new page creation
  - Document backend steps: model creation, serializer setup, URL routing, admin configuration
- [ ] {content} {planning} Finalize image-text-generator plan
  - Review: `image-text-generator/` directory structure and requirements
- [ ] {backend} {feature} Add status tracking for small applications
  - DevPage model needs status field implementation for lipsync, image-cloud generator projects

## Completed This Sprint
- [x] {project-mgmt} Setup new todo folder structure
- [x] {project-mgmt} Audit existing todo files

## Notes
- New todo system implemented using docs/todos/ structure
- VS Code tasks.json configured for automation
- Templates created for different work types

## Next Sprint Preview
- DevPage backend implementation
- Mobile responsiveness improvements
- Academic outreach campaign setup