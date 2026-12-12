# Which parts of the change are necessary?

State the outcome the change must deliver. Start with the largest maintenance costs in this diff, such as a new option, dependency, abstraction or second path.

1. Identify a real caller, requirement or failure case for the candidate. Ask what observable result would change if it were removed, inlined or replaced by an existing mechanism.
2. Choose a check that would detect the loss. Establish the result before the cut. For a report-only request, stop at analysis and label untested proposals.
3. Try one reversible cut or a small group of coupled edits. Run the same checks, including relevant type and lint checks. If the result changes, restore only that trial.
4. Keep the simpler version only when the evidence covers the affected behavior. A passing suite with no coverage of the path leaves the question open. Preserve unique regression tests.

For example, a retry might appear redundant when every test succeeds on the first attempt. Check a transient failure followed by success and the final error after exhaustion before deciding.

Report material cuts and retentions with the evidence for each. Flag an expanded scope or behavior change for a separate decision.
