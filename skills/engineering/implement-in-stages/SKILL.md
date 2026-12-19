---
name: implement-in-stages
description: Implement an authorized change in dependency order, verifying and committing each stage locally.
disable-model-invocation: true
---

# Implement in Stages

## Plan

Use the user's stage limit when provided; otherwise use at most 10 stages. If a sound breakdown requires more, stop and report why rather than forcing unrelated work together.

Consult the `karpathy-guidelines` skill when available.

Order stages by dependency. Each stage must deliver one meaningful, independently checkable result using only earlier stages. Define acceptance criteria that verify the stage contract rather than implementation details. Each stage should justify one commit that leaves the repository valid.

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

1. Implement only that stage and run its checks.
   Verify the promised result directly. Captured arguments prove forwarding. To verify rendering, inspect the output from that run. If a required check is blocked, report the gap and leave the stage uncommitted.
2. Stage and inspect the exact diff to commit.
3. Commit once the checks pass.

After the final stage, check the complete change against the task, run the full applicable checks, and commit any resulting verified fixes.

## Report

Report the commits, checks and results, and remaining risks or blockers.
