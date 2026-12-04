# Fommes import package

You are preparing one JSON file that will be imported into the Fommes website (Wagtail CMS).
You do not need to know anything about the backend: these files describe everything the file may contain.

## Files

| File | Use it for |
|---|---|
| `import_dictionary.md` | **Start here.** How the file works (rules 1-13), then every page type: its fields, allowed parents and conditional requirements. |
| `import_template.json` | An empty file plus one example node per page type. |
| `import_schema.json` | The same rules, machine-readable. Use it to check your output. |
| `import_targets.json` | Every page that already exists on the live site: id, type, title, slug, parent. Use these ids for `parent_id`, for `page_id` on updates, and for links to existing pages. Ids from anywhere else are wrong. |

## The essentials

- One file: `{"_schema_fingerprint": "<fingerprint from import_schema.json>", "pages": [...], "relationships": [...]}`.
- Each page node: `model`, `action` (`create` or `update`), `client_key` (your own label), `fields`.
  - `create` needs exactly one of `parent_id` (an existing page, from `import_targets.json`) or `parent_ref` (the `client_key` of an EARLIER node in the file).
  - `update` needs `page_id` and never moves a page.
- A whole cascade fits in one file (for example a governance unit, its domains, their policies, decisions and mandates). List parents before their children.
- Links between pages (foreign-key and many-to-many fields) take an existing page id or a `client_key` from the same file. A `client_key` link may point to a node later in the file.
- Do not supply fields marked **automated**, and do not put numbers in titles: numbers are assigned on publishing.
- Footnotes: see rule 12. On an update, footnotes are only added, never removed, so do not resend footnotes that already exist.
- Use only the field names, block names and choice values listed in the dictionary. Anything else is rejected.
