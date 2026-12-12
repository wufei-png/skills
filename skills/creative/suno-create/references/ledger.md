# Batch ledger

Use Node.js 22+ and a private directory outside version control. The helper makes no network calls. Keep the exact authorized arguments in the plan. The journal stores a plan hash and ordered events, without song text or credentials.

```json
{
  "batchId": "example-only",
  "account": "verified-handle",
  "maxCreates": 1,
  "maxCredits": 10,
  "items": [
    {
      "id": "track-01",
      "credits": 10,
      "candidates": 2,
      "tool": "audio-create",
      "args": { "instrumental": true, "style": "piano trio", "model": "v6", "max_mode": false, "controls": { "variety": 0 } }
    }
  ]
}
```

Replace example values with verified costs, grants and fields. For a browser item use `web` and the full form values. Keep the same files across resumes. Never initialize a replacement for a missing or uncertain ledger.

Run `node <skill-directory>/scripts/ledger.mjs PLAN.json LEDGER.json ACTION ...`. Each write returns the current item. Use only a successful `arm` result to start a call.

| Action | When |
| --- | --- |
| `init` | Once per new approved plan. Validates totals and freezes the entire plan. |
| `status` | Before resuming. Inspect items, keys, receipts and observed debits. |
| `arm ID` | Immediately before the next item. Send the exact plan arguments plus the returned `current.key` as the MCP idempotency key. |
| `receipt ID KEY CLIP1 CLIP2` | Record all distinct returned IDs, including a recovered receipt. |
| `debit ID KEY CREDITS` | Record the verified debit. Only an exact match advances. A mismatch exits 2 and blocks the next item until reconciled. |
| `ambiguous ID KEY [CLIP...]` | Preserve any partial IDs. Treat an interrupted `armed` item the same way. |
| `absent ID KEY EVIDENCE_REF` | Only after verifying no submission. Supply a local evidence reference. Reported IDs block this action. Re-arming retains the key. |

A leftover `.tmp` blocks writes. Check for a live writer and reconcile the last attempt before removing a stale lock. For an older browser ledger, review its existing receipts and unresolved attempts before preparing any remaining work. Never feed it to `init`.
