# Explorer ledger

Use the ledger to recover a run, enforce its grant, and avoid duplicate submissions. Do not treat it as a song archive.

## Resolve the directory

Apply this order exactly:

1. A path explicitly supplied by the user.
2. The nearest existing `.suno-explorer/` found by walking from the working directory toward the filesystem root.
3. `.suno-explorer/` under the only workspace root in scope.

A user-supplied path authorizes creation there. If `requires_confirmation` is true, show the proposed workspace path and ask before creating it. If resolution returns `unresolved`, ask for a path or offer a session-only ledger. Do not create a directory in an arbitrary current working directory and do not edit `.gitignore`.

Use the bundled helper for deterministic resolution:

```bash
python3 <skill-directory>/scripts/ledger.py resolve \
  --start "$PWD" \
  --workspace-root /path/to/workspace
```

Add `--user-path /chosen/path` when supplied. Repeat `--workspace-root` for every root actually in scope; the helper will refuse to choose among multiple roots.

Initialize the run:

```bash
python3 <skill-directory>/scripts/ledger.py init \
  --ledger-dir /resolved/.suno-explorer \
  --session-id 20260914-example \
  --create-limit 3 \
  --confirm-create
```

Pass `--confirm-create` for a new directory the user specified or approved. Omit it for an existing directory. Use `--credit-limit` only when the user supplied one.
When the user explicitly grants unlimited Creates, pass `--create-limit unlimited`; the ledger stores `grant.create_limit` as `null` and applies no Create ceiling.

## Record minimum recovery state

Track the grant, cumulative spend, hypotheses, listening decisions and next action here. Reuse this ledger for `$suno-create` only if it also preserves each attempt's time, account, request fingerprint, route, idempotency key, status, candidate IDs and debit. Otherwise link the separate Create record and count its charge once. Aggregate totals alone cannot resolve an interrupted submission.

Do not store credentials, cookies, tokens, full lyrics, full style prompts, account balances, or audio data. Keep full creative packages in a user-authorized artifact location and reference them by path and hash when needed.

Append a compact event and update totals atomically:

```bash
python3 <skill-directory>/scripts/ledger.py record \
  --file /resolved/.suno-explorer/runs/20260914-example.json \
  --event-json '{"kind":"submission","summary":"identity A probe confirmed","candidate_ids":["id-1","id-2"]}' \
  --creates-spent 1 \
  --phase listen \
  --next-action "audition identity A candidates"
```

Use one writer per ledger. Pass non-decreasing cumulative totals and validate the ledger before resuming. Version 1 stores `grant.credit_limit` and `spent.credits` explicitly. A null limit means the user supplied no credit cap. Null spend means the cost is unknown. Under a credit cap, reconcile previous attempts with their receipts before authorizing further spend.

```bash
python3 <skill-directory>/scripts/ledger.py validate \
  --file /resolved/.suno-explorer/runs/20260914-example.json
```

Use the `--decision` values in [the exploration workflow](../SKILL.md). Omit the flag to keep the current decision.
