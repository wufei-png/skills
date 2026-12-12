# Curation details

## Move bundles deliberately

- Prefer a directory move when an HTML review and its images, JSON snapshots, or logs form a bundle.
- Check both links into the bundle and relative links out of it. Honor HTML `<base>` before judging relative URLs. A repair to a link is different from changing a recorded observation; retain the latter.
- Treat code and configuration references as migration consumers. A fixture used by a test belongs with fixtures rather than inside an archive hidden from normal tooling. Update the literal path and prove the consumer still works; do not relax the assertion.
- Preserve licensing, attribution, editable-source references, and original research. When a generated page changes, find its generator before repairing disposable output.
- Detect same-name destinations, existing targets, overlapping directory moves, and symlinked paths before moving. Keep a path map in task scratch space when useful; a permanent project manifest is not required.
- Use Git diff/history and per-batch validation for recovery. A read-only helper is not a transactional migration or rollback system.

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

Match the project's search tools. For ripgrep, merge useful archive exclusions into `.rgignore`. Keep targeted history lookup possible. Avoid broad `--no-ignore` or `git grep` sweeps. Search exclusions affect discovery but do not restrict access.

## Clean-checkout validation

Distinguish tracked material from ignored caches and build products. A local HTML page can work only because an ignored directory exists. Preserve the recorded build identity, but describe the local artifact as a path plus reproducible commands and prerequisites. Do not substitute a current build's hash or claimed result for an old one.

Check representative references against tracked files as well as the local filesystem when clean-checkout availability matters. Keep platform, human, performance, and listening results pending unless the corresponding evidence exists.

## Reading-path evaluation

After migration, use separate fresh contexts for an ordinary development question and a historical question. Record the host, task, observed file reads, whether current rules were found, and whether the historical record was retrievable. Compare a helper-assisted run with existing commands or a temporary-script run only when actually measuring that tradeoff.
