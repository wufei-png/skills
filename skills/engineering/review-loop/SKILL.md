---
name: review-loop
description: Run a bounded code-review and fix loop with fresh, read-only reviewer subagents.
license: MIT-0
disable-model-invocation: true
---

# Review Loop

Use the user's positive round limit, or `3` by default.

For each round:

1. Start one fresh, read-only subagent with `fork_turns: "none"` and `$review-agent`. Supply the exact scope, goal, acceptance criteria, base and check results. Ask it to inspect relevant code, tests, and call sites without editing or delegating.
   Tell the reviewer to use `$karpathy-guidelines` and `$tidy` only as optional checklists. Keep `$review-agent` scope and format. Only **confirmed regressions introduced by this change** qualify as P0–P3 findings. Report material uncertainties as risks without triggering fixes or further review.
2. Wait for its conclusion without rushing a healthy reviewer. If you cannot obtain a conclusion, end the loop and report the incomplete round. Verify every P0–P3 finding yourself. Record rejected findings with the reason.
3. Apply accepted findings one at a time through the implementation owner when one exists, or fix them yourself, then rerun the relevant checks after each fix.
4. Repeat with another fresh reviewer **only if a P0–P2 finding was accepted and rounds remain**. Report the round limit as a residual risk only if it prevents that follow-up review, naming the fixes still awaiting review.

## Report

Summarize decisions, fixes, checks and any remaining gaps or risks. Include round details only when they explain a decision.
