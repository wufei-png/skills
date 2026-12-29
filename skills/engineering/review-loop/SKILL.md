---
name: review-loop
description: Run a bounded review and fix loop with a fresh reviewer each round. Requires delegated-change-review.
license: MIT-0
disable-model-invocation: true
---

# Review Loop

Use the user's positive round limit, or `3` by default.

Run `$delegated-change-review` once per round on the current diff against the original base. Keep the scope and acceptance criteria fixed and pass the latest check results. If the skill is unavailable or the review is incomplete, stop and report the gap.

Repeat **only if a P0–P2 finding was accepted and rounds remain**. Report the round limit as a residual risk only if it prevents that follow-up review, naming the fixes still awaiting review.

Summarize decisions, fixes, checks and any remaining gaps or risks. Include round details only when they explain a decision.
