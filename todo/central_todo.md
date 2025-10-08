# Centralized Project TODO List

---

## Backend

- [ ] {backend} {easy} Move dictionary under devindex - Relocate dictionary functionality under devindex. Section: Backend, main/pages
- [ ] {backend} {frontend} {feature} {medium-} Create messages system - Create backend + frontend messaging functionality. This is a new feature requiring both backend API and frontend interface
- [ ] {backend} {auth} {medium-} Set up Google login with allauth - Set up allauth packages on Wagtail for Google authentication. Check Django requirements and follow Python/Wagtail tutorials
- [ ] {backend} {low} Review and refactor main/blocks.py - Make main/blocks.py more coherent. Modify block merging as necessary and improve code organization
- [ ] {backend} {feature} {dev-pages} Create DevPage and DevIndexPage functionality - Full implementation including: DevIndexPage (intro + BodyBlock), DevPage (body + status + release_date + tags for technologies), DevIndexPageSerializer with get_first_image method similar to ArticleIndexPageSerializer, DevPageSerializer with all fields, status tracking for small applications (lipsync, image-cloud generator, etc.)
- [ ] {backend} {process} {documentation} Create standardized commands/process for new page creation - Document backend steps: model creation, serializer setup, URL routing, admin configuration to streamline future page development
- [ ] {backend} {i18n} {research} Review Wagtail locales documentation and translation plugins - Research best/cheapest translation plugins, verify current setup, document translation workflow for populating other languages
- [ ] {backend} {database} Optimize database queries for better performance
- [ ] {backend} {api} Create documentation for REST API endpoints
- [ ] {backend} {security} Implement rate limiting for API requests
- [ ] {backend} {deployment} Streamline deployment process
- [ ] {backend} {monitoring} Set up performance monitoring
- [ ] {backend} {backup} Implement automated backup solution
- [ ] {backend} {stage} Add scripts to folders_setup.sh to stage_folders_setup.sh, systemd jobs, and correct webservers vars in stage.yml
- [ ] {backend} {stage} Only run prod.yml until stage is handled
- [ ] {backend} {setup} Packages to install on droplets: net-tools

---

## Frontend

- [ ] {frontend} {layout} {bug} {easy} Fix hero text layout z-index - The hero text layout component is above the image when scrolling but should be below. This is specifically about the text layout component, not the entire hero component
- [ ] {frontend} {feature} {dev-pages} Create DevPage and DevIndexPage frontend components - Complete frontend implementation: containers, components, routing, styling for dev project showcase pages
- [ ] {frontend} {process} {documentation} Create standardized commands/process for new frontend page creation - Document frontend steps: container creation, component setup, routing configuration, styling patterns to streamline future development
- [ ] {frontend} {styling} Remove legacy heading classes and replace with title-1 or other text classes, continue to remove all legacy sections
- [ ] {frontend} {layout} {bug} Fix page header margin issue - Pages without page headers (homepage, fictionary page) still have top margins/spacing as if header is present, creating unnecessary whitespace
- [ ] {frontend} {feature} {medium} Implement footnotes in frontend articles - Determine and implement how to consume/display footnotes in frontend article components
- [ ] {frontend} {feature} Implement dark mode toggle
- [ ] {frontend} {performance} Optimize image loading times
- [ ] {frontend} {blocks} Create reusable component for image galleries
- [ ] {frontend} {dropdown} useRef is used to close the dropdown menu when clicking outside, verify it's applied to all dropdowns
- [ ] {frontend} {language-switcher} Adjust styling for language switcher

---

## Content

- [ ] {content} {medium} Create todo content template - Create template for writing text content and establish clear guidelines and principles for adding/editing content. This should provide solid framework for content creation
- [ ] {content} {image-text-generator} {planning} Create finalization plan for image-text-generator - Set up comprehensive plan including: image bank sourcing, fast image location/search system, workflow optimization, integration with main project
- [ ] {content} {image-text-generator} {resources} Research and establish image banks - Find reliable sources for images (free/paid), organize by categories, implement tagging system for quick retrieval
- [ ] {content} {image-text-generator} {workflow} Optimize image search and selection process - Create efficient methods to locate needed images quickly, batch processing workflows
- [ ] {content} {blocks} Create new Wagtail block types for featured content
- [ ] {content} {forms} Improve form validation messages
- [ ] {content} {SEO} Review and update meta descriptions for main pages
- [ ] {content} {sidebar} Add categories side bar to DetailProduct

---

## Mobile

- [ ] {mobile} {layout} Highlights & Icon-Bullet → stack on mobile - Change layout to column (icon on top, text below)
- [ ] {mobile} {layout} Hero text alignment - Make sure hero text aligns cleanly on mobile (center/left depending on design)
- [ ] {mobile} {layout} Apply stacked layout to all icon+text components - Ensure the same responsive pattern everywhere
- [ ] {mobile} {layout} Baseline mobile margins/padding (use FictionaryPage as reference) - Currently pages are over-centered with too much side padding
- [ ] {mobile} {styling} Define consistent horizontal padding system for mobile - Example: px-4 (~1rem each side) on mobile, px-6 / px-8 on larger breakpoints
- [ ] {mobile} {performance} Reduce bundle size for mobile devices
- [ ] {mobile} {testing} Test user flows on various mobile devices
- [ ] {mobile} {styling} Clean up design-system.css - remove legacy classes and organize better
- [ ] {mobile} {styling} Update tailwind.config.js with better documented breakpoints
- [ ] {mobile} {styling} Audit components for inline styles that should be centralized
- [ ] {mobile} {styling} Implement mobile-first approach across components
- [ ] {mobile} {styling} Create reusable responsive patterns (stack/unstack, visibility, adaptive spacing)
- [ ] {mobile} {testing} Test responsive behavior across all breakpoints

