---
name: codex-session-recovery
description: Find local Codex sessions read-only and provide CLI recovery commands. Use for missing history, prior thread lookup, resume or fork help, and explicitly requested Desktop visibility.
disable-model-invocation: true
---

# Codex Session Recovery

Recover access to local Codex history without mutating live state by default.

## Safety

- Read local Codex JSONL only.
- Exclude archived and subagent sessions unless requested. Show only short prompt snippets unless the user requests more.
- Never edit `$CODEX_HOME`, SQLite-backed state, rollout files, or provider or account metadata. Never copy or import JSONL into live Codex state.

## Find sessions

Use the bundled scanner. Resolve `<skill-directory>` from this loaded skill's location; do not assume it is installed under `$CODEX_HOME/skills`.

```bash
python3 "<skill-directory>/scripts/scan_codex_sessions.py" \
  --codex-home "${CODEX_HOME:-$HOME/.codex}" \
  --cwd "/path/to/project" \
  --format table
```

Use `--help` for all options. The main filters are `--cwd`, `--since`, `--until`, `--timezone`, and `--query`; archived sessions, subagents, prompt snippets, unknown-time records under date filters, and index-referenced paths require explicit flags (`--include-archived`, `--include-subagents`, `--show-prompts`, `--include-unknown-time`, and `--show-paths`). Prefer JSON when another tool consumes the result.

Use the thread ID and aliases from the index, rollout filename, and session metadata. Report the thread name, cwd, time, archive and subagent status, source path, recovery commands, and matching reasons. An index-only result has unknown archive status (`archived: null` in JSON). `match_score` ranks results within one search and may exceed 100. If nothing matches, state the filters and suggest relaxing one at a time.

## Desktop visibility

Use CLI recovery by default. Create or manage Desktop threads only for explicit visibility requests. When the requested session is unique or user-selected, follow [Desktop visibility](references/desktop.md). If the session is ambiguous, ask the user to choose.
