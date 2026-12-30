---
name: disk-cleanup
description: Identify what takes up disk space and remove files only on request.
disable-model-invocation: true
---

Rank reclaimable space by actual usage, recovery cost and who still depends on the data.

When asked to clean up, remove clear candidates with the owning software's tools where possible. Use $cleanup-merged-worktrees for merged worktrees. Leave uncertain items for the user.

Report actual savings and the largest remaining consumers.
