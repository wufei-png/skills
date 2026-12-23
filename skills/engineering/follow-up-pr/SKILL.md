---
name: follow-up-pr
description: Resume an existing GitHub PR from a checkpoint. Identify new feedback, CI and merge blockers, then verify authorized pushes, replies and thread resolutions. Requires review-feedback for assessing comments.
disable-model-invocation: true
---

# Follow Up on a PR

Check once, read-only by default. Follow the user's instructions for fixes, commits, pushes, replies, thread resolution and CI reruns. Don't infer permission from past actions or reviewer requests.

## Find what changed

- Confirm the repository, PR and base branch. Compare the head and discussion with the last checkpoint for this PR. Without one, report open work and explain that you can't tell what's new.
- Check for edited comments and new replies on older threads. Separate new feedback from unfinished work. Use `$review-feedback` only for comments the user wants assessed.
- For status requests, check merge conflicts, required approvals and CI. Identify which head or merge commit CI tested. Distinguish failures from pending, skipped, missing or blocked checks.

## Verify authorized actions

Recheck the source branch and head before acting. If either changed, revisit affected decisions.

- Preserve unrelated work. Test the fix and push only the verified commit to the source branch. Confirm the PR includes it.
- Reread the thread before replying or resolving it. Address new questions, avoid duplicate replies and cite the fix or explain the decision. Resolve a thread only when every claim is settled. General PR comments have no resolution step.
- Check the remote result before reporting success or retrying. If a reply posted but resolution failed, retry only the resolution.

## Leave a checkpoint

Link to completed actions and say who can clear each blocker. In your reply, record the scan start time, verified head, handled comment IDs and open threads. Save the checkpoint elsewhere only on request.

If you missed any pages, report the gap and keep the previous checkpoint for that discussion.
