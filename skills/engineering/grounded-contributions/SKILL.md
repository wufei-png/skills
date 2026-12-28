---
name: grounded-contributions
description: Assess whether an idea, issue, proposal, or PR is worth contributing upstream. Guide implementation and review based on user impact, project fit, and maintenance cost.
disable-model-invocation: true
---

# Grounded Contributions

## Establish the need

Identify who encounters the problem and under what conditions. Look for at least one source of evidence:

- A concrete need from users, downstream projects, or integrations.
- A discrepancy with a specification, public contract, or compatibility requirement.
- A practice proven in comparable projects that solves a specific problem here.

Favor needs maintainers have endorsed. An existing issue is optional when the evidence is strong.

Distinguish observed failures, plausible exceptions on supported paths, and purely synthetic edge cases. A synthetic reproduction can demonstrate a defect but cannot establish its practical importance on its own.

## Check upstream

Read the contribution guidelines, relevant implementation, tests, and past maintainer decisions. Check whether the problem persists on the current target branch.

Distinguish defects from intended behavior and unsupported usage. Determine whether the fix belongs in this project, a dependency, or the caller.

Check related issues, PRs, and explicit claims. Distinguish duplicate work from partial overlap that calls for coordination.

## Assess the design

Compare the proposed change with leaving the behavior as is. Weigh user benefit against complexity, runtime overhead, compatibility risk, and ongoing maintenance.

Reuse existing project patterns and choose the smallest complete solution. Require a concrete benefit for new defensive checks, fallbacks, hot-path copies, or extra state. Keep each contribution focused on one outcome and leave unrelated refactoring separate.

Confirm maintainer support before introducing public APIs, configuration options, protocol extensions, or major design changes.

## Scope tests and documentation

Assess what the change requires. Add tests or documentation **only when needed**, and keep edits to existing material focused on those needs.

Fill gaps in coverage only for critical behavior and real regressions. Reuse existing test infrastructure. Distinguish one-off checks from tests worth keeping.

Document only what readers need to understand or use the change. Follow the project's structure, terminology, and style. Write naturally, directly, and concisely.

## Verify the behavior

Reproduce the original problem where feasible. Check the affected paths for regressions. Support performance claims with repeatable measurements and describe the conditions and limits.

Separate observed results from inferences and open questions.

## Decide

- Proceed when the evidence supports the need, the design fits the project, and the benefit justifies the cost.
- Discuss first when a worthwhile change needs agreement on design, scope, compatibility, or coordination.
- Defer when evidence of practical value, reachability, or a key verification result is missing.
- Drop speculative or duplicate work, fixes aimed at the wrong project, and changes whose costs outweigh their benefits.

For a standalone assessment, give the decision, key evidence, and next step. When reviewing a change, identify what to keep, revise, or remove. During implementation, revisit the decision when new evidence could change it.
