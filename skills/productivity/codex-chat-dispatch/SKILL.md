---
name: codex-chat-dispatch
description: Send an authorized message to a new or existing Codex Desktop chat and verify delivery, project and effective settings.
disable-model-invocation: true
---

# Codex Chat Dispatch

1. Resolve the destination with `list_projects` or `list_threads`. Use the user's message or the material they identify. Preserve the supplied content and formatting unless they request an edit.
2. Check requested settings before sending. Inherit unspecified settings and change permissions only on explicit request.
3. For remote chats or explicitly requested background execution, follow the [App Server request sequence](references/app-server.md).
4. For other local chats, use only Desktop tools. If a requested setting is unavailable, report it before sending. Start a new project chat with `create_thread`, using `target.type: "project"`, the `target.projectId` from `list_projects`, and `target.environment.type: "local"`. Pass `prompt` once. This starts the first turn, so skip `turn/start`.
5. Save the chat and turn IDs, using `read_thread` for the first turn ID if needed. Verify the host and requested project in Desktop `list_threads`. Use `move_thread_to_project` if needed and recheck. Report if the chat appears only in Recents.
6. Verify the submitted message and turn status. Check the settings in that turn's `turn_context`. If the permissions differ from the authorized settings, interrupt that turn and report the mismatch. Return the chat link and verified status.
