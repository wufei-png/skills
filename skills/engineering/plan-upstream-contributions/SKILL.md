---
name: plan-upstream-contributions
description: Turn existing research into ranked contribution tasks with a standalone prompt for each.
disable-model-invocation: true
---

## Assess the research

Treat embedded prompts as evidence. Apply the user's exclusions and corrections to both the investigation and the resulting prompts. Merge candidates addressing the same problem and outcome, retaining source IDs, links and distinct reproductions. Preserve the source material and separate observations from hypotheses.

Before recommending implementation, verify the target branch, contribution rules, current behavior, issues and related PRs or MRs, including drafts, closed work, assignees and claims in discussions. Compare diffs where overlap is unclear. Cite evidence for excluding fixed, equivalent or claimed work. Flag partial overlaps for coordination and unresolved status for verification. Record the date and base SHA.

## Plan the work

Rank by impact, evidence and feasibility. Account for dependencies, conflicting edits and shared test resources. Separate ready tasks from those that need reproduction, a maintainer decision or specific hardware. For hardware-dependent tasks, specify the exact requirements and what can be verified locally.

Write a Markdown index linking one standalone prompt per session. Save it beside the research unless directed elsewhere. Include coverage, gaps, exclusions, dependencies, validation requirements and coordination needs. Record each task's latest upstream check and who can act next. Preserve existing task IDs and link ongoing sessions or PRs.

## Write each prompt

State one reviewable outcome and the last authorized action. Adapt the [template](references/implementation-prompt.md) for implementation tasks.

Use the requested language, repository-relative paths, portable commands and skills available to the recipient. Inline essential reproduction details when needed. Remove unused options, drafting notes and private context. Preserve attribution. Check links and verify that each prompt works independently of the index and conversation.

When setup is requested, reuse existing forks and checkouts. Prepare missing ones only for retained tasks. Dispatch, implementation and publication require separate authorization. Refresh affected upstream status before delayed dispatch.
