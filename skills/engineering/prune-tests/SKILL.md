---
name: prune-tests
description: Remove redundant tests and simplify shared setup while preserving coverage of critical behavior and regressions.
license: MIT
disable-model-invocation: true
---

# Prune Tests

Use the requested scope. By default, limit edits to tests affected by the current change.

Ask **what failure would go undetected** if a test were removed. Preserve distinct checks for critical behavior and past regressions. Use focused experiments or mutation testing to resolve specific doubts. If uncertainty remains, keep the test.

Remove redundant cases, combine overlapping scenarios where the failures remain easy to diagnose, and reuse existing test infrastructure. Remove fixtures and helpers made obsolete by these edits.

Run the affected tests and briefly report what changed and what you verified.
