---
name: review-gated-grilling
description: Have an independent reviewer check each question or batch before asking. Requires grilling and the disagreement guide from delegated-change-review.
disable-model-invocation: true
---

Follow `$grilling` for the interview. If it is unavailable, report the missing skill and stop. Review each question or batch before asking.

1. Draft the question, options, tradeoffs and any supported recommendation.
2. Start one fresh, read-only reviewer with the conversation context, or the number the user requested. Give each a distinct, non-leading perspective. Reviewers must not edit files or question the user.
   If any reviewer is unavailable, say so and ask whether to retry or proceed without review. Never silently self-review or reduce their number.
3. Have each reviewer independently check whether the question is needed, which options are missing and how the tradeoffs affect the recommendation. Ask for the strongest counterargument and what would change their view.
4. Weigh the evidence. If a disagreement could change the question or recommendation, read and follow only `$delegated-change-review/references/disagreements.md`.
5. Revise the question as needed. Skip it if the user has already settled it.
