---
name: codex-session-recovery
description: Find local Codex sessions and provide CLI resume or fork commands. Use Desktop recovery only on explicit request.
disable-model-invocation: true
---

# Codex Session Recovery

## Safety

- Read local Codex transcripts and the session index only. Compressed rollouts (`.jsonl.zst`) need Python 3.14+ with `compression.zstd` or the `zstd` CLI. Report unreadable files as gaps in coverage.
- Exclude archives and subagents unless requested. Show at most short prompt snippets unless the user requests more.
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

Report matching sessions with their names, IDs, locations, times, status, match reasons and recovery commands. Index-only results have unknown archive status. Scores rank matches within a search. If nothing matches, report the filters and suggest which to relax.

## Desktop visibility

Use CLI recovery by default. Create or manage Desktop threads only for explicit visibility requests. When the requested session is unique or user-selected, follow [Desktop visibility](references/desktop.md). If the session is ambiguous, ask the user to choose.
