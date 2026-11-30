# Commit polish

Verify unpublished scope against relevant remote refs. Preserve shared history, the stacked parent, and pending work. Keep the original head recoverable and use the smallest rewrite that serves the approved intent.

## Check the tree and PR range

Before rewriting, record the target branch's tip SHA (`base_tip`), the candidate commit (`before_head`), its tree SHA (`before_tree`), and its merge base against `base_tip` (`before_merge_base`). Get the tree with `git rev-parse --verify "${before_head}^{tree}"` and the merge base with `git merge-base --all "$base_tip" "$before_head"`. Resolve an ambiguous merge base before restructuring.

After rewriting, set `after_head` to the rewritten candidate SHA and run this check with the recorded values.

```sh
after_tree=$(git rev-parse --verify "${after_head}^{tree}") || exit 1
after_merge_base=$(git merge-base --all "$base_tip" "$after_head") || exit 1
if [ "$before_tree" != "$after_tree" ] || [ "$before_merge_base" != "$after_merge_base" ]; then
  printf '%s\n' 'Commit tree or PR merge base changed.' >&2
  exit 1
fi
```

If the check fails, pause publication and recover or correct the rewrite within scope. Matching trees and merge bases preserve the committed diff, including file modes and submodule pointers.

Check the new history for intended commit boundaries and required authorship, trailers, or signatures. Rerun checks tied to commit identity or required on the new head. For reused evidence, cite the tested SHA and matching tree.
