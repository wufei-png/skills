---
name: review-tests
description: Fix confirmed test defects, fill regression gaps, and consolidate proven duplicates. Request a read-only review for findings without edits.
disable-model-invocation: true
---

# Review Tests

Inspect the requested paths or subsystem yourself. Default to the project's test suite. Never edit production code, commit, post comments or delegate the review.

## Choose independently

| Decision | Default | Explicit request |
| --- | --- | --- |
| Depth | Map the scope and inspect the highest risks in depth. | `exhaustive` inspects every in-scope test. |
| Edits | Repair confirmed defects in tests and their support files. | Read-only or findings-only skips all edits and pruning. |
| Cleanup after passing checks | Consolidate proven duplicates within reviewed behaviors. | Suite-wide pruning requires an explicit request, even after exhaustive review. |

## Check the evidence

Read project guidance. Locate the tests, runners, fixtures, helpers, snapshots and CI configuration. Prioritize public contracts, authorization, security, money, integrity, destructive actions, recovery and complex or frequently changed behavior.

For each behavior, identify a plausible failure and ask whether the test would catch it.

- Derive expectations independently from requirements, domain rules, observable outcomes or confirmed regressions. Trace production code to understand execution. Check for copied calculations, shared helpers or snapshots that reproduce the defect.
- Verify observable results, state and side effects. Look for mocked subjects, inaccurate substitutes and assertions coupled to private details that could break after a harmless refactor.
- Check boundaries, denial, concurrency, timeouts, retries and recovery. For a missing test, name the exposed branch and search for existing protection at the chosen depth.
- Check independence across test order, time, randomness and external availability. Before merging cases, identify the distinct failure each protects.

Start with static inspection. Use focused checks to settle uncertainties and establish the baseline. Do not install dependencies or run destructive commands. Report only actionable defects with a concrete missed failure, false assurance or recurring maintenance cost. Counts and coverage alone prove none of these. For read-only requests, go straight to the report.

## Repair when permitted

Correct assertions, mocks and isolation. Add missing regressions. Require independent evidence for snapshot or golden updates. Leave disputed cases unchanged, state what would resolve them and continue independent fixes.

Run affected checks. If a valid test exposes a production bug, keep the failure and report it separately. Defer cleanup until checks pass.

For explicitly requested suite-wide pruning, use `$prune-tests`. If unavailable, report the gap and keep the default scope. Preserve uncertain cases and rerun affected checks after cleanup.

## Report

Group fixed and open findings by root cause, highest risk first. Use `[P1] Imperative title — path:line`, explain what escaped, and state the fix or blocker.

- P0 — unsafe to release under any circumstances.
- P1 — severe false assurance or lost protection for critical behavior.
- P2 — material defect requiring ordinary corrective work.
- P3 — smaller, demonstrated maintenance or confidence cost.

With no confirmed defects, begin with `No findings.` Summarize trustworthiness, actual scope and depth, commands, results and residual risks. Distinguish baseline failures, newly exposed bugs and unrun checks.
