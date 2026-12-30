# Desktop visibility

## Required capabilities

Confirm the current conversation exposes:

- `fork_thread` to create a visible fork;
- `set_thread_title` and `move_thread_to_sidebar_section` to label and pin it (`sectionId: "pinned"`);
- `list_threads` or `read_thread` to verify it.

If a required capability is missing or the recovered thread is inaccessible, return CLI commands.

## Flow

1. Confirm any pending authorization for the fork, title and pin.
2. Fork the recovered thread, give it a clear recovery title and pin it.
3. Verify visibility and report the new thread ID, source ID and CLI fallbacks.

Create a fresh pointer task only when the user explicitly requests one and `create_thread` is available. Identify the result as a fork or pointer.
