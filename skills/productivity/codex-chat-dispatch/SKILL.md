---
name: codex-chat-dispatch
description: Send user-authorized messages to Codex Desktop chats through App Server and verify delivery, project placement, and effective settings.
disable-model-invocation: true
---

# Codex Chat Dispatch

Use the App Server behind the selected Codex Desktop host. Connect locally or through authorized SSH. [App Server request sequence](references/app-server.md)

1. Resolve the destination with `list_projects` or `list_threads`. Use the user's message or the material they identify. Preserve the supplied content and formatting unless they request an edit.
2. Create or load the requested chat. Use its configured settings for unspecified options, and change permissions only on explicit request. Check the requested settings before sending. Link to the requested project with `move_thread_to_project` when needed.
3. Submit the message with `turn/start` and save the chat and turn IDs. Inspect the destination before retrying a request with an uncertain result.
4. Verify the submitted message, turn status, and requested project membership. Check the settings in that turn's `turn_context`. If the permissions differ from the authorized settings, interrupt that turn and report the mismatch. Return the chat link and verified status.
