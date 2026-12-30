---
name: code-simplifier
description: Simplify changed code while preserving behavior.
disable-model-invocation: true
---

Simplify the selected code or current task changes. For reviews and plans, stop at proposed cuts and checks.

For a PR, compare the reviewed head with its merge base against the actual target. Locally, include staged, unstaged and relevant untracked changes. Preserve unrelated edits and staging within shared files.

Derive expected behavior from callers, tests and project guidance. Reuse helpers when ownership, lifetime and failure behavior match. Trace reachable inputs and recovery before removing guards, fallbacks or retries. Preserve non-obvious rationale.

Use [removal checks](references/ablation.md) when asked to shrink a PR or justify its parts.

Verify compatibility, side effects, ordering, errors and performance-sensitive paths with focused and required checks. Revert unsupported simplifications. Report meaningful changes, verification gaps and suspected bugs separately. Commit or publish only on request.
