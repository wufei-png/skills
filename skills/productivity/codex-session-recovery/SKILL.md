---
name: codex-session-recovery
description: Find local Codex sessions and get commands to resume or fork them. Recover Desktop chats only on request.
disable-model-invocation: true
---

# Codex Session Recovery

## Safety

- Read local Codex transcripts and the session index only. Compressed rollouts (`.jsonl.zst`) need Python 3.14+ with `compression.zstd` or the `zstd` CLI. Report unreadable files as gaps in coverage.
- By default, exclude archives and subagents and limit excerpts to short prompt snippets.
- Never edit `$CODEX_HOME`, SQLite-backed state, rollout files, or provider or account metadata. Never copy or import JSONL into live Codex state.

## Find sessions

Resolve `<skill-directory>` from the loaded skill, which may live outside `$CODEX_HOME/skills`.

```bash
python3 "<skill-directory>/scripts/scan_codex_sessions.py" \
  --codex-home "${CODEX_HOME:-$HOME/.codex}" \
  --cwd "/path/to/project" \
  --format table
```

Filter by project, date, or query. See `--help` for optional fields and filters. Use JSON for downstream tools.

Give the resume or fork command and enough context to identify each match. Index-only results have unknown archive status. Scores rank matches within a search. If nothing matches, report the filters and suggest which to relax.

## Desktop visibility

For explicit [Desktop visibility](references/desktop.md) requests, resolve ambiguous matches with the user first.
