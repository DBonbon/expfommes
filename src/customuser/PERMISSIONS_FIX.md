# Author Page Permissions Fix

## Problem
Users can register successfully and their AuthorPage is created, but they can't see their page in the Wagtail admin.

## Root Cause
The issue is that users need specific **Wagtail page permissions** to see and edit their AuthorPage in the admin interface. Simply being in the "members" group isn't sufficient.

## Solution

### Option 1: Run the Management Command (Recommended)
```bash
# Navigate to your src directory
cd src

# Run the setup command for all users
python manage.py setup_author_permissions

# Or for a specific user
python manage.py setup_author_permissions --user username

# To see what would be done without making changes
python manage.py setup_author_permissions --dry-run
```

### Option 2: Manual Fix via Django Admin

1. **Access Django Admin** as superuser at `/admin/`

2. **Set up Members Group Permissions:**
   - Go to Groups → members
   - Under Permissions, add:
     - `wagtailadmin | admin | Can access Wagtail admin`
     - All `wagtailimages | image` permissions
     - All `wagtaildocs | document` permissions

3. **Set up Page Permissions:**
   - Go to Pages in Wagtail admin
   - Find the user's AuthorPage
   - Click "More" → "Set Privacy"
   - Add group permission for "members" group with:
     - Edit
     - Add
     - Publish
     - Lock

### Option 3: Database Fix (Advanced)
```python
# Run in Django shell: python manage.py shell
from django.contrib.auth.models import Group, Permission
from wagtail.models import GroupPagePermission
from main.pages.author import AuthorPage
from django.contrib.auth import get_user_model

User = get_user_model()

# Get members group
members_group = Group.objects.get(name='members')

# Add basic admin access
admin_perm = Permission.objects.get(codename='access_admin')
members_group.permissions.add(admin_perm)

# For each user's AuthorPage, add permissions
for user in User.objects.filter(groups__name='members'):
    author_pages = AuthorPage.objects.filter(user=user)
    for page in author_pages:
        for perm_type in ['edit', 'add', 'publish', 'lock']:
            GroupPagePermission.objects.get_or_create(
                group=members_group,
                page=page,
                permission_type=perm_type
            )
        print(f"Set permissions for {page.title}")
```

## What the Fixed Signals Now Do

The updated `signals.py` now:

1. **Creates members group** with basic Wagtail admin permissions
2. **Creates AuthorPage** for new users
3. **Grants specific page permissions** to the members group for:
   - The user's AuthorPage (edit, add, publish, lock)
   - The parent AuthorsPage (edit - so they can see it in tree)

## Testing the Fix

1. **Register a new user** via API
2. **Check the user can login** to `/admin/`
3. **Verify they see "Pages"** in the admin menu
4. **Check they can see their AuthorPage** in the page tree
5. **Verify they can edit** their AuthorPage

## Troubleshooting

### User still can't access admin
- Check user is in "members" group
- Check members group has `access_admin` permission
- Verify user account is active (`is_active=True`)

### User can access admin but can't see their page
- Check page permissions are set via `GroupPagePermission`
- Verify the AuthorPage has the correct `user` field linked
- Check the page is published and live

### Page permissions not working
- Run: `python manage.py setup_author_permissions --user username`
- Check Wagtail admin → Pages → [Page] → More → Privacy settings

## Prevention for Future Users

The updated signals will automatically handle permissions for all new registrations. Existing users may need the management command run once to fix their permissions.

## Command Reference

```bash
# Set up permissions for all users
python manage.py setup_author_permissions

# Set up permissions for specific user  
python manage.py setup_author_permissions --user johndoe

# See what would be done (dry run)
python manage.py setup_author_permissions --dry-run

# Get help
python manage.py setup_author_permissions --help
```