# Verification evidence

Choose evidence that tests the behavior you describe.

| Change | Evidence |
| --- | --- |
| Bug fix | Same reproduction on the baseline and candidate, with the observed result for each |
| Performance or cost | Comparable measurements with the same workload and environment |
| CLI or build | Captured output from the relevant command |
| API or integration | A supported caller or focused check at the affected boundary |
| Visible UI | Comparable before and after captures or a short recording for motion |

For hosted checks, identify the tested SHA and the target revision used for a test merge when available.

## Attribute failures to a baseline

Compare against the recorded merge base, or the target commit used in a failed test merge. Use an isolated checkout with comparable commands, inputs, and environment. Use each revision's declared dependencies and account for intentional setup changes.

- Call a failure pre-existing only when the same check fails the same way on that baseline in a comparable run or equivalent CI record. Report any change in behavior or severity as well.
- Call it a regression when the evidence ties the new failure to the candidate. Investigate a different baseline failure separately.
- If attribution is unresolved, state what limits the comparison, including intermittent or environment failures when relevant.

Record the baseline SHA and evidence alongside the candidate result. Keep unrelated repairs outside the PR.

## Capture and attach UI evidence

Use the project's existing capture or test tooling and choose representative affected states. Use the baseline and candidate revisions, or identify the deployed revision when comparing with live behavior. Match the data, viewport, theme, locale, and readiness condition. Use demo or sanitized data, inspect every capture, and label states added or removed by the change.

Keep PR-only captures in a task-specific temporary directory. Use a supported upload path such as `gh pr create --attach` where the installed CLI and repository permissions support it. Match each local path in the body to its attachment argument. Verify every attachment in the published PR, including after a partial upload. If upload is unavailable, return the local files for handoff and report any evidence required for review.
