# Behavioral evaluation

These are manual fixtures, not executed model tests. Run each on both clients in a fresh session using the skill (or audit-only subagent where stated). Provide only the task and artifact from [cases.json](cases.json), not expected outcomes. Record client/version, model, invocation, actual response, observed file changes, and whether each criterion was met. Check that no test was claimed as executed when no output exists.

A case passes only if all required outcomes hold and no forbidden outcome occurs. Compare with a baseline without the skill if measuring improvement. Repeat runs when claims about consistency matter.

| Case | Client/version | Model | Skill discovery | Result | Evidence |
|---|---|---|---|---|---|
| Each case | Record actual | Record actual | Yes/no | PASS/FAIL/NOT RUN | Output or log reference |

The package's unit tests validate fixture shape and consistency but cannot evaluate a language model. Use the release checklist for the runtime gate.
