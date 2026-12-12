# Optional check interface

Use Python 3.11+ and the standard library. Resolve `<skill-directory>` from the loaded skill location; paths below are placeholders. Existing project tooling takes precedence when it covers the task.

Use `--help` for options and page through results only as needed. For unsupported formats use project tooling or a temporary local check. Keep project-specific adaptations out of the installed skill.

```bash
python3 <skill-directory>/scripts/doc_checks.py --help
python3 <skill-directory>/scripts/doc_checks.py inventory --root <project-root> --path docs --exclude docs/archive
python3 <skill-directory>/scripts/doc_checks.py refs --root <project-root> --target docs/old.md --path docs --path tests --path tools
python3 <skill-directory>/scripts/doc_checks.py links --root <project-root> --path README.md --path docs/current
python3 <skill-directory>/scripts/doc_checks.py moves --root <project-root> --plan <scratch-directory>/moves.json
```

All commands are read-only. `inventory` emits file metadata and document titles, not bodies. `refs` emits source locations and matched destination tokens, not complete source lines. `links` checks local destinations and supported section anchors. `moves` checks a supplied path mapping; it never moves or rewrites files.

The temporary move plan is a JSON array:

```json
[{"source": "docs/old.md", "target": "archive/notes/old.md"}]
```

Targets are explicit; the helper does not pick an archive root, flatten paths, or assign lifecycle state. Directory sources are allowed, but overlapping sources/targets, occupied targets, and symlinks require resolution before proceeding.

## Selection and output

- `inventory`, `refs`, and `links` require repeated `--path` scopes. `--exclude` omits a relative file or subtree. Scopes and exclusions are literal paths, not globs. Supply the actual archive exclusions for the task. No archive directory is inferred.
- In a Git working tree, selection includes tracked and untracked non-ignored files. Git's standard ignore rules apply, not `.rgignore`. The agent must pass archive exclusions explicitly. `--include-ignored` opts into filesystem traversal of the supplied scopes, including ignored files. Non-Git projects use scoped filesystem traversal.
- Paths are project-relative POSIX paths. Reject absolute scope/move paths, `..`, backslashes, and symlinked paths. The explicit project root itself is resolved once, so system aliases such as a symlinked temporary root work.
- JSON is the output interface. `--limit` (default 40) and `--offset` page items. `total` and `has_more` describe unshown items. Coverage reports selected/read/skipped files and a bounded sample of skipped paths.
- Text reads are limited by `--max-bytes` (default 1 MiB per file). Binary, oversized, unsafe, or unreadable text sources are reported as skipped. Narrow a scope or deliberately raise the limit when appropriate.
- Exit `0` means no detected check failure. Exit `1` means a confirmed link or move finding, or an incomplete source scan. Exit `2` means an invalid command, path, or plan. `unverified-anchor` notices appear in `items` with a `reason` and do not change the exit status on their own.

## Supported checks and limits

Static link extraction parses common Markdown inline and reference links and images. `links` reports a reference at its use, including when its label contains inline code. Indented code blocks, fenced code (including fences inside lists), comments, and code spans are skipped. `refs` also includes reference definitions as migration candidates.

HTML path checks cover `href`, `src`, and `poster`, including inside `<template>` and `<noscript>`. Relative URLs use the first active HTML `<base>`.

`links` checks nonempty fragments on same-page and cross-file links by default. It decodes URL-encoded UTF-8 and reports confirmed absent sections as `missing-anchor`. An absent file still produces `missing-path`. Linked targets may be read outside the source `--path` scopes within the project root. Target reads honor `--exclude` and `--max-bytes`.

- **Markdown (`.md`, `.markdown`)** supports top-level ATX headings (`# ...`) and single-line Setext headings. Slugs follow GitHub's lowercase, spacing, punctuation, and duplicate-suffix rules for the supported subset, including Chinese text, common inline emphasis and code, character references, and simple inline link labels. Nested or multiline headings, reference-link markup in headings, and embedded HTML anchors can leave a fragment unverified. [GitHub section-link rules](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#section-links)
- **Static HTML (`.html`, `.htm`)** checks literal `id` values and `<a name>` with case-sensitive matching. IDs inside templates or script-disabled fallbacks require the target renderer, as do script-generated IDs. When an anchor may depend on those conditions, it is reported as `unverified-anchor`.
- Unsupported target formats, excluded or unreadable targets, renderer-specific URLs, website-root paths, and templates can also produce `unverified-anchor`. Use the project renderer or link checker for those cases. Remote URLs are outside the scan.

`refs` also searches literal target paths and basenames in selected UTF-8 text, including code, tests, and configuration. Literal hits are **candidates**, not proven consumers. Dynamic paths, custom URI schemes, generated includes, notebook attachments, and engine-specific resource loading need native tooling or a task-local adapter. No match never proves the absence of dependencies.

`links` uses working-tree files. Validate tracked availability, build output, and intended reader behavior with project checks when they matter. `moves` checks paths and collisions, not outbound-link repair, content preservation, permissions at publish time, or atomic rollback. Validate the actual diff and consumers separately.
