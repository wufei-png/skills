---
name: game-experience-review
description: Review player experience, plan a playtest or compare builds using independent, code-informed perspectives and existing project evidence.
disable-model-invocation: true
---

# Game Experience Review

Review what players perceive, decide, do, and receive in return. Recommend improvements; implement only within the user's authorized scope.

## Choose the task

Follow the requested task; default to `review`. Combine tasks only when requested.

| Task | Result |
| --- | --- |
| `review` | Assess a game or representative section and recommend supported improvements. |
| `plan` | Design a focused playtest; use existing material to frame questions, without adding an unsolicited game critique. |
| `compare` | Compare named builds at matched moments and conditions. |

Resolve the target, audience, intended experience, and question from the request and current project guidance. Record the source/build or working-tree state, evidence versions, and relevant settings; do not relabel old evidence as current.

## Inspect relevant evidence

Unless a blind exercise is requested, each reviewer may follow relevant code, content, tests and docs from the supplied entry points within scope. Trace what the player sees, can do and learns from feedback and consequences. Distinguish rules inferred from source from what the player could know at that moment.

Reuse authorized project capture/replay tools and their dependency, window, save-isolation, and output rules. Missing support limits claims; it does not authorize building adapters or installing dependencies. Inspect actual material, not just passing assertions. State whether a claim comes from source, rendered frames, recorded motion, interaction, audio, or human sessions, and limit it accordingly. Code and static images cannot establish control feel; scripted success cannot establish natural discovery; agent behavior is not human response.

## Independent perspectives

Use three complementary, read-only reviewers by default; honor a requested count or focus. Usually choose a player perspective, a critic, and the most relevant specialist.

| Lens | Focus |
| --- | --- |
| First-time player perspective | What a newcomer can infer from presented goals, clues, actions, and recovery. |
| Genre player | Whether the core activity offers interesting decisions, variation, and reasons to continue. |
| Critic | How theme, mechanics, characters, pacing, and presentation create a distinctive experience worth preserving. |
| Narrative and systems | Motivation, knowledge boundaries, causality, costs, agency, and fair consequences. |
| Interaction and accessibility | Legibility, input, feedback, and recovery under the specified settings. |
| Project-specific | The central experience, such as supervisory judgment or mixed-experience co-op participation. |

Read `references/reviewer-packet.md`, fill its fields, and put the complete brief in each dispatch prompt; do not rely on skill inheritance. Start fresh contexts (`fork_turns: "none"` where supported), without parent history, proposed findings, or other reviewer reports. Role names alone do not establish independence. If isolation or a reviewer is unavailable, disclose incomplete independent coverage.

For a requested blind exercise, restrict access and record expectations before revealing code, solutions or later outcomes. If the reviewer already knows them, label the analysis retrospective.

## Synthesize

Verify observations and their causes before accepting a proposed fix. Merge shared causes, preserving disagreements and effective choices. Separate evidence from interpretations, preferences and hypotheses. Rank impact and confidence separately. Reviewers do not count as player samples or votes on taste. Deliberate uncertainty can work well. Report no issues when the evidence supports none.

Return a concise result in the user's language, with scope, versions, perspectives, evidence, and limits:

- **Review:** Preserve effective moments; explain supported issues with locators, observation versus interpretation, impact/confidence, smallest useful change, tradeoff, and retest.
- **Plan:** Give participants and prior knowledge, tasks, success/failure behavior signals, neutral debrief questions, and outcomes that would change the decision.
- **Compare:** Explain supported differences and report unmatched coverage separately. Apply the same evidence limits to both builds.

End with up to three next actions and unresolved questions. Propose focused human checks where needed; do not fabricate reactions or generalize a short review to the whole game.
