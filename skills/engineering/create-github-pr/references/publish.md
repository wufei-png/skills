# Publish a GitHub PR

Check for an open PR with the same source and target. If one exists, report any head mismatch, make only requested updates and return its URL.

Refresh checks affected by changed refs. Preview locally because `gh pr create --dry-run` can push. Push the reviewed commit if needed and verify the remote SHA.

Create the PR with the reviewed title, body and draft status. If the result is uncertain, confirm that no matching PR exists before retrying.

Verify the published source, target, head SHA, title, body, draft status and attachments. Return the URL and any unresolved discrepancies.
