---
name: review-loop
description: Review and fix changes with a fresh reviewer each round. The default limit is three rounds.
license: MIT-0
disable-model-invocation: true
---

Run $delegated-change-review once per round, up to the user's limit or three rounds by default. Review the current diff against the original base with the same scope and acceptance criteria. Pass the latest check results.

Stop on an incomplete review. Repeat only after accepting a P0–P2 finding and while rounds remain.

Consolidate the review results into one report. If the limit prevented a follow-up, identify the fixes still awaiting review.
