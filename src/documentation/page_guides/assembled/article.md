# Article

A distinct authored publication, ranging from a simple story or commentary to a substantial
research or scientific article.

Use [**Section Content**](section-content.md) instead when the content primarily explains a permanent part of the site's
structure or organization. Use [**Section Landing**](section-landing.md) instead when you need a branch homepage or
navigation surface. Authorship, publication metadata, topics, categories, tags and references are
all meaningful on an Article — that's the signal you've picked the right page type.

## Content

### Intro
Optional introductory content.

### Body
See [**Body — article-style composition**](../shared/articleblock-body.md) (shared) for the available components.

### Cover image
Optional. Used on the article index page if no images are found in the article body itself.

### Language
The original language of the article. Required (defaults to the site's default language).

### Categories
See [**Categories**](../shared/categories.md) (shared).

### Tags
Free-form tags for the article — distinct from Categories (which pick from a fixed shared list).
This is the only page in the population with a Tags field so far.

### Footnotes
An inline footnotes list. (Shared footnotes concept is still a stub — see `footnotes.md`.)

### Featured
A boolean flag. Administrator-facing meaning of "featured" (e.g. where it surfaces on the frontend)
isn't established from the backend alone — flagging rather than guessing.

### Topics
See [**Topics**](../shared/topics.md) (shared).

### Draft
See [**Draft**](../shared/draft.md) (shared).

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
Article is the confirmed exception to the shared Settings pattern (see `settings-publishing.md`):
instead of Show in menus / Is nav group, its Settings tab has **Post date** (the article's publish
date, distinct from Wagtail's own Go live/Expire scheduling).

## Page location
An Article can be created under [**Author**](author.md) only. It cannot contain child pages.

<!-- From a code comment in article.py: "gov-unit-authored articles need GovUnit -> SectionLanding/
     Content -> Article path, not yet designed (see hierarchy log)." This is a known, currently
     unsupported path — worth surfacing to an administrator who expects to publish an Article under
     a GovUnit-owned section rather than under an Author. -->
