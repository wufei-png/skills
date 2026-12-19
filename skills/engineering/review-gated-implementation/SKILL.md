---
name: review-gated-implementation
description: Check, independently review and commit each authorized stage, then review the complete change. Requires delegated-change-review.
disable-model-invocation: true
---

# Review-Gated Implementation

## Plan

Use the user's stage limit when provided; otherwise use at most 10 stages. If a sound breakdown requires more, stop and report why rather than forcing unrelated work together.

Record `START_BASE=$(git rev-parse HEAD)` and the current worktree status so the final review can exclude unrelated pre-existing changes.

Consult the `karpathy-guidelines` skill when available.

Order stages by dependency. Each stage must deliver one meaningful, independently checkable result using only earlier stages. Define acceptance criteria that verify the stage contract rather than implementation details. Each stage should justify independent review and one commit that leaves the repository valid.

Prefer vertical slices. Prove uncertain integration paths early. For wide or compatibility-sensitive changes, add the new form, migrate callers in safe batches, then remove the old form.

Use a preparatory-refactor stage only when it creates a materially safer seam for later work. Use an integration-only stage only when independently valid intermediate states are genuinely impossible.

State the plan briefly:

```text
1. <Stage> — delivers <result>; depends on <earlier stages or none>; check with <commands>.
```

If implementation evidence invalidates the plan, revise only unfinished stages.

## Execute

Work one stage at a time in the current tree. Isolate the stage diff from any other staged work. Never stage or commit unrelated pre-existing changes.

For a bug fix, reproduce the failure before editing when feasible. After the fix, rerun the same input and a nearby case that should stay unchanged.

For each stage:

1. Record `STAGE_BASE=$(git rev-parse HEAD)`, implement only that stage, and run its checks.
   Verify the promised result directly. Captured arguments prove forwarding. To verify rendering, inspect the output from that run. If a required check is blocked, report the gap and leave the stage uncommitted.
2. Stage and inspect the exact diff to commit.
3. Use `$delegated-change-review` on that staged diff with the stage goal, acceptance criteria, non-goals, `STAGE_BASE`, and check results.
4. If there are accepted fixes, restage them, inspect the commit diff, and rerun the stage checks. Commit after one completed review or an explicit waiver from the user.

After the final stage, check the complete task and run the full applicable checks. Use `$delegated-change-review` once on the task-related change from `START_BASE`, rerun the checks after accepted fixes, and commit any remaining fixes.

## Report

Report the commits, checks and results, review outcomes, deferred findings, and remaining risks or blockers.
