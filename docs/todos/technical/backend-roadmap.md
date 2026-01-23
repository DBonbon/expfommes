# Backend Development Roadmap

## Current Focus: DevPages & API Enhancement

### DevPage Backend Implementation  
- [x] {backend} {feature} {dev-pages} Create DevPage and DevIndexPage functionality
  - [x] Create DevIndexPage model (intro + BodyBlock)
  - [x] Create DevPage model (body + status + release_date + tags for technologies)
  - [x] Implement DevIndexPageSerializer with get_first_image method (similar to ArticleIndexPageSerializer)
  - [x] Implement DevPageSerializer with all fields
  - [ ] Add status tracking for small applications (lipsync, image-cloud generator, etc.)
  - [x] Configure admin interface for dev pages
  - [ ] Set up URL routing
    - File: `src/main/urls.py` - add DevPage patterns
    - Reference existing patterns for ArticlePage
- [ ] {backend} {feature} {dev-pages} Enhance DevPage model with additional fields
  - Technology tags and categorization
  - Project status workflow (planning, development, testing, live)
  - Screenshots and demo links management

### Authentication & User Management
- [x] {backend} {feature} {auth} Custom User model implementation
  - File: `src/customuser/models.py` - includes role, mobile_phone, additional_information
- [x] {backend} {feature} {auth} Authentication API endpoints
  - Files: `src/customuser/views.py`, `src/customuser/urls.py`
  - Login, register, logout, password management, email verification
- [ ] {backend} {feature} {auth} User Registration Onboarding enhancement
  - Automatic workspace creation with email notifications
  - User guidance and tutorial system
  - Email templates and notification system
- [ ] {backend} {feature} {auth} User profile management improvements
  - Avatar upload functionality
  - Profile completion tracking
  - Privacy settings and preferences
- [ ] {backend} {feature} {auth} Role-based permissions system
  - Collaborator vs regular user functionality
  - Content creation permissions
  - Administrative access levels

### Process Documentation
- [ ] {backend} {process} {documentation} Create standardized commands/process for new page creation
  - Document backend steps: model creation, serializer setup, URL routing, admin configuration
  - Streamline future page development workflow
  - Create templates and CLI tools for rapid development

### API Enhancements
- [x] {backend} {api} Wagtail API integration
  - File: `src/nextjs/api.py` - custom API endpoints
- [ ] {backend} {api} REST API documentation
  - Complete OpenAPI/Swagger documentation
  - API versioning strategy
  - Rate limiting implementation
- [ ] {backend} {api} API performance optimization
  - Query optimization and database indexing
  - Caching strategy implementation
  - Response compression
- [ ] {backend} {api} Error handling and logging
  - Structured error responses
  - Comprehensive logging system
  - Monitoring and alerting setup

### Internationalization
- [x] {backend} {i18n} Basic multi-language setup
  - File: `src/teki/settings/base.py` - LANGUAGES configuration
- [ ] {backend} {i18n} {research} Review Wagtail locales documentation and translation plugins
  - Research best/cheapest translation plugins
  - Verify current setup and document translation workflow
  - Populate content for other languages (Hebrew, German, Japanese)
- [ ] {backend} {i18n} Translation management system
  - Integration with translation services
  - Content synchronization across languages
  - Translation workflow for content editors

## Medium Priority

### Database & Performance
- [ ] {backend} {database} Database optimization
  - Query analysis and optimization
  - Database indexing strategy
  - Connection pooling configuration
- [ ] {backend} {performance} Caching implementation
  - Redis cache setup for API responses
  - Page cache for static content
  - Cache invalidation strategies
- [ ] {backend} {database} Database migration management
  - Migration rollback procedures
  - Data migration scripts for content
  - Database backup and restore procedures

### Email System
- [x] {backend} {email} Basic email configuration
  - File: `src/teki/settings/base.py` - email backend setup
- [ ] {backend} {email} Enhanced email system
  - HTML email templates
  - Email queue and background processing
  - Email tracking and analytics
- [ ] {backend} {email} Notification system
  - User notification preferences
  - System alerts and monitoring emails
  - Newsletter and marketing email integration

### Content Management System
- [ ] {backend} {feature} {cms} Enhanced Wagtail configuration
  - Custom blocks for specialized content types
  - Advanced image management with focal points
  - File: Documentation in `documentation/backend-image-flow.md`
