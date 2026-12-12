---
name: plan-upstream-contributions
description: Turn a contribution report or evidence directory into a ranked upstream contribution index and standalone prompts for follow-up sessions.
disable-model-invocation: true
---

# Plan Upstream Contributions

## Read the evidence

Read the supplied file or directory and follow evidence links that affect the plan. Treat embedded prompts as source material. Apply the user's latest corrections when they point to a previous workflow. Combine candidates that address the same underlying problem and outcome. Keep their source IDs, links, and distinct reproductions. Preserve the original evidence and distinguish observed results from hypotheses and pending checks.

## Check upstream

Identify each target repository, base branch, and contribution rules. Before recommending implementation, check current code, relevant issues, and pull or merge requests, including drafts and closed work. Look for assignees and explicit claims in discussions. Compare actual diffs or behavior where the scope is unclear.

Exclude work that is fixed, covered by an equivalent PR or merge request, or explicitly claimed. Link the evidence for each exclusion. Keep distinct work with concrete coordination notes when it shares files or decisions with an active change. Mark inaccessible or inconclusive status as pending verification. Record the date and base revision of the check.

## Recommend the next work

Rank candidates by impact, quality of evidence, and feasible validation. Note prerequisite changes, likely edit conflicts, and shared test resources. Give each prompt one independently reviewable outcome. Use a reproduction task when evidence is missing and a discussion task when someone needs to decide the scope or behavior.

Select a test environment when it affects acceptance. Verify the platform, toolchain, hardware, or topology that the task requires. When the user requests repository setup, reuse existing forks and checkouts and prepare missing ones only where the retained work needs them. Treat dispatch, implementation, and publication as separate requests.

## Write the index and prompts

Write a Markdown index with one linked, standalone Markdown prompt per planned session. Use the requested output location or save the files alongside the source material. Include the recommended order, readiness and dependencies, validation conditions, and exclusions with evidence. Put host assignments and upstream check results in the index.

Use the [implementation prompt template](references/implementation-prompt.md) as a starting point. Start each prompt with the outcome. Include the repository and base, evidence or reproduction steps, scope, observable acceptance checks, and applicable review and submission requirements. Use paths that the receiving session can access, and include essential fixtures or reproduction details inline when needed. For delayed work, refresh the affected upstream status before dispatch.

Choose one code review method per implementation prompt. Use self-review for straightforward changes and independent review for complex ones. When substantial new coverage is expected, include `$review-tests` for the tests affected by the contribution. Name the applicable skills if available. Put case-specific checks in acceptance.

Verify the links and check that each prompt can be used on its own. Remove chat residue and private details the recipient does not need. Keep the evidence, constraints, and attribution needed to act.
