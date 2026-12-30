# Verification evidence

## Attribute failures to a baseline

Compare the candidate with its merge base or the target revision used for a CI test merge. Record both SHAs. Match inputs, commands and environment while respecting each revision's declared dependencies.

Call a failure pre-existing only if it occurs the same way on the baseline or in an equivalent CI run. Report changes in severity or behavior. If failures differ or are intermittent, explain what remains uncertain.

## Capture and attach UI evidence

Capture matching states before and after the change using sanitized data. Match viewport, theme, locale and readiness. Label added or removed states. Use a short recording when timing matters.

Keep PR-only captures outside the checkout. Inspect each file and verify that every attachment renders in the published PR. If uploads fail or are unavailable, provide the missing files locally and identify the gap.
