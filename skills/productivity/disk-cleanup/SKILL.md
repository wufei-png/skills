---
name: disk-cleanup
description: Find what uses disk space and reclaim space when requested. Uses cleanup-merged-worktrees for merged Git worktrees.
disable-model-invocation: true
---

# Disk Cleanup

Find the largest consumers of disk space by actual usage. Weigh the space each cleanup would reclaim against the cost of rebuilding or restoring the data, who shares it, and which tasks still use it.

Prioritize large savings at low recovery cost. When asked to clean up, remove clear candidates and leave uncertain ones for the user to decide.

Prefer the cleanup tools provided by the software that owns the data. Use `$cleanup-merged-worktrees` for merged Git worktrees.

After cleanup, report the space actually reclaimed and what still uses the most space.
