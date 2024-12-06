# wagtail-footnotes

1. install
2. url, nginx modification:

1. install

in general this is a stright forward issue:

1. install package

login as app user:
    
    docker-compose exec python bash

exit and run:

    docker-compose exec <your_service_name> pip install wagtail-footnotes

2. Add wagtail_footnotes to INSTALLED_APPS:

# settings.py

INSTALLED_APPS = [
    # ...
    "wagtail_footnotes",
    # ...
]

3. Add the footnotes urls.py to your project's urls.py:

# urls.py
# ...
from wagtail_footnotes import urls as footnotes_urls


urlpatterns = [
    # ...
    path("footnotes/", include(footnotes_urls)),
    # ...
]

Note: The URL has to be defined as above as it is currently hardcoded in the JavaScript.

this means we need to modify the nginx to allow /footnotes directly without the wt/ prefix

go tho nginx.config.template and add in the first above the first location tempalte:
```
# Add this location block for footnotes
    location /footnotes/ {
        proxy_set_header Host $host:8081;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_pass ${PYTHON_HOST}:8000/footnotes/;
    }

    location / {
        proxy_set_header Host $host:8081;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_pass http://host.docker.internal:3000;
    }
    
```

now to also need to remember to add it to the deploy nginx.config.j2 and add a similar block:


4. Update your page models to show the footnotes panel:

from wagtail.models import Page
from wagtail.admin.panels import InlinePanel


class InformationPage(Page):
    # ...
    content_panels = [
        # ...
        InlinePanel("footnotes", label="Footnotes"),
    ]

Make and run migrations:

the way it works it that it added a footnotes section in the page independant from the article. then we
can update link the richtextblock with footnotes block with the specified footnotes. 

while the intlinePanels footnotes has to be in the page model the richtext can be displayed in two models:

**Option 1:**

Using footnotes in RichTextField

Update any RichTextFields that you want to add footnotes feature. Add "footnotes" to the features argument for each RichTextField that you want to have this functionality. For instance:

class InformationPage(Page):
    body = RichTextField(
        features=[
            "h1",
            "h2",
            "h3",
            "h4",
            "footnotes",  # Make sure this line is part of the features
        ],
    )


Option 2 via streamblock:

In order to have footnotes available in a RichTextBlock, you will need to change RichTextBlocks to wagtail_footnotes.blocks.RichTextBlockWithFootnotes. For instance:

```
from wagtail_footnotes.blocks import RichTextBlockWithFootnotes

# ...

class MyPage(Page):
    body = StreamField(
        [
            # ...
            ("paragraph", RichTextBlockWithFootnotes()),  # Using RichTextBlockWithFootnotes
            # ...
        ],
    )
```

