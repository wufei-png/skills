---
name: consensus-review-loop
description: Review and fix a change in bounded rounds, resolving disputed findings with the reviewer before applying fixes.
license: MIT-0
disable-model-invocation: true
---

# Consensus Review Loop

Use the user's positive round limit, or `3` by default.

For each round:

1. Start one fresh, read-only subagent with `fork_turns: "none"` and `$review-agent`. Supply the exact scope, goal, acceptance criteria, base and check results. Ask it to inspect relevant code, tests, and call sites without editing or delegating.
   When compatibility is at stake, ask the reviewer to trace the consumer most likely to break, even if it only reads stored data or messages. Have them try a reachable counterexample and support any finding with expected and actual behavior from a read-only check or a concrete code path.
   Tell the reviewer to use `$karpathy-guidelines` and `$tidy` only as optional checklists. Keep `$review-agent` scope and format. Only confirmed regressions introduced by this change qualify as P0–P3 findings. Report material uncertainties as risks without triggering fixes or further review.
2. Wait for its conclusion without rushing a healthy reviewer. If you cannot obtain a conclusion, end the loop and report the incomplete round. Verify every P0-P3 finding yourself. Record rejected findings with the reason. Classify material disagreements as disputed.
3. For each material dispute, state the provisional disposition, disputed premise, and evidence to the original reviewer. Allow at most two exchange rounds; each response must maintain, revise, or withdraw the finding with evidence.
4. If the dispute remains, start one fresh, read-only tie-breaker with neutral context and both evidence positions. If the dispute remains unresolved, ask the user to adjudicate before accepting or rejecting the finding.
5. Apply accepted findings one at a time through the implementation owner when one exists, or fix them yourself, then rerun the relevant checks after each fix.
6. Repeat with another fresh reviewer only if a P0-P2 finding was accepted and rounds remain. Report the round limit as a residual risk only if it prevents that follow-up review, naming the fixes still awaiting review.

Summarize each round's findings, decisions, fixes, verification, unverified items, and risks.
