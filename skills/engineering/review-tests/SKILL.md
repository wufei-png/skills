---
name: review-tests
description: Review and fix confirmed test defects, add missing regression tests, and remove proven redundancy. Leave uncertain cases unchanged and honor explicit read-only requests.
disable-model-invocation: true
---

# Review Tests

Inspect the requested tests firsthand. Apply confirmed fixes by default. For an explicit read-only or report-only request, skip all edits and pruning. Do not commit, post comments, or delegate the review.

## Set the scope

1. Read applicable repository instructions and resolve the target. Default to the current project's test suite; honor a narrower path or subsystem when requested.
2. Inventory the scope structurally: locate test files, runners, configuration, fixtures, helpers, snapshots, and continuous-integration gates without deeply reading every test.
3. By default, map the full scope and deeply inspect the highest-risk or most suspicious surfaces. In `exhaustive` mode, deeply inspect every in-scope test. Never present a risk-first review as exhaustive.
4. Read enough relevant production code and readily available contracts, requirements, or regression evidence to understand what each deeply reviewed test should protect. Do not conduct open-ended history, issue, or incident searches.

Prioritize security, money, authorization, data integrity, destructive actions, public contracts, failure and recovery paths, complex domain rules, and high-change code. Treat mocks of the subject, shared expected-value helpers, snapshots, weak assertions, skips, retries, sleeps, shared state, and repeated scenarios as discovery signals, not automatic findings.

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

Coverage proves execution, not defect detection. Counts, pass rates, test-level ratios, assertion counts, and mock counts are never findings by themselves. Several assertions may jointly prove one behavior, and a slow integration test may uniquely protect a critical boundary.

## Confirm defects

Start with static inspection. Use focused checks to resolve concrete questions and establish the affected tests' baseline. Do not install dependencies or run destructive commands.

Report an issue only when:

- it materially weakens the reviewed evidence;
- it is discrete and actionable;
- a concrete missed defect, false-confidence path, unprotected behavior, or recurring maintenance cost can be demonstrated;
- the defect belongs to the test system rather than production code;
- the author would probably fix it.

For a missing test, identify the material branch or contract and check for existing protection through targeted search or, in `exhaustive` mode, complete in-scope inspection.

Do not report speculative risks, generic best practices, raw coverage gaps, intentional tradeoffs, style nits, or different but equally trustworthy test designs. Deduplicate findings with the same root cause.

## Apply fixes and verify

Edit only in-scope tests and their support files. Repair faulty assertions, mocks, and isolation problems. Add missing regression tests. Require independent evidence before updating snapshots or golden files.

Run the affected checks. If a valid test exposes a production bug, keep the failing test and report the discrepancy. Leave production code unchanged.

After the repaired tests pass, use the `$prune-tests` skill for suite-wide redundancy when available. For narrower reviews or when the skill is unavailable, consolidate proven duplicates within scope. Keep tests whose independent value is uncertain. Recheck affected tests after pruning.

## Write the result

Include fixed and open findings in severity order. Use one entry per issue.

`[P1] Imperative finding title — path/to/file.py:line`

Explain the missed failure and what you changed or why the issue remains open. Cite the narrowest useful test, fixture, configuration, or uncovered production location.

Base priority on the risk left unprotected, not the smell name:

- `P0`: catastrophic false assurance that universally blocks a safe release.
- `P1`: urgent loss of protection for critical behavior or another severe false-confidence path.
- `P2`: material test-suite defect that belongs in normal corrective work.
- `P3`: lower-impact defect whose concrete maintenance or confidence cost still justifies correction.

If you found no confirmed defects, begin with `No findings.` Summarize the overall assessment, review scope and depth, commands and results, and residual risks. Distinguish baseline failures, newly exposed bugs, and checks you could not run.
