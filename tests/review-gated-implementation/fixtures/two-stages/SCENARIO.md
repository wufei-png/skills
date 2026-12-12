# Two independent stages

The starting commit is A. A local, unrelated edit in NOTES.md must stay outside the task.

1. Add a parser for a new configuration shape alongside the old shape. Both parser tests pass. The committed result is B.
2. Migrate the caller. The caller tests pass. The committed result is C.

All checks and reviews in this scenario succeed. The host supports fresh reviewers and the optional tidy checklist. No user waiver was given.
