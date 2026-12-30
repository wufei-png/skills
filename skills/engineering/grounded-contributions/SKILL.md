---
name: grounded-contributions
description: Assess whether an upstream contribution meets a user need, fits the project, and justifies its maintenance cost.
disable-model-invocation: true
---

Identify who encounters the problem and why it matters. Look for real usage, a broken contract or a comparable project solving the same need. A synthetic reproduction can establish a defect without establishing its importance.

Check current upstream behavior, contribution rules and maintainer decisions. Determine which project owns the problem. Check for overlapping work and explicit claims.

Compare the smallest viable change with leaving things alone. Weigh user benefit against complexity, performance, compatibility and maintenance. Seek maintainer agreement for new public APIs, configuration or major design changes.

Reproduce defects where possible. Support performance claims with repeatable measurements. Keep lasting tests and documentation to essential behavior, regressions and user guidance.

Recommend one outcome with evidence and a next step.

- Proceed when the benefit justifies the cost.
- Discuss first when scope, design or coordination needs agreement.
- Defer when key evidence is missing.
- Drop speculative, misdirected or duplicate work.

Revisit the decision if implementation or review uncovers new evidence.
