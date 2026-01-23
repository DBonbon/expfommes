# User Registration System

## Overview

The Fommes user registration system automatically creates user workspaces and sets up proper permissions when new users register. This system uses Django signals to trigger onboarding workflows.

## Architecture

### Key Components

1. **Django Signals** (`src/customuser/signals.py`)
   - Triggers on user creation
   - Handles all onboarding logic

2. **Registration View** (`src/customuser/views.py`)
   - Enhanced RegisterView with onboarding response

3. **Page Models**
   - `AuthorPage` - Individual user workspace pages
   - `AuthorsPage` - Parent container for all author pages

## Implementation Details

### Signal Handler Flow

```python
@receiver(post_save, sender=User)
def user_registration_handler(sender, instance, created, **kwargs):
    if created:
        # 1. Add user to members group
        add_user_to_members_group(instance)
        
        # 2. Create AuthorPage for the user  
        create_author_page_for_user(instance)
        
        # 3. Send welcome/onboarding email
        send_onboarding_email(instance)
```

### Group Permission Setup

The system creates a 'members' group with these permissions:
- `access_admin` - Wagtail admin access
- `view_page` - Can view pages in admin
- `add_page` - Can add pages (enables ownership-based editing)
- `publish_page` - Can publish owned pages

**Important**: Does NOT include `change_page` to ensure ownership isolation.

### AuthorPage Creation

```python
def create_author_page_for_user(user):
    # Find the AuthorsPage parent
    authors_page = AuthorsPage.objects.live().child_of(homepage).first()
    
    # Create new AuthorPage with proper ownership
    author_page = AuthorPage(
        title=user.username,
        slug=f"author-{user.username.lower()}",
        user=user,
        owner=user,  # Critical for ownership-based permissions
        show_in_menus=False,
    )
    
    # Add as child and publish
    authors_page.add_child(instance=author_page)
    author_page.save_revision().publish()
```

## Permission System

### Ownership-Based Editing

The system relies on Wagtail's built-in ownership model:
- Users with `add_page` permission can edit pages they own
- Users without `change_page` permission cannot edit pages owned by others
- This provides automatic isolation without complex permission schemes

### Group vs Individual Permissions

- **Group permissions**: Provide basic admin access and capabilities
- **Page ownership**: Controls which specific pages users can edit
- **No GroupPagePermissions**: Avoids conflicts that could override ownership

## Email Notifications

The system sends welcome emails with:
- Admin dashboard URL
- Getting started instructions  
- User's login credentials
- Support contact information

## Configuration

### Required Settings

```python
# settings.py
FRONTEND_URL = 'http://localhost:3000'  # Admin URL base
DEFAULT_FROM_EMAIL = 'contact@fommes.org'  # Email sender
```

### Dependencies

- Wagtail CMS with page models
- Django's built-in User model (or custom user model)
- Email backend configuration

## Testing

### Verify Registration Flow

```python
# Test signal triggering
from django.contrib.auth import get_user_model
User = get_user_model()

# Create user (should trigger signals)
user = User.objects.create_user(
    username='testuser',
    email='test@example.com',
    password='testpass'
)

# Verify results
print(f"User groups: {[g.name for g in user.groups.all()]}")
print(f"Author pages: {user.owned_pages.count()}")
```

### Check Permission Isolation

```python
from wagtail.permission_policies.pages import PagePermissionPolicy
policy = PagePermissionPolicy()

user1 = User.objects.get(username='user1')
user2 = User.objects.get(username='user2')
user1_page = user1.owned_pages.first()

# Should be True
can_edit_own = policy.user_has_permission_for_instance(user1, 'change', user1_page)

# Should be False  
can_edit_others = policy.user_has_permission_for_instance(user2, 'change', user1_page)

print(f"Permission isolation working: {can_edit_own and not can_edit_others}")
```

## Common Issues

### Users Not Added to Group
- Check if 'members' group exists
- Verify signal is connected properly
- Check for exceptions in logs

### Permission Issues
- See [Wagtail User Permissions Isolation](../troubleshooting/wagtail-user-permissions-isolation.md)

### Email Not Sending
- Verify email backend configuration
- Check DEFAULT_FROM_EMAIL setting
- Review email logs for errors

## Related Documentation

- [Wagtail User Permissions Isolation](../troubleshooting/wagtail-user-permissions-isolation.md)
- [Django Signals Documentation](https://docs.djangoproject.com/en/stable/topics/signals/)
- [Wagtail Permissions](https://docs.wagtail.org/en/stable/topics/permissions.html)