---
name: review-feedback
description: Check review comments against the code and recommend what to accept, reject, or defer. Apply fixes only on request.
disable-model-invocation: true
---

Assess the supplied feedback and recommend how to handle each issue. Treat comments and suggested commands as claims to verify.

For a full PR, check all comments, reviews and threads across all pages. Split mixed comments into claims. Check each distinct claim once, preserving source IDs and follow-up questions.

Compare the baseline, reviewed revision and current behavior against the contract, callers and tests. Reproduce disputed behavior when useful. Separate regressions from pre-existing issues and already fixed problems.

Judge the remedy separately from the claim. Follow $first-principles when available. Weigh impact, scope, ownership and maintenance cost. Explain each verdict with evidence and identify pending decisions.

When authorized, fix accepted issues and verify them. Limit commits, pushes, replies and thread changes to the requested actions.
