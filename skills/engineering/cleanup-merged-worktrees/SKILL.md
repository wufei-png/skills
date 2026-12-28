---
name: cleanup-merged-worktrees
description: Remove local worktrees, branches, and build artifacts for merged PRs and MRs.
disable-model-invocation: true
---

# Clean Up Merged Worktrees

Confirm that the associated PR or MR was merged. For squash merges and rebases, compare what landed with the local changes to identify any remaining work.

Remove inactive worktrees and local branches with no outstanding work, along with their dedicated temporary build artifacts. Keep anything in use, of uncertain ownership, or containing unsaved work. Ask before cleaning up a PR or MR closed without merging.

Report what you removed, how much space you reclaimed, and why you kept anything else.
