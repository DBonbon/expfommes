# Feature Development Template

## Feature: Django Allauth Integration

### Overview
- **Objective**: Integrate django-allauth for comprehensive user authentication, including email-based login, social authentication support, and email verification
- **Owner**: Development Team
- **Priority**: High
- **Estimated Effort**: Small
- **Target Completion**: 2025-10-15

### Requirements
- [x] Install django-allauth package
- [x] Configure allauth apps in INSTALLED_APPS
- [x] Add allauth middleware
- [x] Configure authentication backends
- [x] Set up allauth-specific settings
- [x] Add allauth URL patterns
- [x] Run migrations

### Planning Phase
- [x] Research technical approach and dependencies
- [x] Identify configuration requirements
- [x] Review allauth documentation
- [x] Plan email-based authentication flow
- [x] Identify potential risks and blockers

### Implementation Phase

#### Backend
- [x] Add allauth apps to INSTALLED_APPS (allauth, allauth.account, allauth.socialaccount)
- [x] Add AccountMiddleware to MIDDLEWARE
- [x] Configure AUTHENTICATION_BACKENDS
- [x] Configure allauth settings:
  - Email-based authentication (ACCOUNT_AUTHENTICATION_METHOD = 'email')
  - Email verification mandatory
  - No username requirement
  - Email uniqueness enforced
  - Session remember enabled
- [x] Add allauth URLs at /wt/accounts/
- [x] Run database migrations

#### Frontend
- [ ] Customize allauth templates (deferred - using defaults for now)
- [ ] Create custom signup/login pages matching site design
- [ ] Add social authentication buttons (future enhancement)

#### Integration
- [x] URL routing configured at /wt/accounts/
- [x] Email backend configuration verified
- [x] Default templates functional

### Testing Phase
- [ ] Write unit tests for authentication flow
- [ ] Test email verification workflow
- [ ] Manual testing of signup/login
- [ ] Test password reset functionality
- [ ] Security review

### Documentation & Deployment
- [x] Code review and approval
- [x] Merge to develop branch
- [ ] Deploy to staging
- [ ] User acceptance testing
- [ ] Deploy to production

### Post-Deployment
- [ ] Monitor for authentication issues
- [ ] Gather user feedback on signup flow
- [ ] Monitor email delivery rates
- [ ] Plan template customization

## Notes

### Configuration Details
- **Authentication Method**: Email-based (no username required)
- **Email Verification**: Mandatory
- **URL Pattern**: /wt/accounts/
- **Templates**: Using allauth defaults (customization planned for future)

### Known Issues
- Deprecation warnings for some allauth settings (ACCOUNT_AUTHENTICATION_METHOD, ACCOUNT_EMAIL_REQUIRED, etc.)
- New settings format available: ACCOUNT_LOGIN_METHODS, ACCOUNT_SIGNUP_FIELDS
- Template customization needed to match site design

### Technical Decisions
- Chose email-based authentication over username to simplify user experience
- Enabled mandatory email verification for security
- Using allauth's default templates initially to expedite deployment
- Social authentication configured but providers not yet enabled

### Files Modified
- `src/teki/settings/base.py`: Added allauth configuration (31 lines)
- `src/teki/urls.py`: Added allauth URL pattern (1 line)

## Related Tasks/Issues
- Future: Customize allauth templates to match site design
- Future: Enable social authentication providers (Google, GitHub, etc.)
- Future: Update to new allauth settings format to remove deprecation warnings

## Success Criteria
- [x] Users can access signup page at /wt/accounts/signup/
- [x] Users can access login page at /wt/accounts/login/
- [x] Email verification workflow configured
- [ ] Templates match site design
- [ ] No authentication-related errors in production
- [ ] Email delivery working correctly
