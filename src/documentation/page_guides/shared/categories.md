# Categories (inline)

An inline list associating the page with one or more Categories from the shared Category snippet
list. Each row selects a single Category; rows can be reordered and removed.

Confirmed identical shape (single Category FK per row, orderable, deletable) on: **Author**,
**Article** — though each page uses its own child-row model (`AuthorPageCategory`,
`ArticlePageCategory` respectively), so the two are not literally the same relation, just the same
pattern.
