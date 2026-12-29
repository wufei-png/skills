---
name: review-gated-grilling
description: Have a fresh, read-only reviewer check each question or batch before asking. Requires grilling.
disable-model-invocation: true
---

Follow `$grilling` for the interview. If it is unavailable, report the missing skill and stop. Before showing each candidate question or batch:

1. Draft its options, tradeoffs, and any supported recommendation.
2. Start one fresh, read-only subagent with the conversation context, or the positive number the user requested. Give multiple reviewers distinct, non-leading perspectives. They must not edit or question the user.
3. Have each independently challenge the question's necessity, option completeness, tradeoffs, and recommendation using evidence, the strongest countercase, and what would change the conclusion.
4. Synthesize evidence rather than votes. Allow one focused exchange for material disagreement, then omit, revise, or ask the question. Disclose only unresolved disagreement relevant to the user's choice.

If the requested reviewers are unavailable, disclose that and ask whether to retry or continue without the gate. Never silently self-review or reduce their number.
