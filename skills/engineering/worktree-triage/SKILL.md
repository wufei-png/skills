---
name: worktree-triage
description: Trace unexplained Git changes and recommend what to commit, fix, discard, or keep.
disable-model-invocation: true
---

# Worktree Triage

Use the code, commit history, and relevant session notes to infer the intent behind each change. Check what still serves a purpose, what has been superseded, and what remains unfinished.

Group changes by intent and explain which to commit as is, fix before committing, discard, or leave in place.

When asked to organize the working tree, act on clear decisions and use `$commit-by-intent` for commits. Discard uncommitted work only with explicit permission.
