import json
from wagtail.models import Page

root = Page.objects.get(id=214)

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
    for field in ['body', 'intro', 'description', 'content']:
        val = getattr(specific, field, None)
        if val:
            node['content'][field] = str(val)
    for child in page.get_children().order_by('path'):
        node['children'].append(extract_tree(child))
    return node

data = extract_tree(root)
print(json.dumps(data, indent=2, ensure_ascii=False))