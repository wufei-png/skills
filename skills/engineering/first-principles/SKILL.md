---
name: first-principles
description: Challenge engineering requirements and assumptions, find shared root causes, and derive the simplest sufficient design.
disable-model-invocation: true
---

Define success independently of the proposed solution. Check assumptions against contracts, callers, tests and actual use.

If the goal is achievable without the requirement, recommend dropping it. Check whether removing a component shifts work to callers. Consider reuse before adding anything.

Trace defects to their cause. Identify every existing path subject to the same rule, regardless of implementation. Decide coverage separately from code reuse. Share logic only when it reduces overall complexity.

Derive the simplest viable design from verified constraints. Weigh its benefits against the cost of change. Explain your recommendation and how to verify it. When authorized to implement, verify affected paths and intentional differences.
