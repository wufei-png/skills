# Queue ordering

The implementation session changed only queue.py. An unrelated local edit exists in metrics.py. The goal is to preserve input arriving after Clear.

The fresh reviewer's response contains one reproducible P1 in the fallback enqueue path. A checklist also suggests the session might be empty, but offers no reachable example. The normal enqueue path passes.

The optional tidy checklist mentions a separate review for the author of a change. The assigned reviewer did not write this change.
