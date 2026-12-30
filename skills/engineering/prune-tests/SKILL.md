---
name: prune-tests
description: Remove redundant tests and simplify setup while preserving critical regression coverage.
license: MIT
disable-model-invocation: true
---

# Prune Tests

Use the requested scope. By default, limit edits to tests affected by the current change.

Before removing a test, identify which failures would escape detection. Preserve distinct checks for critical behavior and past regressions. Use focused experiments or mutation testing to resolve specific doubts. If uncertainty remains, keep the test.

Remove redundant cases and merge overlapping ones when failures remain easy to diagnose. Reuse existing test infrastructure and remove fixtures and helpers made obsolete by your edits.

Run the affected tests and briefly report what changed and what you verified.
