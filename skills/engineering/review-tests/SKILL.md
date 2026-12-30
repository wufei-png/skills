---
name: review-tests
description: Review and fix test defects. Add coverage only for critical gaps or demonstrated regressions.
disable-model-invocation: true
---

Review the specified tests yourself, defaulting to those affected by the task. For an exhaustive review, inspect every test in scope.

Derive expected behavior independently of the implementation. Identify failures the tests would miss and false failures caused by mocks, shared logic, snapshots or test order. Run focused checks without installing dependencies.

For read-only reviews, stop at findings. Otherwise fix confirmed defects in tests and their support files. Leave fixes in the working tree. Add a test only for an uncovered critical behavior or demonstrated regression. Require independent evidence for snapshot changes. Leave disputed cases unchanged.

Rerun affected checks. If a valid test exposes a production bug, keep the failing test and report the bug separately.

Report fixes and open findings by impact, with locations, missed failures and verification gaps.
