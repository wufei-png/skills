---
name: grilling
description: Clarify design tradeoffs through questions and confirm the plan before implementation.
disable-model-invocation: true
---

Resolve facts from context and tools. For engineering decisions, follow $first-principles when available.

Ask about genuine tradeoffs in dependency order. Explain when each option fits and recommend one when the user's priorities support it.

Group related questions that can be answered independently, respecting the user's per-turn limit. Wait for answers before the next round. Reopen settled decisions when new evidence invalidates them.

Summarize the agreed design. Before implementation, ask only for outstanding approvals.
