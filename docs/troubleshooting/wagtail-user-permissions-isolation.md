# Wagtail User Permissions Isolation

## Problem Description

Users in the Wagtail admin interface could edit pages that didn't belong to them, despite implementing what appeared to be proper ownership-based permissions. The goal was to restrict users so they could only edit pages they authored while still having admin access.

## Symptoms

- Users could edit any page in the admin, not just their own AuthorPages
- Ownership checks appeared to work but were being overridden
- GroupPagePermissions seemed to give too broad access

## Root Cause Analysis

The issue was caused by **multiple permission layers conflicting**:

1. **Group-level permissions** were overriding ownership restrictions
2. **GroupPagePermission entries** gave broad access to all pages
3. **Global `add_page` and `change_page` permissions** bypassed ownership checks

### Key Discovery

Wagtail's permission system works as follows:
- **Direct permissions** (like `change_page`) give access to ALL pages regardless of ownership
- **Ownership-based editing** only works when users have `add_page` permission WITHOUT `change_page`
- **GroupPagePermissions** on parent pages grant access to ALL descendant pages

## Solution Steps

### 1. Clean Up Existing Permission Conflicts

```bash
# Via Django shell
docker-compose exec python python manage.py shell
```

```python
# Remove all GroupPagePermissions that were causing broad access
from wagtail.models import GroupPagePermission
deleted_count = GroupPagePermission.objects.filter(group__name='members').delete()
print(f"Deleted {deleted_count[0]} GroupPagePermissions")

# Remove global change_page permission from members group
from django.contrib.auth.models import Group, Permission
members_group = Group.objects.get(name='members')
change_page_perm = Permission.objects.get(codename='change_page')
members_group.permissions.remove(change_page_perm)
print("Removed change_page permission from members group")
```

### 2. Fix Page Ownership

```python
# Ensure pages are owned by their respective users, not admin
from wagtail.models import Page
from django.contrib.auth import get_user_model

User = get_user_model()

# Example: Fix ownership for specific pages
usernames = ['don', 'david', 'baby']  # etc.
for username in usernames:
    try:
        user = User.objects.get(username=username)
        page = Page.objects.get(title=username)
        page.owner = user
        page.save()
        print(f"Fixed ownership for {username}")
    except (User.DoesNotExist, Page.DoesNotExist):
        print(f"User or page {username} not found")
```

### 3. Configure Proper Group Permissions

The members group should have these permissions ONLY:
- `access_admin` - Can access Wagtail admin
- `view_page` - Can view pages (necessary for admin interface)  
- `add_page` - Can add pages (this grants editing rights for owned pages)
- `publish_page` - Can publish pages they own

**Notably EXCLUDED**: `change_page` (this would give editing access to all pages)

### 4. Update User Registration System

Modify `src/customuser/signals.py` to ensure new users get proper ownership:

```python
# In create_author_page_for_user function
author_page = AuthorPage(
    title=user.username,
    slug=f"author-{user.username.lower()}",
    user=user,
    owner=user,  # CRITICAL: Set owner to the user
    show_in_menus=False,
)
```

## Prevention Measures

### 1. Avoid GroupPagePermissions for Individual Pages
- Don't create GroupPagePermission entries for individual AuthorPages
- Only use GroupPagePermissions for site-wide permissions if absolutely necessary

### 2. Use Ownership-Based Permissions
- Always set `page.owner = user` when creating user-specific pages
- Rely on Wagtail's built-in ownership system rather than complex permission schemes

### 3. Monitor Group Permissions
- Keep group permissions minimal
- Regular audit: `Group.objects.get(name='members').permissions.all()`

### 4. Test Permission Isolation
```python
# Test script to verify proper isolation
from wagtail.permission_policies.pages import PagePermissionPolicy
policy = PagePermissionPolicy()

user1 = User.objects.get(username='user1')
user2 = User.objects.get(username='user2')
user1_page = Page.objects.filter(owner=user1).first()

# This should be True (user can edit own page)
print(f"User1 can edit own page: {policy.user_has_permission_for_instance(user1, 'change', user1_page)}")

# This should be False (user cannot edit other's page)  
print(f"User2 can edit user1's page: {policy.user_has_permission_for_instance(user2, 'change', user1_page)}")
```

## Related Issues

- [User Registration System](../development/user-registration-system.md) - How the registration signals work
- [Wagtail Permission Documentation](https://docs.wagtail.org/en/stable/topics/permissions.html) - Official Wagtail docs

## Key Learnings

1. **Wagtail's ownership system works** but can be easily overridden by group permissions
2. **Less is more** - minimal group permissions + ownership works better than complex permission schemes  
3. **Test both directions** - verify users can edit their own pages AND cannot edit others' pages
4. **GroupPagePermissions are powerful** - they grant access to ALL descendant pages

## Commands Reference

```bash
# Check current group permissions
docker-compose exec python python manage.py shell -c "
from django.contrib.auth.models import Group
group = Group.objects.get(name='members')
for perm in group.permissions.all():
    print(f'- {perm.codename}: {perm.name}')
"

# Test permission isolation
docker-compose exec python python manage.py shell -c "
from wagtail.permission_policies.pages import PagePermissionPolicy
from django.contrib.auth import get_user_model
from wagtail.models import Page

User = get_user_model()
policy = PagePermissionPolicy()
user1 = User.objects.first()
user2 = User.objects.last()
page = Page.objects.filter(owner=user1).first()

print(f'User1 can edit own page: {policy.user_has_permission_for_instance(user1, \"change\", page)}')
print(f'User2 can edit user1 page: {policy.user_has_permission_for_instance(user2, \"change\", page)}')
"
```