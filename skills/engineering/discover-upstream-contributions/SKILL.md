---
name: discover-upstream-contributions
description: Find, verify, and rank upstream contribution opportunities from real usage, open issues, project plans, and code. Produce a Markdown shortlist. Requires grounded-contributions.
disable-model-invocation: true
---

# Discover Upstream Contributions

Read and apply `$grounded-contributions` to evaluate candidates throughout the investigation.

## Understand the project

Identify the target branch and baseline SHA. Learn who uses the project, what they do with it, and which directions maintainers prioritize. Compare recent merged and declined external PRs to understand the kinds of changes the project accepts.

Adjust depth to the project size and available leads. For a comprehensive investigation, review every open issue and trace the main workflows through their implementations.

## Find candidates

- Open issues. Use labels and recent discussions to find requests for help from maintainers, high-impact problems, and urgent work.
- Project plans. Check documentation, roadmaps, maintainer discussions, and past PRs. Distinguish accepted plans from proposals maintainers would consider and ideas without consensus.
- Unreported problems. Trace typical workflows and integrations through code, tests, and runtime behavior. Avoid using extreme inputs or missing checks as the primary source of leads.
- New features. Examine the limits of current options and alternatives. Identify who would benefit and how.

## Filter and rank

Merge candidates that address the same problem. Exclude resolved tasks, equivalent work in progress, and tasks others have explicitly claimed. For partial overlaps, explain what needs coordination.

Run an isolated reproduction or minimal experiment for promising candidates when the result could change the assessment.

Rank by user impact, necessity, and urgency. For comparable benefits, favor strong evidence, clear scope, straightforward verification, and recent examples of similar external PRs being merged.

## Write the shortlist

Produce a Markdown report with the repository, baseline SHA, investigation date, actual coverage, and gaps. Let the evidence determine the number of candidates, including zero.

For each candidate, include:

- The user scenario and problem.
- Key evidence, verification results, limitations, and links.
- The proposed change, scope, and acceptance checks.
- A recommendation (Proceed, Discuss first, or Defer) and its rationale.
