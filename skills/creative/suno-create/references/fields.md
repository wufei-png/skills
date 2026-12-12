# Mapping to Suno MCP

Omit unspecified optional inputs. Preserve explicit `false` and `0`. Treat missing response fields as unknown.

| Approved setting | `audio-create` input |
| --- | --- |
| Simple | `description`. Keep custom lyrics, styles and exclusions out of this mode. |
| Advanced / custom | Preserve `title`, literal `lyrics` including line breaks, `styles` as `style` and `exclusions` as `negative_style`. Supplying lyrics expresses Manual. |
| Vocals | `instrumental: false`. Include `vocal_gender` (`male` or `female`) only when requested. |
| Instrumental | `instrumental: true`, omit empty lyrics, gender and Voice. On web verify empty Lyrics and no selected gender. |
| Model and Max | Use `model` or `custom_model_id`, never both. Set `max_mode` only as requested. Prompt tags cannot set it. |
| Duration | Auto omits `duration` and its options, including local zero placeholders. For Custom verify seconds and `duration_strict` semantics. A hard cap can truncate audio. |
| Sliders | In `controls`, convert percentages to fractions once for `weirdness`, `style_influence` and applicable `audio_influence`. Keep `variety` an integer 0–4. |
| Destination | Omit `workspace_id` for the default library. Resolve a named workspace with `workspaces-list`. Never silently substitute the default. |

For Voice, verify `voice_id` and any conflict with gender. Check the source required by Audio Influence. Use `reference_audio_ids` only in Simple mode. For a requested Cover, Extend or Mashup, check the dedicated tool's schema and cost, including the source and continuation point where applicable.

Personalize, Style Persona and playlist Inspo lack independent inputs in the observed schema. Omit template placeholders only when they mean “unspecified”. If a required setting is unsupported, use the web or get approval for that specific omission. Reuse a recorded exception only within its approved scope. Variety 0 does not prove Personalize Off or prevent platform substitutions. A Voice cannot stand in for a Persona.

On the web, inspect current controls and account context. Verify the complete form after edits, including cleared references and inactive settings. Stop on CAPTCHA or expired login. Never carry values over from a previous song.

## Verify results

Use `audio-retrieve` for each ID when available. Compare title, lyrics, Styles, Exclude and requested controls with the approved request. If ownership or visibility is missing, match the exact ID in `library-list`. Report any remaining unknowns.

Ordinary words in Styles or Exclude can be mistaken for artist names. Check for a provider error or replacement even after a correct form readback. Preserve the original and returned wording in the private record. Propose a descriptive revision only for the affected phrase.
