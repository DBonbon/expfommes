# Publish the latest draft revision of a set of pages, parents before children.
#
# Run from the Django root:
#   FROM_ID=849 EXTRA_IDS=638 [COMMIT=1] python manage.py shell < scripts/content_io/publish_pages.py
#
#   FROM_ID    publish every page with id >= FROM_ID (the pages one import created)
#   EXTRA_IDS  comma-separated ids of other pages to publish too (e.g. pages the import updated)
#   COMMIT=1   publish. Without it, only lists what would be published.
# Stops at the first failure; pages published before it stay published.
import os

from wagtail.models import Page

COMMIT = os.getenv("COMMIT", "0") == "1"
FROM_ID = int(os.getenv("FROM_ID", "0"))
EXTRA_IDS = [int(x) for x in os.getenv("EXTRA_IDS", "").split(",") if x.strip()]

ids = set(EXTRA_IDS)
if FROM_ID:
    ids |= set(Page.objects.filter(id__gte=FROM_ID).values_list("id", flat=True))
pages = list(Page.objects.filter(id__in=ids).order_by("path"))

print(f"Mode: {'COMMIT' if COMMIT else 'LIST ONLY'} | {len(pages)} page(s)")
done = 0
for page in pages:
    specific = page.specific
    revision = specific.get_latest_revision()
    label = f"{type(specific).__name__:14s} id={page.id:<5d} {page.title}"
    if revision is None:
        print(f"  SKIP (no revision)  {label}")
        continue
    if not COMMIT:
        print(f"  would publish       {label}  (live={page.live})")
        continue
    try:
        revision.publish()
    except Exception as exc:
        print(f"  FAILED              {label}: {type(exc).__name__}: {exc}")
        print(f"Stopped. {done} page(s) published before the failure.")
        break
    done += 1
    print(f"  published           {label}")
else:
    print(f"Done. {done} page(s) published." if COMMIT else "Nothing published. Set COMMIT=1 to publish.")
