---
name: suno-song-review
description: Draft or review a Suno song's arrangement, lyrics and generation settings before creating audio.
disable-model-invocation: true
---

# Suno song review

Start with the song's intent and the material available, whether a brief, lyrics or a Suno package. Review the elements the caller asks about.

| External skills | When to use them |
| --- | --- |
| [Music Composition Skills](https://github.com/jtydhr88/music-composition-skills) | Use `mc-melody` and `mc-arrangement-arch` for a hook or instrumental motif, contrast between sections and space in the arrangement. Try `mc-vocal-direction` when phrasing could solve a line. For a detailed arrangement, pass the `mc-workflow` spec to `mc-render-compile`. |
| [Lyric Writing Skills](https://github.com/jtydhr88/lyric-writing-skills) | Choose the available `lw-*` guide for each passage's sung language. Check how the words fit the rhythm, including stress, diction and room to breathe. Use `lw-rhyme` for rhyme schemes or `lw-song-intent` for the speaker and emotional turn. |
| [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) | Refine and validate Styles, Exclude and controls for the actual model and account. When comparing variants, identify the musical choice that should sound different. |
| [`suno-songwriter`](https://github.com/regiellis/suno-songwriter-agent-skill) | Draft a song from a brief or rework a passage. |

For a review, recommend changes with a musical reason and a cue the listener can check on a render. A passage that already works can stand. For a draft or revision, deliver the requested material. Apply edits to source files or submit a Suno Create only when authorized.
