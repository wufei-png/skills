---
name: implement-in-stages
description: Implement an authorized change in dependency order, verifying and committing each stage locally.
disable-model-invocation: true
---

# Implement in Stages

## Plan

Respect any stage limit the user sets. If it would force unrelated work together, explain the tradeoff.

Consult the `karpathy-guidelines` skill when available.

Order stages by dependency. Each stage must deliver one meaningful, independently checkable result using only earlier stages. Define acceptance criteria that verify the stage contract rather than implementation details. Each stage should justify one commit that leaves the repository valid.

Prefer vertical slices. Prove uncertain integration paths early. For wide or compatibility-sensitive changes, add the new form, migrate callers in safe batches, then remove the old form.

Use a preparatory-refactor stage only when it creates a materially safer seam for later work. Use an integration-only stage only when independently valid intermediate states are genuinely impossible.

Briefly describe each stage’s outcome, dependencies, and checks.

If implementation evidence invalidates the plan, revise only unfinished stages.

## Execute

Work one stage at a time in the current tree. Isolate the stage diff from any other staged work. Never stage or commit unrelated pre-existing changes.

Reproduce bugs before editing when possible. Verify the fix with the same input.

For each stage:

1. Implement only that stage. Run its checks and compare the actual result with the acceptance criteria.
2. Stage and inspect the exact diff to commit.
3. Run any pre-commit review specified by the calling workflow. After fixes, restage, inspect the updated diff and rerun the stage checks.
4. Commit only after all required checks pass and any required review is complete or explicitly waived by the user.

After the final stage, check the complete change against the task and run all applicable checks. Run any final review specified by the calling workflow. Rerun the checks after fixes and commit them only if they pass.

## Report

Report the commits, checks and results, and remaining risks or blockers.
