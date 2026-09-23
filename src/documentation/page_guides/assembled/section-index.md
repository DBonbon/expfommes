# Section Index

A generated discovery or listing surface that presents selected existing content according to its
configured content type and filters.

Use [**Section Landing**](section-landing.md) instead when you need to manually compose a landing page. Use **Section
Content** instead when you need a substantive explanatory page rather than a generated listing.

## Content

### Intro
Optional introductory content.

### Page type
Which kind of page to fetch and display as children: [**Article**](article.md), [**Tool**](tool.md), [**Project**](project.md), or
[**Topic**](topic.md). Optional — leave blank if using one of the other filtering modes below instead.

### Show author articles
When enabled, shows all Articles belonging to the Author who owns this page's branch (found by
walking up the tree to the nearest Author ancestor).

### Filter topics
Optional. Shows all live Articles tagged with any of the selected Topics, site-wide (not limited to
this page's branch).

> **Known issue:** accessing this feature's underlying data from within the page's own listing logic
> has been observed to blank the page entirely — a real, previously-documented backend bug, not
> resolved as of the source consulted for this guide. Treat Filter topics as unreliable until this
> is confirmed fixed; Show author articles and Page type do not share this problem.

### Draft
See [**Draft**](../shared/draft.md) (shared).

## SEO
See [**SEO**](../shared/seo.md) (shared).

## Settings
See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

## Page location
A Section Index can be created under [**Section Landing**](section-landing.md), [**Section Content**](section-content.md), [**Author**](author.md),
[**Governmental Unit**](govunit.md), or [**Authors**](authors.md). It cannot contain child pages.
