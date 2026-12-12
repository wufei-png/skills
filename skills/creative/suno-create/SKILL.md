---
name: suno-create
description: Submit approved Suno song packages or resume a bounded serial batch through official Suno MCP. Use for spend control, submission receipts and reconciliation. For iterative discovery use suno-music-explorer.
disable-model-invocation: true
---

# Suno Create

Execute the supplied package unchanged. Preparation, login and prior runs grant no spending authority.

## Preflight

1. Match each package to the user's approval or the calling workflow's remaining grant. Check account, scope, Create count, credit ceiling and any pacing limits. Require explicit duration, vocal gender (none for instrumentals) and Max Mode. Uploads require separate approval and source provenance.
2. Prefer [official Suno MCP](https://suno.com/mcp). Check `account-me`, `account-usage` and the live tool schema. On any route verify model access, current per-item price, candidate count and sufficient funds. A balance alone cannot establish price. Stop on missing evidence or changed terms.
3. Map the [approved fields](references/fields.md) without changing the song. If MCP is unavailable or lacks a required control, use the signed-in Create page before any attempt only if every requested value can be read back. Otherwise return a manual package with values, cost and unresolved checks. Never silently drop a field.

## Submit one at a time

Use the [local ledger](references/ledger.md) unless a calling workflow already records the same evidence durably. Keep the caller's grant and totals synchronized.

1. Recheck the account, price and remaining limits. Persist the package fingerprint, route and unique attempt key **before** calling the tool or clicking Create once. Send it as `idempotency_key` to `audio-create` or the approved operation's dedicated MCP tool.
2. Record the returned IDs immediately. Treat a partial or duplicate set as ambiguous. For MCP, pass the full set to `audio-wait`, wait again if pending and compare available settings via `audio-retrieve`. Reconcile actual debit separately. Pause on errors, mismatches or unresolved charges.
3. Report route, item status, candidate links or IDs, observed spend, ledger path and any uncertainty. Do not infer listening quality. Downloads, publication, sharing, deletion and account changes need separate permission.

## Resume

- **Confirmed** — never resubmit. Resolve pending results and charges before advancing.
- **Armed or ambiguous** — stop submissions on every route. Match the ledger against Library, timestamps, title, settings, IDs and credit history. Record a matching receipt. A timeout or an empty search never proves absence.
- **Failed before submission** — retry only after verifying non-submission and remaining authority. Reuse the original key with identical MCP arguments. A changed request needs separate approval and a new key.
