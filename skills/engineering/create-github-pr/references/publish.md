# Publish with the GitHub CLI

Run `gh pr create` with `--repo` set to the target repository, `--base` to the target branch and `--head` to the source branch. Qualify a fork branch as `owner:branch` where supported.

Pass the reviewed title with `--title` and the exact body in a temporary file with `--body-file`. Add `--draft` for a draft PR.
