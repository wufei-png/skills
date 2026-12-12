---
name: codex-session-recovery
description: Find local Codex sessions and provide CLI resume or fork commands. Use Desktop recovery only on explicit request.
disable-model-invocation: true
---

# Codex Session Recovery

## Safety

- Read local Codex JSONL only.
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

Narrow by `--cwd`, `--since`, `--until`, `--timezone` or `--query`. See `--help` for opt-ins such as `--include-archived`, `--include-subagents`, `--show-prompts`, `--include-unknown-time` and `--show-paths` (index-referenced paths). Prefer JSON for downstream tools.

Use the thread ID and aliases from the index, rollout filename, and session metadata. Report the thread name, cwd, time, archive and subagent status, source path, recovery commands, and matching reasons. An index-only result has unknown archive status (`archived: null` in JSON). `match_score` ranks results within one search and may exceed 100. If nothing matches, state the filters and suggest relaxing one at a time.

## Desktop visibility

Use CLI recovery by default. Create or manage Desktop threads only for explicit visibility requests. When the requested session is unique or user-selected, follow [Desktop visibility](references/desktop.md). If the session is ambiguous, ask the user to choose.
