# Publish a GitHub PR

Confirm the destination and access. Check outgoing content for private data. Look for an open PR with the same source and target.

If one exists, flag any head mismatch. Apply and verify only explicitly requested updates to that PR. Return its URL and stop.

For a new PR, confirm the draft state from the request and repository rules.

Recheck the range and refresh evidence affected by changed refs. Preview locally because `gh pr create --dry-run` can push.

If needed, push the reviewed commit normally and verify the remote SHA.

Run `gh pr create` with `--repo` set to the target repository, `--base` to the target branch and `--head` to the source branch. Qualify a fork branch as `owner:branch` where supported.

Pass the reviewed title with `--title` and the exact body in a temporary file with `--body-file`. Add `--draft` for a draft PR.

After an uncertain result, retry only after a successful lookup rules out a matching PR. Verify the target, source, head SHA, title, body, draft state and rendered evidence. Return the URL or partial result and any gaps.

Monitor CI or handle feedback only as requested. Tie results to the tested head or merge commit.
