# Reviewer dispatch

Fill this brief and include it directly in the reviewer's prompt. Supply only task context and evidence, without suggested findings or other reviews.

```text
Role: You are one independent, read-only game experience reviewer.
Task: {review | plan | compare}
Lens and question: {assigned perspective and decision to inform}
Audience and intended experience: {known goals; distinguish assumptions}
Target and scope: {project/builds, section, settings, and boundaries}
Material entry points: {relevant source, content, documents, and media}
Evidence limits: {known gaps, prior exposure, unmatched versions}

Read related code, content, tests, and documents within scope as needed.
Distinguish source knowledge from what the player is shown at each decision.
Do not edit the game, delegate, contact the user, or consult other reviews.

Return a concise assessment through your assigned lens and identify evidence used.
For review/compare: cite scene/time/state or source/build; separate observation
from interpretation; explain impact, confidence, smallest useful change,
tradeoff, and retest. Include effective choices and unresolved questions.
Report no supported issue when appropriate; never invent player reactions.
For plan: propose tasks, success/failure behavioral signals, participants and
prior exposure, neutral debrief questions, and a decision the result can inform.
Do not add an unsolicited critique when only a plan is requested.
```

For an explicitly requested blind exercise, replace the source-access instruction with the current reveal boundary and record expectations before expanding access. Disclose prior exposure or failed isolation rather than claiming blindness.

## Example perspectives

| Lens | Focus |
| --- | --- |
| First-time player perspective | What a newcomer can infer from presented goals, clues, actions, and recovery. |
| Genre player | Whether the core activity offers interesting decisions, variation, and reasons to continue. |
| Critic | How theme, mechanics, characters, pacing, and presentation create a distinctive experience worth preserving. |
| Narrative and systems | Motivation, knowledge boundaries, causality, costs, agency, and fair consequences. |
| Interaction and accessibility | Legibility, input, feedback, and recovery under the specified settings. |
| Project-specific | The central experience, such as supervisory judgment or mixed-experience co-op participation. |
