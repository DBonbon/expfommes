# src/scripts/extract_topic_pages.py
# scripts/extract_topic_pages.py
#
# Fetches every TopicPage on the site (draft or published), with its path
# and full content as-is. Run via: python manage.py shell < this_file
#
# Usage (from ssh render, in src/src):
#   python manage.py shell < ../scripts/extract_topic_pages.py > /tmp/topic_pages_output.json

import json
from wagtail.rich_text import expand_db_html
from main.pages import TopicPage


def raw_stream(streamfield):
    """Return the StreamField content exactly as stored, without rendering."""
    try:
        return streamfield.raw_data
    except AttributeError:
        try:
            return streamfield.stream_block.get_prep_value(streamfield)
        except Exception as e:
            return {"_error": str(e)}


output = []

for page in TopicPage.objects.all().order_by("url_path"):
    # Latest revision content if one exists (covers unpublished drafts too);
    # falls back to the live page itself if there's no revision at all.
    obj = page.get_latest_revision_as_object()

    try:
        full_url = obj.get_url() if page.live else None
    except Exception:
        full_url = None

    output.append({
        "id": page.id,
        "title": obj.title,
        "locale": page.locale.language_code,
        "url_path": page.url_path,
        "full_url": full_url,
        "live": page.live,
        "has_unpublished_changes": page.has_unpublished_changes,
        "topic_type": obj.topic_type,
        "summary_raw": obj.summary,
        "summary_html": expand_db_html(obj.summary) if obj.summary else "",
        "body_raw": raw_stream(obj.body),
        "diagram_id": obj.diagram_id,
    })

print(json.dumps(output, indent=2, default=str))