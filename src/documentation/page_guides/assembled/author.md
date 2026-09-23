# Author

The page representing an individual Fommes author and providing the author context under which
authored publications can be created.

Use [**Article**](article.md) instead when you're publishing the authored work itself — create it under the
appropriate Author, rather than here. If you only need an ordinary site user account, without a
public author presence, an Author page isn't needed at all. See also [**Authors**](authors.md).

## Content

### Title
Give the author page its public title.

### Intro
Optional introductory content.

### Body
See [**Body — homepage-style composition**](../shared/homepagestory-body.md) (shared) for the available components and limits.

### User
Optionally links this Author page to a site user account.

### Categories
Select one or more Categories this author focuses on. Each row selects a single Category from the
shared Category list; rows can be reordered and removed.

## SEO
This page uses the standard **SEO** tab shared across Fommes pages. See [**SEO**](../shared/seo.md) (shared).

## Settings
This page uses the standard Fommes/Wagtail page settings, including publication scheduling and
menu/navigation controls. See [**Settings & publishing**](../shared/settings-publishing.md) (shared).

In particular, **Is nav group** changes the function of the page: when enabled, the page acts only
as a navigation grouping node and redirects visitors to its first live child. Do not add substantive
page content when using an Author page this way.

## Page location
An Author can be created under [**Authors**](authors.md) only.

An Author can contain: Article, Fictionary Item, Section Content, Section Index, Section Landing, Topic.

The **Add child page** list is the authoritative current list.

Note: `AuthorPage.save()` maintains an internal, non-editable article count (how many published
Articles exist under this Author) each time the page is saved. It isn't a field you fill in — it's
system-maintained and used elsewhere (e.g. the API), not part of this edit form.
