---
name: codex-chat-dispatch
description: Send an authorized message to a new or existing Codex Desktop chat and verify delivery, project and effective settings.
disable-model-invocation: true
---

# Codex Chat Dispatch

1. Resolve the destination with `list_projects` or `list_threads`. Use the user's message or the material they identify. Preserve the supplied content and formatting unless they request an edit.
2. Check requested settings before sending. Inherit unspecified settings and change permissions only on explicit request.
3. For a new local project chat, prefer Desktop `create_thread` with `target.type: "project"`, `target.projectId` from `list_projects`, and `target.environment.type: "local"`. Pass the message as `prompt` once. This starts the first turn, so do not also call `turn/start`.
4. For other chats, or if `create_thread` is unavailable or cannot honor the requested settings, follow the [App Server request sequence](references/app-server.md) locally or over authorized SSH. If delivery is uncertain, inspect the destination before retrying or switching methods.
5. Save the chat and turn IDs, using `read_thread` for the first turn ID if needed. Verify the host and requested project in Desktop `list_threads`. Use `move_thread_to_project` if needed and recheck. Report if the chat appears only in Recents.
6. Verify the submitted message and turn status. Check the settings in that turn's `turn_context`. If the permissions differ from the authorized settings, interrupt that turn and report the mismatch. Return the chat link and verified status.
