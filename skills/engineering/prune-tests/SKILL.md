---
name: prune-tests
description: Remove redundant tests and simplify setup while preserving critical regression coverage.
license: MIT
disable-model-invocation: true
---

# Prune Tests

Use the requested scope. By default, limit edits to tests affected by the current change.

Add tests only for essential regression coverage. **If a test is optional, do not add it. For a simple, clear change, do not add tests unless the project requires them.**

Before removing a test, identify which failures would escape detection. Preserve distinct checks for critical behavior and past regressions. Use focused experiments or mutation testing to resolve specific doubts. If uncertainty remains, keep the test.

Remove redundant cases and merge overlapping ones when failures remain easy to diagnose. Prefer the simplest setup that directly tests the changed behavior. Follow the project's existing test conventions and reuse its test infrastructure. Remove fixtures and helpers made obsolete by your edits.

Run the affected tests and briefly report what changed and what you verified.
