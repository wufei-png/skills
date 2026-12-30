---
name: delegated-change-review
description: Get one independent review, then fix and test confirmed issues.
disable-model-invocation: true
---

Start one fresh, read-only subagent with `fork_turns: "none"` and $review-agent. Supply the scope, goal, acceptance criteria, base and check results. Have it return questions with its findings. Use $karpathy-guidelines and $tidy as optional checklists.

Wait for a conclusion. If unavailable, report the review as incomplete and stop.

Verify each finding yourself. [Resolve material disagreements](references/disagreements.md) before deciding. Explain rejections and report uncertainties as risks.

Have the implementation owner fix confirmed regressions one at a time, or fix them yourself if there is no owner. Rerun relevant checks after each fix.

Report decisions, accepted priorities, fixes, checks and remaining risks once, through the calling workflow when applicable.
