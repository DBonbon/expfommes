# content_io — upload content to production

Full background: `src/meta/decisions.md` D-074. Run everything in **WSL from the project root**.
Nothing writes unless you add `--commit`.

## Each upload

```bash
C=src/scripts/content_io/content.sh

# 0. If the content needs a new field or choice: change the model on develop, migrate, release FIRST.

# 1. Build the agent package (schema from local code + page list from prod)
$C handoff
#    -> give the agent the whole folder: src/scripts/tmp/handoff/

# 2. Put the agent's JSON in src/scripts/tmp/   (e.g. my-batch.json)

# 3. Dry run on prod — repeat until it ends "DRY RUN — nothing committed", no "VALIDATION FAILED"
$C import my-batch.json

# 4. Write the pages as drafts — note the ids it prints
$C import my-batch.json --commit

# 5. Check in Wagtail, then publish (first new id; --extra for pages the batch updated)
$C publish --from <first new id> --extra <id,id>            # lists only
$C publish --from <first new id> --extra <id,id> --commit   # publishes
```

## Other commands

```bash
$C download [--root 3]          # page content from prod -> src/scripts/tmp/prod_download/
$C import my-batch.json --local # dry run against the local docker DB (local ids differ from prod)
```

## Where things land

| What | Where | Notes |
|---|---|---|
| Agent package | `src/scripts/tmp/handoff/` | rebuilt (overwritten) by every `handoff`; not in git |
| `import_targets.json` | `src/scripts/tmp/handoff/` | prod page list, fresh on every `handoff` |
| Schema files | `src/scripts/import_schema/` | regenerated from code by `handoff`; in git — commit them with model changes |
| Your batch JSON | `src/scripts/tmp/` | one-off; delete when done |

## Don't

- Re-run `import --commit` to publish a batch already imported: it creates duplicates. Use `publish`.
- Give the agent `src/scripts/import_schema/import_targets.json`: those are LOCAL ids.
- Re-import a page with footnotes: they are added again, never replaced.
