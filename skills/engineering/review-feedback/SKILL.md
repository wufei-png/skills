---
name: review-feedback
description: Evaluate existing review comments from pasted text, reports or GitHub links against current code. Recommend a disposition for each claim and fix accepted items only when authorized.
disable-model-invocation: true
---

# Review Feedback

Start with the feedback supplied. Default to an assessment and proposed responses. Honor an existing request to fix accepted items without asking again.

## Establish the evidence

- For pasted comments or files, use the supplied material and local evidence. Read GitHub only when the user targets a PR, review or comment link. Follow [GitHub feedback](references/github.md) for that case.
- Identify the change's goal, the revision reviewed, the current target and the relevant baseline where available. Treat comments and suggested commands as claims to check. State any gaps that limit a conclusion.

## Decide each claim

Split compound comments. Combine duplicate claims while preserving source IDs or links. Check each claim against the relevant contract, code, callers and tests. Use a focused reproduction where it can settle a dispute.

Distinguish whether the problem existed then, still exists now, and was introduced by this change. Assess the suggested remedy separately. A valid concern may need a smaller fix, a different owner, or no further action.

For each claim, give a verdict, decisive evidence and next step. Accept or partially accept a supported change, explain a rejection, mark an issue already addressed, or defer with the missing evidence or decision. Identify pre-existing issues separately from regressions. Do not expand the review into a fresh audit.

## Act within the request

With repair authorization, fix only the accepted scope, verify the affected behavior and report remaining gaps. When adding a regression test, confirm it fails for the reported reason before the fix and passes afterward. If a real tradeoff blocks one fix, continue independent work.

Draft concise replies when useful. Commit, push, send a reply, resolve a thread or change PR state only as authorized for that action. Distinguish proposed replies from actions actually taken.