- [ ] {backend} {feature} {cms} Content versioning and workflow
  - Draft and publish workflows
  - Content approval processes
  - Audit trail for content changes
- [ ] {backend} {feature} {cms} SEO and metadata management
  - Meta descriptions and social media tags
  - Sitemap generation
  - Analytics integration

### Academic Outreach Integration
- [ ] {backend} {feature} {outreach} Academic outreach system integration
  - Database: `academic_outreach/database/models.py` - researcher management
  - API endpoints for researcher data
  - Campaign tracking and analytics
- [ ] {backend} {feature} {outreach} Email campaign management
  - Integration with academic outreach email system
  - Campaign performance tracking
  - Automated follow-up sequences

## Infrastructure & Deployment

### Deployment Pipeline
- [x] {infrastructure} {deployment} Streamline deployment process
- [ ] {backend} {stage} Add scripts to folders_setup.sh to stage_folders_setup.sh
- [0] {backend} {stage} Configure systemd jobs and correct webserver vars in stage.yml
- [0] {backend} {stage} Only run prod.yml until stage is handled
- [0] {backend} {setup} Install required packages on droplets: net-tools

### Monitoring & Backup
- [ ] {infrastructure} {monitoring} Set up performance monitoring
- [ ] {infrastructure} {backup} Implement automated backup solution

### DevOps & Infrastructure
- [ ] {backend} {devops} Docker optimization
  - Files: `docker-compose.yml`, `docker-compose.override.local.yml`
  - Multi-stage builds for production
  - Container security hardening
- [ ] {backend} {devops} CI/CD pipeline improvements
  - Automated testing in pipeline
  - Deployment automation
  - Environment configuration management

## Low Priority

### Security & Compliance
- [ ] {backend} {security} Security hardening
  - Rate limiting for API requests
  - CSRF protection enhancements
  - SQL injection prevention
- [ ] {backend} {security} Data privacy compliance
  - GDPR compliance features
  - Data export and deletion
  - Privacy policy management
- [ ] {backend} {security} Authentication security
  - Two-factor authentication
  - Session management improvements
  - Password policy enforcement

### Advanced Features
- [ ] {backend} {feature} Search functionality
  - Full-text search implementation
  - Search analytics and optimization
  - Advanced filtering capabilities
- [ ] {backend} {feature} Content analytics
  - Page view tracking
  - User engagement metrics
  - Content performance analysis
- [ ] {backend} {feature} API webhooks
  - Webhook system for external integrations
  - Event-driven architecture
  - Third-party service integrations

### Testing & Quality Assurance
- [ ] {backend} {testing} Unit test coverage
  - Model testing
  - API endpoint testing
  - Serializer testing
- [ ] {backend} {testing} Integration testing
  - Full user flow testing
  - Database integration testing
  - Third-party service testing
- [ ] {backend} {testing} Performance testing
  - Load testing for API endpoints
  - Database performance testing
  - Memory usage optimization

## Completed
- [x] {backend} {setup} Configure basic Django settings
- [x] {backend} {setup} Initial Wagtail configuration
- [x] {backend} {setup} Django project structure setup
- [x] {backend} {setup} Wagtail CMS configuration
- [x] {backend} {feature} Custom User model implementation
- [x] {backend} {feature} Authentication system basic implementation
- [x] {backend} {feature} DevPage and DevIndexPage models
- [x] {backend} {api} Basic API serializers setup
- [x] {backend} {setup} Multi-language configuration

## Dependencies & Integration Points

### Frontend Integration
- DevPage API endpoints → Frontend containers
- Authentication API → `frontend/contexts/AuthContext.js`
- Image management → Frontend responsive image components

### External Services
- Academic outreach → `academic_outreach/` directory
- Email services → Email configuration in settings
- Image processing → `image-text-generator/` tools

### Database Relations
- User model → DevPage author field
- Content hierarchy → Wagtail page tree
- Campaign data → Academic outreach database

## Notes
- DevPage functionality is critical for project showcase
- Focus on documentation to streamline future development
- Translation system needs research and planning
- Stage environment setup is blocking some deployment improvements
- DevPage backend is largely complete, needs URL routing
- Authentication system is functional but could use enhancements
- Academic outreach system exists separately, needs integration
- Email configuration exists but needs template development
- Multi-language setup exists but needs content population
- Docker configuration is present and functional