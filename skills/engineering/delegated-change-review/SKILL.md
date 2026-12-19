---
name: delegated-change-review
description: Run one fresh, read-only code-review subagent, adjudicate its findings, apply accepted fixes, and verify them.
disable-model-invocation: true
---

# Delegated Change Review

1. Start one fresh, read-only subagent with `fork_turns: "none"` and `$review-agent`. Supply the exact scope, goal, acceptance criteria, base and check results. Ask it to inspect relevant code, tests, and call sites without editing or delegating.
   When compatibility is at stake, ask the reviewer to trace the consumer most likely to break, even if it only reads stored data or messages. Have them try a reachable counterexample and support any finding with expected and actual behavior from a read-only check or a concrete code path.
   Tell the reviewer to use `$karpathy-guidelines` and `$tidy` only as optional checklists. Keep `$review-agent` scope and format. Only confirmed regressions introduced by this change qualify as P0–P3 findings. Report material uncertainties as risks without triggering fixes or further review.
2. Wait for its conclusion without rushing a healthy reviewer. If you cannot obtain a conclusion, report the gate as incomplete.
3. Verify every P0-P3 finding yourself. Record rejected findings with the reason. If none are accepted, skip to the summary. Otherwise apply accepted findings one at a time through the implementation owner when one exists, or fix them yourself, then rerun the relevant checks after each fix.
4. Summarize the change, findings and decisions, fixes, verification, unverified items, and remaining risks.
