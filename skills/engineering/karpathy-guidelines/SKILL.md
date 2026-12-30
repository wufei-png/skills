---
name: karpathy-guidelines
description: Keep code changes focused, state assumptions, and define how to verify the result.
license: MIT
disable-model-invocation: true
---

Check assumptions and state those that affect the solution. Ask only when an unresolved choice would change the implementation.

Choose the simplest solution that meets the request. Keep features within scope. Add abstractions or safeguards only for concrete needs.

Match local conventions. Limit cleanup to code your changes made obsolete.

Define observable success criteria and verify the result. Reproduce bugs before fixing them when practical.
