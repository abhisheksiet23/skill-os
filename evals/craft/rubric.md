# Craft rubric

Grader input. Score each applicable dimension 1–5 for A and B separately, then give a forced preference. Use the anchors, not a feeling. Rendered output only for anything visual. A fluent description of a design is not the design.

| Score | Meaning |
| --- | --- |
| 1 | Wrong, broken or generic enough to be unusable |
| 2 | Works but a domain expert would redo it |
| 3 | Competent; nothing wrong, nothing a user would remember |
| 4 | Expert-level on this dimension, minor gaps |
| 5 | Would ship as is and teach a junior something |

Length, polish and confident tone earn nothing alone. Penalize padding, decoration and claims with no support. Score N/A rather than guessing.

## UI and prototype
- **Task fit:** the hardest decision is visible where it is made; the primary action stands out when the image is blurred.
- **Hierarchy and density:** a few type sizes, a consistent spacing scale, aligned edges; realistic data volume still scans.
- **Visual identity:** choices look reasoned for this audience, not default (one blue accent, uniform radius, card grid, gradient).
- **States:** empty, loading, error, long content and recovery are shown and sensible.
- **Copy:** specific to the state; says what happened and what to do next.
- **Accessibility:** visible focus, labels, contrast, no color-only status, keyboard path works.

## Backend and API
- **Correctness under stress:** double submit, concurrent writers, partial failure and retry leave consistent data.
- **Contract quality:** consistent naming, status codes and error shape; pagination and filtering for lists; versionable.
- **Domain model:** states and rules explicit; invalid states unrepresentable or rejected; money, time and units handled correctly.
- **Security and permissions:** checks at the right layer, resource-scoped, no data leak in errors.
- **Operability:** failure is diagnosable; migrations safe to run and rerun; no hidden manual steps.
- **Readability:** a returning developer can trace request to persistence.
- **Proof:** tests exercise the risky behavior, not only the happy path.

## Website
- **Buyer clarity:** a stranger can say in 5 seconds what is offered, to whom and what to do.
- **Credibility:** claims have support or are not made; no invented proof.
- **Copy craft:** concrete and specific; no filler ("passionate", "solutions", "cutting-edge").
- **Visual craft and responsiveness:** coherent system, mobile first, no overflow or tiny targets.
- **Conversion path:** the enquiry path works and sets expectations.
- **Technical basics:** semantic structure, performance, metadata, accessibility.

## Business and strategy
- **Decision value:** a clear recommendation, its deciding reason and the next action.
- **Evidence discipline:** supplied facts, assumptions and unknowns kept apart; no invented numbers.
- **Test quality (validation):** falsifiable, cheap, with a threshold set beforehand and behavior, not opinion, as the signal.
- **Numerical soundness:** arithmetic right; inputs labeled; sensitivity to the weakest assumption shown.
- **Challenge quality:** hits the real weak points of the case, not generic risks.
- **Restraint:** no scope expansion, no report where a sentence would do.

## Grade file

`OUT/<task>/grade.json`, or `grade-<name>.json` for several graders:

```json
{
  "preferred": "A",
  "scores": {
    "A": {"Task fit": 4, "States": 3},
    "B": {"Task fit": 3, "States": 3}
  },
  "reason": "One or two sentences naming the deciding difference."
}
```

`preferred` is `A`, `B` or `tie`. Use the dimension names above.
