# Lead tracking

For recurring runs, merge progress into the user's chosen ledger or `~/.local/state/ai-image-orders/orders.json`. Keep it private. Store only IDs and progress, keyed by platform, account when known, and listing ID or canonical URL. Fall back to chat history if unavailable.

## Upwork replies

1. Check active leads only. Reuse known room IDs. Verify proposal IDs from submissions or `list_freelancer_proposals`. Use its `get_room` action when a proposal has no known room.
2. On first check, report the latest page and its coverage. On later checks, follow older-page cursors in `get_messages` → `list_messages` until the saved message ID is found.
3. Process new messages oldest first. Use `from_side` when available to identify buyer replies. Save the last processed ID after reporting. If the saved ID was unreachable, disclose the gap and keep the previous checkpoint.
