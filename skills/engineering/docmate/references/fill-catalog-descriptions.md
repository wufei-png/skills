# Fill DocMate Catalog Descriptions

Copy this prompt into your own agent. Include a path to override DocMate's default catalog.

```text
Fill in missing repository descriptions in docmate.catalog.json.

Use the path I provide or DocMate's catalog lookup order. Ask for the path if the catalog is missing.

1. Before writing, save a timestamped backup beside the catalog, e.g. docmate.catalog.json.backup-YYYYMMDD-HHMMSS.
2. Fill only missing or empty repos[].description fields. Use only local files under repos[].path. Start with the README, docs and package metadata, then inspect a few top-level entries if needed. Skip unreadable paths or projects with insufficient evidence.
3. Limit Chinese descriptions to 80 characters and English descriptions to 140. Preserve repo order, use two-space indentation and validate the saved JSON.

Report catalog and backup paths, counts, updated descriptions by repo and reasons for skips.
```
