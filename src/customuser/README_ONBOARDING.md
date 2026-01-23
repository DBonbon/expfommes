# User Registration Onboarding Enhancement

## ⚠️ PERMISSION ISSUE RESOLVED

**Issue**: Users could register and AuthorPage was created, but they couldn't see their page in admin.  
**Cause**: Missing Wagtail page permissions for the "members" group.  
**Solution**: Updated signals + management command to fix permissions.

### Quick Fix for Existing Users
```bash
cd src
python manage.py setup_author_permissions
```

### Check User Permissions
```bash
cd src
python manage.py shell < customuser/check_permissions.py
```

---

## Overview
This feature enhances the user registration system with automatic workspace creation and email notifications. When a user registers through the API, the system automatically:

1. **Adds user to members group**: Automatically assigns new users to the "members" group
2. **Creates AuthorPage**: Creates a dedicated author page under the AuthorsPage in the homepage
3. **Sends welcome email**: Sends an onboarding email with admin URL and instructions
4. **Enhanced API response**: Provides onboarding information to the frontend

## Implementation Details

### 1. Django Signals (`src/customuser/signals.py`)
- **Signal**: `post_save` on User model
- **Trigger**: When `created=True` (new user registration)
- **Functions**:
  - `add_user_to_members_group()`: Creates/assigns members group
  - `create_author_page_for_user()`: Creates AuthorPage under AuthorsPage
  - `send_onboarding_email()`: Sends welcome email with instructions

### 2. Signal Registration (`src/customuser/apps.py`)
- Imports signals in the `ready()` method
- Ensures signals are loaded when the app starts

### 3. Wagtail Hooks Integration (`src/teki/wagtail_hooks.py`)
- Imports customuser signals to ensure they're registered
- Provides backup registration mechanism

### 4. Enhanced RegisterView (`src/customuser/views.py`)
- Enhanced response includes onboarding information
- Provides frontend with next steps and admin URL
- Confirms successful automation (author page, email)

## API Response Enhancement

### Before
```json
{
    "token": "abc123...",
    "user": {
        "username": "newuser",
        "email": "user@example.com"
    }
}
```

### After
```json
{
    "token": "abc123...",
    "user": {
        "username": "newuser", 
        "email": "user@example.com"
    },
    "onboarding": {
        "message": "Welcome to Fommes! Your author account has been created.",
        "admin_url": "http://localhost:3000/admin/",
        "next_steps": [
            "Check your email for detailed onboarding instructions",
            "Visit http://localhost:3000/admin/ to access your dashboard",
            "Start creating and publishing your content",
            "Explore your dedicated author page"
        ],
        "author_page_created": true,
        "email_sent": true
    }
}
```

## Email Template

The system sends a comprehensive welcome email containing:

- **Personal greeting** using first name or username
- **Login instructions** with admin URL
- **Author page information** explaining their dedicated space
- **Available features** they can access
- **Support contact** information
- **Both HTML and plain text** versions

## File Structure

```
src/customuser/
├── signals.py              # Signal handlers for registration automation
├── apps.py                 # Signal registration in app config
├── views.py                # Enhanced RegisterView with onboarding response
└── test_registration_flow.py # Comprehensive test suite
```

## Testing

Run the test suite to validate all functionality:

```bash
cd src
python customuser/test_registration_flow.py
```

### Test Coverage
- ✅ User added to members group
- ✅ AuthorPage created under AuthorsPage
- ✅ Welcome email sent
- ✅ Email content validation
- ✅ Duplicate user handling
- ✅ Error handling for missing page structure

## Dependencies

### Required Wagtail Page Structure
1. **HomePage**: Must exist as the root content page
2. **AuthorsPage**: Must exist as a child of HomePage
3. **AuthorPage model**: Must support `user` ForeignKey field

### Required Settings
- `FRONTEND_URL`: Frontend URL for admin links
- `DEFAULT_FROM_EMAIL`: Email sender address
- Email backend configuration (SMTP/SendGrid)

## Configuration

### Environment Variables
```env
FRONTEND_URL=http://localhost:3000
DEFAULT_FROM_EMAIL=contact@fommes.org
# Email backend settings...
```

### Django Settings
Ensure customuser app is in INSTALLED_APPS:
```python
INSTALLED_APPS = [
    # ...
    'customuser',
    # ...
]
```

## Frontend Integration

The enhanced API response provides structured onboarding data that the frontend can use to:

1. **Display welcome message** immediately after registration
2. **Show next steps** in a guided onboarding flow
3. **Provide direct admin URL** for easy access
4. **Confirm automation success** (page created, email sent)

## Error Handling

The system includes comprehensive error handling:

- **Group creation**: Creates members group if it doesn't exist
- **Page structure**: Logs errors if HomePage/AuthorsPage missing
- **Email sending**: Continues registration even if email fails
- **Duplicate prevention**: Checks for existing AuthorPages

## Logging

All operations are logged for debugging:

```python
logger.info(f"New user registered: {instance.username}")
logger.info(f"Added user {user.username} to 'members' group")
logger.info(f"Created AuthorPage '{author_page.title}' for user {user.username}")
logger.info(f"Sent onboarding email to {user.email}")
```

## Future Enhancements

1. **Template-based emails**: Move email content to Django templates
2. **Internationalization**: Multi-language welcome emails
3. **Custom permissions**: Assign specific permissions to author pages
4. **Admin notifications**: Notify admins of new registrations
5. **Onboarding workflow**: Multi-step guided onboarding process

## Troubleshooting

### Common Issues

1. **Signals not firing**:
   - Check app is in INSTALLED_APPS
   - Verify signals.py is imported in apps.py
   - Check wagtail_hooks.py import

2. **AuthorPage not created**:
   - Verify HomePage exists
   - Verify AuthorsPage exists under HomePage
   - Check AuthorPage model has user field

3. **Email not sent**:
   - Check email backend configuration
   - Verify DEFAULT_FROM_EMAIL setting
   - Check email credentials/permissions

4. **Group not created**:
   - Check database permissions
   - Verify User model is properly configured

## Security Considerations

- **Email content**: No sensitive data in emails
- **Admin URLs**: Use HTTPS in production
- **Group permissions**: Review members group permissions
- **Author pages**: Default to non-public until user publishes