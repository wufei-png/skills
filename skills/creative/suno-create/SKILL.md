---
name: suno-create
description: Submit approved Suno songs or resume a bounded serial batch through official Suno MCP. Use suno-music-explorer for iterative discovery.
disable-model-invocation: true
---

# Suno Create

## Preflight

1. Match each song to the user's or caller's authorization, including count, credits and pacing. Create approval covers generation only. Uploads require separate permission and provenance.
2. Prefer [official MCP](https://suno.com/mcp). Check `account-me`, `account-usage` and the live schema. Preserve [specified fields](references/fields.md). Leave unspecified options at provider defaults.
3. If MCP is unavailable or lacks a requested control, switch to the signed-in Create page only before any attempt. Verify every requested value or hand off the package with costs and unresolved checks.

## Submit serially

- **One-off Create** — keep a short, private record on disk.
- **Batch or resumable run** — use the [local ledger](references/ledger.md) or an equivalent caller-managed ledger.

1. Before each submission, verify account, model access, price, candidate count, funds and remaining limits. Stop on uncertainty or changes.
2. Save the timestamp, account, request fingerprint, route and unique key before submitting once. Pass the key as `idempotency_key` on MCP.
3. Save candidate IDs immediately. On MCP, use `audio-wait` for all IDs together and `audio-retrieve` to check settings. Reconcile results and actual charges, then update the caller's totals before advancing.
4. Report route, status, IDs or links, observed spend, record location and uncertainties.

## Resume

- **Confirmed** — never resubmit.
- **Armed or ambiguous** (including partial or duplicate IDs) — stop all submissions. Match receipts against Library, timestamps, settings and credit history. An empty search cannot confirm non-submission.
- **Verified unsubmitted** — recheck authorization. Reuse the key for identical MCP arguments. Changes require fresh approval and a new key.
