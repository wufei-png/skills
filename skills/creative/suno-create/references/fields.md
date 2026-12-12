# Mapping to Suno MCP

Use the connected server's tool definitions and account grants. Validate the final arguments before submission. Treat missing response fields as unknown.

| Approved setting | `audio-create` input |
| --- | --- |
| Simple | `description`. Keep custom lyrics, styles and exclusions out of this mode. |
| Advanced / custom | Preserve `title`, literal `lyrics` including line breaks, `styles` as `style` and `exclusions` as `negative_style`. Supplying lyrics expresses Manual. |
| Vocals | `instrumental: false` and the requested `vocal_gender` (`male` or `female`). |
| Instrumental | `instrumental: true`, omit empty lyrics, gender and Voice. On web verify empty Lyrics and no selected gender. |
| Model and Max | Use the approved `model` or eligible `custom_model_id`, never both. Pass `max_mode` explicitly. Prompt tags cannot set it. |
| Duration | Auto omits `duration` and its options, including local zero placeholders. For Custom verify seconds and `duration_strict` semantics. A hard cap can truncate audio. |
| Sliders | In `controls`, convert percentages to fractions once for `weirdness`, `style_influence` and applicable `audio_influence`. Keep `variety` an integer 0–4. Preserve explicit zero. |
| Destination | Resolve a named `workspace_id` with `workspaces-list`. Omit only for an approved default destination. |

For Voice, verify `voice_id` and any conflict with gender. Check the source required by Audio Influence. Use `reference_audio_ids` only in Simple mode. For a requested Cover, Extend or Mashup, check the dedicated tool's schema and cost, including the source and continuation point where applicable.

Personalize, Style Persona and playlist Inspo have no independent `audio-create` inputs in the observed schema. Do not assume Variety 0 disables personalization or a Voice reproduces a Persona. If exact equivalence is required, verify it on the web or seek approval for the specific difference.

On the web, inspect current controls and account context. Verify the complete form after edits, including cleared references and inactive settings. Stop on CAPTCHA or expired login. Never carry values over from a previous song.
