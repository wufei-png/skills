---
name: suno-song-review
description: Draft or review a Suno song's arrangement, lyrics and generation settings before creating audio.
disable-model-invocation: true
---

# Suno song review

Start with the song's intent and the requested scope. Work from the brief, manuscript or current settings. A lyric-only pass can stay with the affected passage.

## Music and words

- Identify the figure a listener could hum or tap, who plays or sings it and when it first matters. Decide what a return, a change or an absence should achieve. Try register, rhythm, dynamics or silence before adding another layer.
- For vocals, [review the hook and the densest passage in the sung language](references/lyrics.md). Preserve the speaker's voice and the line that makes the section work. Try a change in phrasing or accompaniment before rewriting a strong line.
- For instrumentals, describe the first gesture and how a player could execute it. A loop can hold attention through timbre or shifting emphasis. Check what the ending leaves in the ear. For wordless or mixed voices, specify their musical role and handoffs.

## Generation settings

Read the actual generation fields in isolation. Can you identify the focal gesture, its performer and the key change without the song notes? Put missing musical direction into Styles. Lead with sound, groove and focal voice or player. Describe concrete entrances, changes and the ending. Replace artist references with musical traits.

Check each exclusion against a plausible unwanted reading of Styles and protect the intended sound. Choose controls for the balance of exploration and fidelity the track needs. Check model support, vocal language, instrumental flags and references against the available adapter. If local checks fail, name the unverified fields.

When comparing songs, swap their Styles mentally. If they still fit equally well, check the hooks, dramatic turns and endings for shared habits. A deliberate family resemblance can stay.

## Specialist help

| Need | Optional skill |
| --- | --- |
| Melody, space or phrasing | [Music Composition Skills](https://github.com/jtydhr88/music-composition-skills) offers `mc-melody`, `mc-arrangement-arch` and `mc-vocal-direction`. For a detailed arrangement, pass the `mc-workflow` spec to `mc-render-compile`. |
| Language, rhyme or intent | Use [Lyric Writing Skills](https://github.com/jtydhr88/lyric-writing-skills) for the language of each passage, `lw-rhyme` for sound patterns or `lw-song-intent` for the speaker and emotional turn. |
| Draft or rewrite | Use [`suno-songwriter`](https://github.com/regiellis/suno-songwriter-agent-skill) for a draft or hook rewrite. |
| Settings | Use [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) for Styles, Exclude and controls. Set `include_wild_card=false` when the brief calls for a single final version. |

Deliver the requested draft or review. For each meaningful change, explain the musical benefit, what might be lost and where to listen for the result. A passage can stand as written. Keep listening predictions separate from heard results. Apply edits to source files or submit a Suno Create only when authorized.
