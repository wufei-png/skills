---
name: address-pr-feedback
description: Address GitHub PR feedback, push fixes, reply to reviewers, and resolve settled threads.
disable-model-invocation: true
---

# Address PR Feedback

Use `$review-feedback` to assess outstanding feedback on the PR.

Fix problems introduced by the PR and any other issues that prevent it from meeting its goals. Decline **overly defensive or out-of-scope suggestions**. Ask the user only when a material decision remains unresolved.

Follow `$karpathy-guidelines` when implementing fixes. Verify the changes, then commit and push them. Update the PR description if it no longer matches the changes.

In each reply, cite the change that addressed the issue or explain why you declined the suggestion. Resolve each thread once every point is settled. Verify the remote result before retrying an uncertain action.
