---
name: codex-thread-report
description: Prepare a concise handoff for an existing Codex thread. Send it only on explicit request.
disable-model-invocation: true
---

# Codex Thread Report

1. Resolve the existing thread ID with `list_threads` if needed. Use `read_thread` to confirm the destination and its recent context. If ambiguous or unreadable, provide a copyable report here.
2. Summarize the relevant findings from this chat, focusing on what the destination does not already know. Include sources, uncertainty, and a next step when useful.
3. Send once with `send_message_to_thread` only when the user explicitly asks to send to that thread. If the result is uncertain, inspect the destination before retrying.
