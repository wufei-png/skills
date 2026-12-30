---
name: discover-upstream-contributions
description: Investigate a repository and rank upstream contributions by evidence of user need and project fit.
disable-model-invocation: true
---

Start from the tip of the upstream default branch unless directed otherwise. Use $grounded-contributions to assess each candidate. Compare recent accepted and declined external PRs for signs of maintainer interest.

Explore both defects and useful new features. Look for requests in issues and discussions, accepted plans and unmet needs. Favor everyday workflows over extreme inputs and speculative safeguards. Trace promising leads through code, tests and integrations. For a comprehensive search, inspect the main workflows independently of reported issues and reconcile the open issue count across all pages.

Merge duplicate leads. Exclude resolved, claimed or equivalent work in progress. Note coordination needed for partial overlaps. Run focused experiments when they could change the recommendation.

Keep all strong candidates unless the user sets a limit. Rank by impact, necessity and urgency. Break ties by evidence, scope, ease of verification and precedent for similar contributions.

Return a Markdown shortlist with the repository, target branch and SHA, date, coverage and gaps. For each candidate, give the user scenario, linked evidence and limits, proposed scope, acceptance checks and recommendation. An empty shortlist is valid.
