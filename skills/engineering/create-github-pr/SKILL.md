---
name: create-github-pr
description: Draft a GitHub PR from existing commits. Publish only on request.
disable-model-invocation: true
---

Identify the source and target repositories, branches and tip SHAs. Use the requested base, then the parent of a stacked PR, then the repository default.

Check contribution rules, the PR template, title conventions and AI policy. Include AI disclosure only when required. Keep private prompts, sessions and logs out of the PR.

Read the committed diff and log from the merge base. Flag uncommitted work intended for the PR. Keep existing history unless the user authorizes [rewriting unpublished commits](references/pr-polish.md).

Reuse applicable checks and run missing ones. Isolate the committed head if local changes could affect results. Record the tested SHA, commands, results and gaps. See [verification evidence](references/verification.md) for baseline comparisons and UI captures.

By default, return a local draft with the target range, title and body. Explain the problem, change and verification. Link related issues. Use closing keywords only for fully addressed issues intended to close on the default branch.

For requested publication, including draft PRs, verify the diff is nonempty, in scope and compliant with repository rules. Then follow [publication steps](references/publish.md).
