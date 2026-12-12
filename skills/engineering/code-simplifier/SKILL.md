---
name: code-simplifier
description: Simplify recently changed code without changing behavior. For a smaller PR, test which parts of the diff can be removed.
disable-model-invocation: true
---

# Code Simplifier

Work on the user's selected code or the current task's changes. For a review or plan only, describe proposed cuts and checks without editing.

## Establish the boundary

Identify the behavior to preserve from callers, tests and project instructions. For a PR, compare the actual target's merge base with the reviewed head. For local changes, inspect staged and unstaged edits and relevant untracked files. Leave unrelated work and staging intact, even in the same file.

## Simplify

- Prefer a clear name, a flatter branch, or an existing helper with the same contract. Keep separate owners, lifetimes and error paths distinct. Prefer explicit control flow to nested ternaries.
- Remove obsolete explanations and redundant steps. Keep rationale that explains a non-obvious constraint. Match nearby conventions and avoid unrelated formatting.
- Before removing a guard, fallback or retry, trace reachable inputs, failure signals and recovery. Preserve supported compatibility and failure behavior. Report suspected bugs separately.
- Only when asked to shrink a PR or justify the necessity of its parts, use [removal checks](references/ablation.md).

## Verify

Check the diff against the original behavior, including public APIs, output, side effects, performance-sensitive paths, ordering and errors. Run focused checks and any required project checks. Undo only your own unsupported changes. If validation is incomplete, state what remains unverified.

Summarize meaningful simplifications, checks and any risky cuts left out. Commit or publish only when explicitly requested.
