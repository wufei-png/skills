---
name: review-tests
description: Fix confirmed test defects, fill regression gaps, and consolidate proven duplicates. Request a read-only review for findings without edits.
disable-model-invocation: true
---

# Review Tests

Inspect the tests yourself and fix confirmed defects by default. For read-only or report-only requests, skip all edits and pruning. Do not commit, post comments, or delegate the review.

## Set the scope

1. Read project instructions. Review the requested paths or subsystem, defaulting to the project's test suite.
2. Locate test files, runners, configuration, fixtures, helpers, snapshots, and CI checks within scope.
3. By default, inspect the highest-risk areas in depth. In `exhaustive` mode, inspect every in-scope test. Report the actual depth of review.
4. Trace the relevant production paths. Limit historical research to evidence needed to resolve a specific test contract.

Prioritize public contracts, security, money, authorization, data integrity, destructive actions, recovery, complex rules and frequently changed code. Investigate mocked subjects, shared expectation helpers, snapshots, weak assertions, skips, retries, sleeps, shared state and repeated scenarios before judging them.

## Establish the test basis

Judge expected behavior from available explicit requirements, public contracts, domain invariants, user-visible outcomes, and confirmed regression evidence. Use production code to trace behavior, not as the default oracle for correctness.

When the contract or the right fix is unclear, leave that case unchanged, explain what evidence would resolve it, and continue with independent fixes.

## Challenge the evidence

For each deeply reviewed behavior, ask:

- What plausible production defect should this test catch, and would the current oracle fail for it?
- Is the expected value independent of the implementation, or does it repeat the same calculation, constants, branches, helper, generated output, or snapshot?
- Does the test prove the important observable outcome, including state preservation and side effects, rather than mere execution or mock wiring?
- Would it survive a behavior-preserving refactor, or is it coupled to private state, internal calls, incidental ordering, layout, or text?
- Do mocks, fakes, fixtures, and emulators preserve the real boundary contract and every field or side effect the behavior depends on?
- Does each neighboring test protect a distinct scenario or failure mode rather than repeat existing evidence?
- Are material negative, boundary, authorization, concurrency, timeout, retry, and recovery paths protected?
- Can tests run independently and deterministically without leaked state, uncontrolled time or randomness, fixed sleeps, or external availability assumptions?

Coverage, pass rates, ratios and counts alone do not demonstrate a defect. Several assertions can jointly prove one behavior. A slow integration test may be the only protection for a critical boundary.

## Confirm defects

Start with static inspection. Use focused checks to resolve concrete questions and establish the affected tests' baseline. Do not install dependencies or run destructive commands.

Report discrete, actionable defects in the test system that materially weaken the evidence and that the author would likely fix. Demonstrate a missed defect, false confidence, unprotected behavior or recurring maintenance cost. Separate production defects from test findings.

For a missing test, identify the material branch or contract and check for existing protection through targeted search or, in `exhaustive` mode, complete in-scope inspection.

Group by root cause. Omit speculation, style preferences, intentional tradeoffs and equally trustworthy alternatives.

## Apply fixes and verify

Edit only in-scope tests and their support files. Repair faulty assertions, mocks, and isolation problems. Add missing regression tests. Require independent evidence before updating snapshots or golden files.

Run the affected checks. If a valid test exposes a production bug, keep the failing test and report the discrepancy. Leave production code unchanged.

After the affected tests pass, choose one cleanup scope.

- By default, consolidate only proven duplicates in the behaviors reviewed. This also applies to an exhaustive review.
- Use `$prune-tests` only on an explicit request for suite-wide pruning. If unavailable, report the gap and keep the default scope.

Preserve tests whose independent value is uncertain. Rerun affected checks after cleanup.

## Write the result

Include fixed and open findings in severity order. Use one entry per issue.

`[P1] Imperative finding title — path/to/file.py:line`

Explain the missed failure and what you changed or why the issue remains open. Cite the narrowest useful test, fixture, configuration, or uncovered production location.

Base priority on the risk left unprotected, not the smell name:

- `P0`: catastrophic false assurance that universally blocks a safe release.
- `P1`: urgent loss of protection for critical behavior or another severe false-confidence path.
- `P2`: material test-suite defect that belongs in normal corrective work.
- `P3`: lower-impact defect whose concrete maintenance or confidence cost still justifies correction.

If no defects were confirmed, begin with `No findings.` In all cases summarize the assessment, scope, depth, commands, results and residual risks. Distinguish baseline failures, newly exposed bugs and checks you could not run.
