import json
import sys
from wagtail.models import Page

page_id = int(sys.argv[1]) if len(sys.argv) > 1 else 214

root = Page.objects.get(id=page_id)

def extract_tree(page):
    specific = page.specific
    latest_rev = page.get_latest_revision()
    node = {
        'id': page.id,
        'title': page.title,
        'slug': page.slug,
        'type': type(specific).__name__,
        'live': page.live,
        'has_draft': bool(latest_rev and not page.live),
        'content': {},
        'children': []
    }
    for field in ['body', 'intro', 'description', 'content', 'draft']:
        val = getattr(specific, field, None)
        if val:
            node['content'][field] = str(val)
    for child in page.get_children().order_by('path'):
        node['children'].append(extract_tree(child))
    return node

print(json.dumps(extract_tree(root), indent=2, ensure_ascii=False))