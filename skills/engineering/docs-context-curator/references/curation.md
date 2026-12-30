# Curation details

## Move bundles deliberately

- Prefer a directory move when an HTML review and its images, JSON snapshots, or logs form a bundle.
- Check both links into the bundle and relative links out of it. Resolve relative URLs against the active HTML `<base>`. Preserve recorded observations.
- Treat code and configuration references as migration consumers. Keep live fixtures accessible to tests. Update paths and rerun consumers with assertions unchanged.
- Preserve licensing, attribution, editable-source references, and original research. When a generated page changes, find its generator before repairing disposable output.
- Detect same-name destinations, existing targets, overlapping directory moves, and symlinked paths before moving.
- Verify each batch against the Git diff.

## Keep the history index useful

Follow the project's archive convention. If none exists, use `archive/INDEX.md` at the root. Keep status, governing sources and task-specific links in the current entry point. List the topic, former name, record location, lookup condition and current successor in the index.

```markdown
# History

Read only to investigate a prior decision, build, or compatibility issue.

| Topic and former name | Record | Consult when | Current source |
| --- | --- | --- | --- |
| Initial input prototype; whitebox | [Prototype notes](input-prototype.md) | Tracing the original device assumptions | [Input contract](../docs/input.md) |
```

Leave full narratives, commands and historical approvals in the record. Split a large index by topic only when needed.

Match the project's search tools. For ripgrep, merge useful archive exclusions into `.rgignore`. Scope historical searches to the relevant records.

## Clean-checkout validation

Check references against tracked files. For ignored build products, retain the original build identity and document the local path, prerequisites and reproduction commands. Keep unverified results pending.

## Reading-path evaluation

After migration, use separate fresh contexts for an ordinary development question and a historical question. Record the host, task, observed file reads, whether current rules were found, and whether the historical record was retrievable. Compare a helper-assisted run with existing commands or a temporary-script run only when actually measuring that tradeoff.
