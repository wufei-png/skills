---
name: delegated-change-review
description: Get one independent code review, verify the findings, then fix and test accepted issues.
disable-model-invocation: true
---

# Delegated Change Review

1. Start one fresh, read-only subagent with `fork_turns: "none"` and `$review-agent`. Give it the scope, goal, acceptance criteria, base and check results. Have it inspect relevant code, tests and call sites without editing, delegating or contacting the user.
2. Keep the `$review-agent` scope and format. Use `$karpathy-guidelines` and `$tidy` only as optional checklists. Reserve P0–P3 for confirmed regressions introduced by this change. Report uncertainties as risks without triggering fixes or another review.
3. Wait for the review to finish. If you cannot get a conclusion, stop and report the review as incomplete.
4. Verify each finding yourself. [Resolve material disagreements](references/disagreements.md) before accepting or rejecting a finding or its proposed fix. Explain any rejections.
5. Have the implementation owner fix accepted issues one at a time, or do it yourself if there is no owner. Rerun the relevant checks after each fix.

Summarize decisions, accepted priorities, fixes, checks and remaining risks. Return these to the calling workflow for a single report when applicable.
