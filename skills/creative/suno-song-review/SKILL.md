---
name: suno-song-review
description: Prepare or review Suno song packages before rendering. Coordinate composition, lyrics and Suno controls across a single song, a batch, a lyrics-only pass or an approval round.
disable-model-invocation: true
---

# Suno song review

For each existing song, read the current editable version, batch research and approval history. `全部先审` and `只读` leave source files untouched. In a writable pass, apply approved wording verbatim where the ID and passage still match. Flag stale approvals. Reopen rejected edits only with new evidence.

## External skills

A full song review covers arrangement, settings and any sung lyrics. Load only the skills for the requested pass. `歌词专项` covers lyrics only.

| Source | When to use it |
| --- | --- |
| [Music Composition Skills](https://github.com/jtydhr88/music-composition-skills) | Use `mc-melody` and `mc-arrangement-arch` for the hook or instrumental motif, verse-to-chorus lift and where instruments enter or leave space. Try `mc-vocal-direction` when a change in delivery could save a line. For a detailed arrangement, pass the `mc-workflow` spec to `mc-render-compile`. |
| [Lyric Writing Skills](https://github.com/jtydhr88/lyric-writing-skills) | Choose `lw-mandarin`, `lw-cantonese` or `lw-english` per passage. Check rhyme, stress and breath while preserving the lyric's voice and deliberate gaps. Use `lw-rhyme` for rhyme schemes or `lw-song-intent` for the speaker and emotional turn in a new song. |
| [`suno-style-prompt-builder`](https://github.com/zarlor/suno-band-manager/tree/v5.0.0/src/skills/suno-style-prompt-builder) | Refine and validate primary and alternate Styles, Exclude and the controls available to this model and account. Give the alternate a distinct musical purpose. Check Suno's current guidance if a control is in doubt. |
| [`suno-songwriter`](https://github.com/regiellis/suno-songwriter-agent-skill) | Draft a song from a brief or rewrite a hook. |

## Edits and approvals

Write a configuration change when you can name the passage it should improve and what to listen for. Mark the effect as pending audition. Leave a song unchanged when there is no clear gain. Submit new sung words and any settings that depend on them for approval.

Collect lyric proposals in one red/green Git-style HTML diff. Give each a stable ID, the full phrase or stanza before and after, a reason, a tradeoff and a listening cue. Use the project renderer or the [fallback renderer](scripts/render_lyric_diff.py) (`--help` gives its JSON input). For chat-only review, show the diff inline.

After writing, rebuild and run the project's checks. Report coverage, unchanged songs, applied edits and pending IDs with the review link. A Suno Create needs separate authorization.
