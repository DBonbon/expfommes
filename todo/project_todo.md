# Project TODO List

## How to use this list
- Use `- [ ]` for tasks that are not yet completed
- Use `- [x]` for completed tasks
- Each task has one or more tags in curly braces, e.g., {frontend}, {backend}, {urgent}
- You can add new categories as needed

## Tasks

### Frontend
- [ ] {frontend} {styling} line 167-171 -headings - are classes for richtext, replace them with title-1 or other text classes so we can delete the heading classes from file. then similarily continue to remove all the legacy sections. 
- [ ] {frontend} {feature} Implement dark mode toggle
- [ ] {frontend} {performance} Optimize image loading times
- [ ] {frontend} {blocks} Create reusable component for image galleries

### Backend
- [ ] {backend} {database} Optimize database queries for better performance
- [ ] {backend} {api} Create documentation for REST API endpoints
- [ ] {backend} {security} Implement rate limiting for API requests

### Content
- [ ] {content} {blocks} Create new Wagtail block types for featured content
- [ ] {content} {forms} Improve form validation messages
- [ ] {content} {SEO} Review and update meta descriptions for main pages

### Mobile
- [x] {mobile} {styling} Fix navigation menu on small screens
- [x] {mobile} {bug} Hamburger menu doesn't open - Implement toggle + ensure proper open/close, scroll lock, ESC close
- [ ] {mobile} {layout} Highlights & Icon-Bullet → stack on mobile - Change layout to column (icon on top, text below)
- [ ] {mobile} {layout} Hero text alignment - Make sure hero text aligns cleanly on mobile (center/left depending on design)
- [ ] {mobile} {layout} Apply stacked layout to all icon+text components - Ensure the same responsive pattern everywhere
- [x] {mobile} {bug} Fix Highlights content not rendering on mobile - Fix visibility so subheading, intro, CTA, and image render on ≤768px
- [ ] {mobile} {layout} Baseline mobile margins/padding (use FictionaryPage as reference) - Currently pages are over-centered with too much side padding
- [ ] {mobile} {styling} Define consistent horizontal padding system for mobile - Example: px-4 (~1rem each side) on mobile, px-6 / px-8 on larger breakpoints
- [ ] {mobile} {performance} Reduce bundle size for mobile devices
- [ ] {mobile} {testing} Test user flows on various mobile devices

### Mobile Styling Strategy
- [x] {mobile} {docs} Create comprehensive mobile responsiveness documentation
- [ ] {mobile} {styling} Clean up design-system.css - remove legacy classes and organize better
- [ ] {mobile} {styling} Update tailwind.config.js with better documented breakpoints
- [ ] {mobile} {styling} Audit components for inline styles that should be centralized
- [ ] {mobile} {styling} Implement mobile-first approach across components
- [ ] {mobile} {styling} Create reusable responsive patterns (stack/unstack, visibility, adaptive spacing)
- [ ] {mobile} {testing} Test responsive behavior across all breakpoints

### Infrastructure
- [ ] {infrastructure} {deployment} Streamline deployment process
- [ ] {infrastructure} {monitoring} Set up performance monitoring
- [ ] {infrastructure} {backup} Implement automated backup solution

### Documentation
- [ ] {docs} Update README.md with latest setup instructions
- [ ] {docs} Create onboarding documentation for new team members

## Completed Tasks
- [x] {frontend} {setup} Initialize frontend project structure
- [x] {backend} {setup} Configure basic Django settings