---

## Marketing & Outreach

- [ ] {marketing} {outreach} {ongoing} Academic outreach program - Systematically reach out to academics for publishing at Fommes (requires dedicated project structure)
- [ ] {marketing} {social} {ongoing} TikTok profile creation and content strategy - Complete setup and develop content calendar
- [ ] {marketing} {social} {ongoing} Instagram profile creation and content strategy - Complete setup and develop content calendar
- [ ] {marketing} {email} Create systematic email outreach campaigns for academic partnerships

---

## Academic Outreach System Enhancements

- [ ] {academic-outreach} {databases} {enhancement} Integrate ORCID API - Add researcher profile discovery with publication lists and verified academic credentials
- [ ] {academic-outreach} {databases} {enhancement} Add PubMed integration - Include biomedical research database for broader researcher discovery
- [ ] {academic-outreach} {databases} {enhancement} Integrate arXiv API - Access preprint repository for cutting-edge research discovery
- [ ] {academic-outreach} {databases} {enhancement} Add JSTOR integration - Include academic journal archive for comprehensive coverage
- [ ] {academic-outreach} {databases} {enhancement} Integrate ResearchGate API - Leverage academic social network for researcher profiles
- [ ] {academic-outreach} {databases} {enhancement} Add Semantic Scholar integration - Use AI-powered research tool for better researcher matching
- [ ] {academic-outreach} {validation} {enhancement} Implement minimum citation count thresholds - Filter researchers based on research impact metrics
- [ ] {academic-outreach} {validation} {enhancement} Add minimum publication count requirements - Ensure researchers have substantial academic output
- [ ] {academic-outreach} {validation} {enhancement} Implement H-index quality filters - Use proper H-index calculation and minimum thresholds
- [ ] {academic-outreach} {validation} {enhancement} Add recent publication activity checks - Prioritize researchers with current/active research
- [ ] {academic-outreach} {validation} {enhancement} Implement journal quality/impact factor validation - Focus on researchers publishing in reputable venues
- [ ] {academic-outreach} {validation} {enhancement} Add career stage detection - Differentiate between junior/senior researchers for targeted outreach
- [ ] {academic-outreach} {personalization} {enhancement} Refine email template for brevity and engagement - Make letters shorter, lighter, and more captivating
- [ ] {academic-outreach} {personalization} {enhancement} Implement "punch line" detection for senior researchers - Identify key research contributions and reference them specifically in outreach emails
- [ ] {academic-outreach} {personalization} {enhancement} Develop research-specific personalization engine - Create targeted messaging based on researcher's specific work and contributions
- [ ] {academic-outreach} {personalization} {enhancement} Add dynamic content based on researcher seniority - Customize approach for different career stages and research prominence

---

## Project Management

- [ ] {project-mgmt} {organization} {urgent} Consolidate and merge all todo lists across the project - Audit and organize scattered todo lists into centralized system
- [ ] {project-mgmt} {structure} Design robust todo list structure for ongoing projects - Create hierarchical system for campaigns, projects, and tasks with proper tracking
- [ ] {project-mgmt} {process} Implement project tracking system for multi-phase initiatives (academic outreach, social media campaigns, etc.)

---

## Infrastructure

- [ ] {infrastructure} {deployment} Configure platform for production - Add platform configuration to prod.py for online deployment testing
- [ ] {infrastructure} {low} Create meta WebApp project template - Create project template for WebApps without specific domain pages (similar to cookiecutter but custom). Requires clarification of default webapp content and modification process when adding features from other projects
- [ ] {infrastructure} {deployment} Streamline deployment process
- [ ] {infrastructure} {monitoring} Set up performance monitoring
- [ ] {infrastructure} {backup} Implement automated backup solution

---

## Documentation

- [ ] {docs} {process} Create comprehensive page creation workflow documentation - Step-by-step guide covering both backend (models, serializers, URLs, admin) and frontend (containers, components, routing, styling) for rapid new page development
- [ ] {docs} Update README.md with latest setup instructions
- [ ] {docs} Create onboarding documentation for new team members

---

## Completed Tasks

- [x] {frontend} {setup} Initialize frontend project structure
- [x] {backend} {setup} Configure basic Django settings
- [x] {mobile} {styling} Fix navigation menu on small screens
- [x] {mobile} {bug} Hamburger menu doesn't open - Implement toggle + ensure proper open/close, scroll lock, ESC close
- [x] {mobile} {bug} Fix Highlights content not rendering on mobile - Fix visibility so subheading, intro, CTA, and image render on ≤768px
- [x] {mobile} {docs} Create comprehensive mobile responsiveness documentation

---

## How to use this list
- Use `- [ ]` for tasks that are not yet completed
- Use `- [x]` for completed tasks
- Each task has one or more tags in curly braces, e.g., {frontend}, {backend}, {urgent}
- You can add new categories as needed
- To mark a task as completed, change `- [ ]` to `- [x]`.
