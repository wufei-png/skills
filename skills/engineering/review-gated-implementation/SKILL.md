---
name: review-gated-implementation
description: Implement changes in stages with independent reviews before each commit and after the final stage.
disable-model-invocation: true
---

Follow $implement-in-stages with $delegated-change-review. Confirm both are available before editing. Record the initial HEAD and worktree status to exclude unrelated changes.

- Before each stage commit, review the staged diff once against the stage's starting HEAD. Include the stage goal, acceptance criteria, non-goals and check results.
- After final checks, review the complete task diff once against the initial HEAD, focusing on interactions between stages and regressions.

Include review decisions and incomplete reviews in the final report.
