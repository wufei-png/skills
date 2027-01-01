---
name: triage-open-prs
description: Review open GitHub PRs, close unjustified ones and route revisions to original chats.
disable-model-invocation: true
---

Use the supplied list of open PRs or the requested author, repositories and time window. Default to the signed-in user when no author is specified. Report any time range in the user's timezone. Split capped searches and report incomplete coverage.

For gap reviews, resume from the previous exclusive cutoff and skip unchanged reviewed heads when reliable records are available.

Review each diff and description read-only with $grounded-contributions, $code-simplifier, $prune-docs and $prune-tests. Apply requested skill additions or replacements globally or per repository. Recommend the smallest justified action. Flag uncertainty for discussion.

## Act only as authorized

Recheck eligibility and head before acting. Reassess changed PRs and skip completed actions.

Close only if the whole PR warrants withdrawal. Explain why and keep the branch. Rare inputs, missing issues or failing CI alone cannot justify closure.

Route all revisions, including description-only edits, to the original chat. Verify it published the PR or pushed its branch. In Codex use $codex-chat-dispatch. After dispatch, verify the chat received the task and is processing it normally; do not poll for progress. If the match or delivery is uncertain, return the prompt without resending.

In the chat's language, briefly propose changes with evidence and relevant skills. Invite objections. Delegate agreed edits, validation, commits, pushes to the same branch and PR description updates.

Finish by linking PRs and chats, noting gaps and pending work.
