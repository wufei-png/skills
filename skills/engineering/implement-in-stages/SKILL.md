---
name: implement-in-stages
description: Implement a change in dependency order, verifying and committing each stage locally.
disable-model-invocation: true
---

Follow $first-principles and $karpathy-guidelines when available.

Plan independently verifiable stages in dependency order within the user's stage limit. State each outcome and its checks. Prove uncertain integrations early.

For each stage, implement and verify one outcome that leaves the repository usable. Isolate and inspect the staged diff, preserving unrelated changes and their staging state.

Run any pre-commit review the caller requires. After fixes, restage, inspect and rerun checks. Commit locally once checks pass and required reviews are complete or explicitly waived by the user.

Verify the full change and run any required final review. Commit resulting fixes after checks pass. Report commits, checks and remaining risks.
