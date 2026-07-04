import json
import sys
from wagtail.models import Page

page_id = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 214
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

    if latest_rev:
        rev_data = latest_rev.content
        for field in ['body', 'intro', 'description', 'content', 'draft']:
            val = rev_data.get(field)
            if val:
                node['content'][field] = str(val)

    for child in page.get_children().order_by('path'):
        node['children'].append(extract_tree(child))

    return node

print(json.dumps(extract_tree(root), indent=2, ensure_ascii=False))