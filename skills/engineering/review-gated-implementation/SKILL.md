---
name: review-gated-implementation
description: Independently review each authorized stage before committing and review the complete change. Requires implement-in-stages and delegated-change-review.
disable-model-invocation: true
---

# Review-Gated Implementation

Load `$implement-in-stages` and `$delegated-change-review` before editing. If either is unavailable, report the missing dependency and stop. Follow the staged workflow with these reviews.

Record `START_BASE=$(git rev-parse HEAD)` and the initial worktree status to exclude unrelated changes.

- Record `STAGE_BASE=$(git rev-parse HEAD)` before each stage. Before committing, run `$delegated-change-review` once on the inspected staged diff. Supply the stage goal, acceptance criteria, non-goals, `STAGE_BASE` and check results.
- After the final checks, run `$delegated-change-review` once on the task-related diff from `START_BASE`.

Include the review decisions and any incomplete gates in the implementation report.
