---
name: review-gated-grilling
description: Have an independent reviewer check each design question before asking the user.
disable-model-invocation: true
---

Follow $grilling. If unavailable, report the gap and stop.

Before each question or batch, give one fresh, read-only reviewer the conversation context, draft questions, options and any recommendation. Honor a requested reviewer count and assign complementary perspectives.

Ask which questions are necessary, what options are missing and what counterargument could change the recommendation. Resolve material disagreements using $delegated-change-review/references/disagreements.md. Revise or drop questions accordingly.

If a reviewer is unavailable, ask whether to retry or proceed without review.
