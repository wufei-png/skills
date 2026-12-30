---
name: improve-code-comments
description: Audit comments, docstrings, and TODOs. Make comment-only edits on request.
disable-model-invocation: true
---

Audit by default. Limit requested edits to comments and docstrings in scope. For task cleanup, use the files changed for that task.

Check comments against callers, tests and contracts. Keep public API guidance complete. Explain non-obvious intent, constraints and removal conditions where the decision lives. Match the project's language and style.

Correct stale guidance. Remove restatements, abandoned code and speculation. Strip prompt and review history while keeping the rationale. Keep TODOs that identify a concrete action and a reason to defer it. If a name, type or test would express the idea better, recommend that change and keep the explanation until then.

Preserve license notices, tool directives, doctests, generated markers and safety warnings.

For audits, cite the location, consequence and proposed change. After editing, verify the diff is comment-only and run the relevant checks.
