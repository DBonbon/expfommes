# src/scripts/topic_import/dump_topic_pages.py
# Dump topic pages
# on render shell: python manage.py shell < scripts/topic_import/dump_topic_pages.py
# when we need full content: 
# TOPIC_DUMP_MODE=content python manage.py shell < scripts/topic_import/dump_topic_pages.py
from main.pages.topic import TopicPage
import os


MODE = os.environ.get("TOPIC_DUMP_MODE", "ids")

pages = TopicPage.objects.filter(
    locale__language_code="en"
).order_by("id")


if MODE == "content":
    for p in pages:
        print(f"--- {p.id} {p.title} ---")
        print("PARENT:", p.get_parent().id if p.get_parent() else None)
        print("SUMMARY:", p.summary)

        for block in p.body:
            print(
                "BODY BLOCK:",
                block.block_type,
                "->",
                getattr(block.value, "source", block.value),
            )

        print()

else:
    for p in pages:
        parent = p.get_parent()
        print(p.id, parent.id if parent else None, p.title)