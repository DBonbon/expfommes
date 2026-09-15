# src/main/views/explorer_nav.py
from django.shortcuts import render
from wagtail.models import Page, GroupPagePermission
from django.db.models import Q


def explorer_nav(request):
    """Custom explorer nav that filters by page ownership"""
    user = request.user
    site_root_page_id = request.site.root_page_id
    
    if not site_root_page_id:
        return render(request, 'wagtailadmin/shared/explorer_nav.html', {'nodes': []})
    
    if user.is_superuser:
        nodes = Page.objects.filter(id=site_root_page_id)
    else:
        # Get pages where user has 'add' permission
        add_permission_pages = GroupPagePermission.objects.filter(
            group__in=user.groups.all(),
            permission__codename='add_page'  # CORRECT attribute
        ).values_list('page_id', flat=True)
        
        # Show root, pages with permission, and owned pages
        nodes = Page.objects.filter(
            Q(id=site_root_page_id) | 
            Q(id__in=add_permission_pages) |
            Q(owner=user)
        )
    
    return render(request, 'wagtailadmin/shared/explorer_nav.html', {'nodes': nodes})