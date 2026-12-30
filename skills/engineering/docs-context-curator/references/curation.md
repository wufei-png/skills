# Document migration

## Move bundles deliberately

Move HTML reports with their media, snapshots and logs. Resolve relative links against the active HTML `<base>`. Check incoming and outgoing references, including code, configuration and test fixtures. Update generators before rebuilding outputs.

Check for collisions, overlapping moves and symlinks. Preserve attribution, source files and recorded observations. Rerun affected consumers with their original assertions.

## Keep the history index useful

Follow the project's convention or use `archive/INDEX.md`. For each record, list its former name, location, when to consult it and the current source. Keep active rules and pending checks in the current entry point. Leave historical commands and approvals in the record.

## Clean-checkout validation

Verify paths against tracked files. For ignored artifacts, record the build identity, prerequisites and reproduction commands.

## Reading-path evaluation

When measuring how agents find information, use separate fresh contexts for a current task and a historical question. Record the files actually read and whether each agent found the right source.
