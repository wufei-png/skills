---
name: suno-create
description: Submit approved Suno songs or resume a serial batch with receipt and spend checks. Prefer official Suno MCP.
disable-model-invocation: true
---

# Suno Create

## Preflight

1. Match each song to the user's or caller's authorization, including count, credits and pacing. Create approval covers generation only. Uploads require separate permission and provenance.
2. Prefer [official MCP](https://suno.com/mcp). Check `account-me`, `account-usage` and the live schema. Preserve [specified fields](references/fields.md). Leave unspecified options at provider defaults.
3. If MCP is unavailable or lacks a required control, switch to the signed-in Create page only before the first attempt. Verify every requested value or hand off the package with costs and unresolved checks.

## Submit serially

- **One-off Create** — keep a short, private record on disk.
- **Batch or resumable run** — use the [local ledger](references/ledger.md) or an equivalent caller-managed ledger.

1. Before each submission, verify account, model access, price, candidate count, funds and remaining limits. Stop on uncertainty or changes.
2. Save the timestamp, account, request fingerprint, route and unique key before submitting once. Pass the key as `idempotency_key` on MCP.
3. Save candidate IDs immediately. On MCP, use `audio-wait` for all IDs together. On either route, check each candidate's status and [returned settings](references/fields.md#verify-results).
4. Record the outcome and actual debit separately. Require a matching charge and either success or explicit acceptance of a deviation before advancing. Report route, status, IDs or links, observed spend, record location and uncertainties.

## Resume

- **Receipt present** — reconcile existing IDs. Never replay the submission. Stop on a provider rejection or unexpected rewrite, even with zero debit. After a settled failure, any new attempt, including a route change, requires fresh approval and a new key.
- **Armed or ambiguous** (including partial or duplicate IDs) — stop all submissions. Match receipts against Library, timestamps, settings and credit history. An empty search cannot confirm non-submission.
- **Verified unsubmitted** — recheck authorization. Reuse the key for identical MCP arguments. Changes require fresh approval and a new key.
