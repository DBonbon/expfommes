# TopicPage Import

This directory contains the established workflow for importing Fommes `TopicPage` content and relationships into Wagtail from JSON.

Production Wagtail is the source of truth.

## Files

```text
src/scripts/topic_import/
├── README.md
├── import_topics.py
├── example_topics_import.json
└── fommes_topics_import_v1.json
```

* `import_topics.py` — importer.
* `example_topics_import.json` — reference JSON contract.
* `fommes_topics_import_v1.json` — current production import package.

The importer is run through `manage.py shell`.

---

## JSON Contract

An import package contains:

```json
{
  "pages": [],
  "relationships": []
}
```

Every page has a unique `ref`. Relationships use these refs to identify pages within the package.

### Create

Use `create` only when the TopicPage does not already exist.

```json
{
  "operation": "create",
  "ref": "example-topic",
  "parent_id": 601,
  "page_type": "TopicPage",
  "title": "Example Topic",
  "slug": "example-topic",
  "topic_type": "concept",
  "summary": "<p>Short summary.</p>",
  "body": [
    {
      "type": "paragraph",
      "value": "<h2>What Example Topic Is</h2><p>Full article...</p>"
    }
  ]
}
```

The current canonical Topics parent is:

```text
601 — Topics
```

If the Wagtail tree changes, verify the parent ID before preparing a new batch.

### Update

Use the real Wagtail page ID for an existing TopicPage.

```json
{
  "operation": "update",
  "ref": "constitution",
  "id": 554,
  "topic_type": "concept",
  "summary": "<p>Short summary.</p>",
  "body": [
    {
      "type": "paragraph",
      "value": "<h2>What a Constitution Is</h2><p>Full article...</p>"
    }
  ]
}
```

Identity rules:

* `id` = real Wagtail page ID.
* `ref` = stable identifier inside the import package.
* Do not identify existing pages by title.
* A `create` whose slug already exists is skipped; it does not update that page.
* Once a page exists, subsequent imports must use `update` with its Wagtail ID.

An existing page needed only to resolve relationships can use a minimal entry:

```json
{
  "operation": "update",
  "ref": "legitimacy",
  "id": 416
}
```

---

## TopicPage Body

`TopicPage.body` is a Wagtail `StreamField` using `PillarBlock`.

Body must therefore use StreamField block structure:

```json
"body": [
  {
    "type": "paragraph",
    "value": "<h2>Heading</h2><p>Article...</p>"
  }
]
```

Do not send `body` as a plain string.

For a normal TopicPage article, the complete RichText article can be stored in one `paragraph` block. Other PillarBlock types can be used when the content actually requires them.

---

## Relationships

Relationships reference page `ref`s:

```json
{
  "from_ref": "bindingness",
  "relation_type": "broader",
  "to_ref": "normative-hierarchy"
}
```

The routine taxonomy vocabulary is:

* `broader`
* `narrower`
* `related`

Conventions:

* Author `broader`; do not separately create its inverse `narrower`.
* `related` is symmetric and should be supplied once.
* Richer semantic relationship types already supported by `TopicRelationship` remain available and should be used when they express the relationship more precisely.

Existing relationships are skipped on rerun rather than duplicated.

---

## Running the Import

Local project:

```text
C:\Users\yrfri\pycharmProjects\fommes
```

Import directory:

```text
C:\Users\yrfri\pycharmProjects\fommes\src\scripts\topic_import\
```

### Copy a locally prepared JSON package to Render

From PowerShell:

```powershell
scp "C:\Users\yrfri\pycharmProjects\fommes\src\scripts\topic_import\fommes_topics_import_v1.json" render:src/scripts/topic_import/
```

`import_topics.py` normally reaches Render through deployment. If necessary, it can also be copied manually:

```powershell
scp "C:\Users\yrfri\pycharmProjects\fommes\src\scripts\topic_import\import_topics.py" render:src/scripts/topic_import/
```

### Connect

```bash
ssh render
cd src
```

At this point `manage.py` is in the current directory and the import files are at:

```text
scripts/topic_import/import_topics.py
scripts/topic_import/fommes_topics_import_v1.json
```

### Dry run

Always run first:

```bash
IMPORT_DRY_RUN=1 IMPORT_JSON_PATH=scripts/topic_import/fommes_topics_import_v1.json python manage.py shell < scripts/topic_import/import_topics.py
```

Review `created`, `updated`, `skipped`, `relationships_created`, and especially:

```json
"errors": []
```

The dry run makes no database changes.

### Real run

If the dry-run result is correct:

```bash
IMPORT_JSON_PATH=scripts/topic_import/fommes_topics_import_v1.json python manage.py shell < scripts/topic_import/import_topics.py
```

Then verify representative pages in Wagtail, including summary, body and relationships.

---

## Preparing a New Batch

For each new batch:

1. Start from the current production TopicPage inventory.
2. Determine which topics already exist.
3. Use `update` + Wagtail ID for existing topics.
4. Use `create` + correct parent ID for new topics.
5. Prepare body using the PillarBlock structure.
6. Add relationships using package refs.
7. Run the dry import.
8. Review the report.
9. Run the real import.
10. Verify the result in Wagtail.

Do not use this importer to move existing pages in the Wagtail tree.

---

## Current Production References

These IDs were current when this workflow was established:

```text
601 — Topics
554 — Constitution
555 — Social Contract
556 — Principles
557 — Stewardship
```

They are references, not permanent configuration. Production remains authoritative.

---

## Scaling

The next planned layer is a **Topic Registry/export** from production containing the current TopicPages, IDs and relationships.

The intended workflow is:

```text
Production registry
        ↓
AI/editorial topic work
        ↓
Import JSON
        ↓
Dry run
        ↓
Production import
        ↓
Updated production registry
```

This README, `import_topics.py`, and `example_topics_import.json` together form the starting context for future AI sessions working on TopicPage management.
