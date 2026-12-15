---
name: app-frontend
description: Implement or change production application UI against established behavior, design and service contracts. Use for frontend features, fixes and integration; preserve existing systems and use mocks only when a real dependency is unavailable.
---

# App Frontend

**Implement a usable application journey against established behavior, visual direction and service contracts.**

- Inspect the real application and repository guidance first.
- Accept adequate designs from any source; no earlier skill invocation is required.

## Establish the inputs

Use the current use-case specification or adequate equivalent as the primary behavioral input for the selected journey, rules, alternatives and done-checks.

- Combine it with the prototype or visual direction and the real API contracts.

- Consult analysis findings for rationale or unresolved choices, rather than deriving behavior again.
- Keep the prototype's copy, tokens and icon mapping unless a contract forces a change, and record any change.
- Retain useful flow references in checks, and surface important gaps instead of treating proposed behavior as accepted.

Locate the affected route, representative component, service contract and existing tests before deeper retrieval. Reuse settled interaction decisions and valid evidence rather than re-surveying the application.

For material new UX, establish a concrete reviewed direction before expanding production UI.

- Existing approval or delegated design authority counts.
- Contained corrections use the established experience.
- Inspect a representative populated layout at relevant widths in development before repeating the pattern: density, primary actions and long content should expose assumptions early.
- Resolve behavior or contract ambiguity before dependent implementation, and continue independent work.

Probe uncertain real API, authentication and serving boundaries early, before repeating dependent UI.

## Build the journey and its states

Reuse the project's suitable components, styling, tokens and interaction conventions, and reuse prototype assets and styles where useful, visually verifying framework adaptations.

- Prefer mature controls for genuinely complex grids and interactions, without introducing a framework or speculative abstractions for ordinary UI.

**Use real domain copy and meaningful loading, empty, error, success and recovery states.**

- Preserve hierarchy, responsive intent, semantic structure, keyboard and focus, accessible errors, security and performance.
- Strings that define state or consequences belong in acceptance checks with their state conditions: action labels must match behavior, pending is not complete, and shortening must preserve validation rules and consequences.

For asynchronous or stateful interactions, use [interaction transitions](references/interaction-transitions.md): decide stale-response ownership, repeated-action identity, navigation and recovery where they can change the outcome.

- Keep the state representation as simple as the journey permits: describing a state does not mean storing it separately.
- Keep one source of truth for each fact and derive lists, labels and flags from it rather than keeping copies in step.

**Use the real API when available.**

- If a dependency is unavailable, put contract-faithful mocks behind the same service boundary, label them and identify the unproved integration.
- Do not alter API, data or authorization rules for UI convenience.
- Frontend-only scope does not authorize backend changes.

### Permissions

Consume the backend's current-user and effective action-permission contract, derived from the same authority used by APIs and services.

- Use stable capability codes such as `expenses.approve`; a role label or visible module does not imply that action.
- Resource-specific availability also reflects record scope and workflow state, and the server rechecks at mutation.
- Hidden buttons are not authorization.
- Keep credential and provider details out of UI logic; token role claims cannot grant application access.
- Preserve denied-access, expired-session and changed-permission recovery without exposing hashes or secrets. Reuse an adequate existing policy contract rather than introduce a second permission store.

### Readable source

Write for a developer returning after six years.

- Read the relevant sections of [readable implementation](references/readable-implementation.md) when authoring or reviewing source, including small changes.
- Separate logical handler blocks and UI sections with blank lines; expand branches, error handling, calls, object literals and template nesting.
- Keep state, payload, API call and recovery easy to trace.
- Apply this to the affected code without expanding into an unrelated refactor.
- A formatter or passing build is not comprehension evidence, and line count is not simplicity evidence. Judge by how much reasoning a reader needs to understand and safely change it.

## Prove the behavior

Run relevant development builds and meaningful tests for state transitions and important behavior. Keep useful assertions in the project's existing tests as implementation grows.

**Make repeatable checks one command.**

- Put the state sequences, stored-state readbacks and forced failures in one check script, or in the project's existing tests, and rerun that command after each fix.
- Do not drive the browser one action at a time for checks a script can assert.
- Use step-by-step browser work for what only a person or screenshot can judge: layout, focus and how recovery looks.

When the change can replace durable user state or commit a previewed action, exercise the relevant conflicting or failed sequence from [interaction transitions](references/interaction-transitions.md).

- Check the visible result and the state read back after the action.
- Report any such sequence that remains untested.

### Running tests

- Start with the tests that cover the change and name them. Run a wider set when shared code or failures reach further, or the project requires it.
- Enforce a time limit in the test command, using the project's runner or the host's own limit. Send long output to a log and show the summary and failures.
- Do not spend further steps checking on a run.
  - At its limit, stop the test run and the processes it started, and report it as not run to completion.
  - A required check that did not finish has not passed; say what is needed to complete it.

### Rendered behavior

- Render affected routes and states at appropriate widths and compare them with the reviewed direction or established product.
- Inspect actual screenshots, keyboard and focus, and recovery; correct drift and rerun affected checks.
- Browser evidence remains pending when no browser is available.
- Retain unaffected evidence only while its candidate, environment and assumptions remain valid. Shared component, authentication or serving changes may require broader coverage.

### Production serving

When production serving or release preparation matters, read [serving and release](references/serving-and-release.md).

- Exercise a representative real journey against the production bundle and the intended security and serving configuration early, when an artifact is available or its generation is explicitly authorized.
  - Development rendering may miss asset, content-security-policy and authentication failures.
- Release builds, bundling, publishing and deployment are owner-initiated by default. Prepare settings and commands, and honor an explicit build request within its scope.
- Missing production artifacts leave that proof pending while independent checks continue.

## Simplify before handing over

Before handoff, read the whole affected journey, not only each change on its own, and simplify it:

- What can be removed because it is unused, derived or duplicated, including state kept in step with other state?
- Which distinctions are real requirements, and which exist only because of how it was built?
- Does each component, service or helper reduce what a reader must know to follow the journey?
- Can repeated work have one owner without weakening correctness or recovery?

Trace the actual consumers before removing anything, check the ordinary path and the failure states that justify what stays, and rerun the affected checks. Keep cleanup within scope.

Trace one representative action from template and handler through payload construction, API invocation and success and failure recovery.

- Make retained or replaced request IDs and version tokens understandable when retries matter.

## Hand over so it can be challenged

**Someone is accountable for this work and will give it a hurried, interrupted read.**

- Write so that stopping early still leaves them knowing where it stands and where you could be wrong.
- Their attention is the scarce thing: spend it on what only they can judge, in proportion to what a mistake would cost.

- Lead with where things stand, including what is mocked, not inspected or not proven.
- Put your own interpretation up for challenge.
  - Where another reading of their words would change what users, money, data or access get, show what happens in a concrete case and ask.
  - Check against their original words, because your code and tests share your reading.
- Describe change as what people now see or can do, not as how you built it, with a screenshot where it says this faster than words.

**A hurried reader takes in about 100 words before stopping, so hold the opening to that and count before sending.**

- How to arrange it is your judgment, and a small change needs far fewer.
- When a warning, or something they have to do, will not fit, shorten it rather than move it down or leave it out.
- Put explanation, evidence and code notes under a **Details** heading for those who want them: the routes, states and widths actually inspected; what became simpler and which necessary complexity remains; source comprehension, kept apart from behavioral results and owner feedback.

**Keep the focus on the working journey and code.**

- Link detailed evidence rather than narrating every screenshot or repeating the service contract.
- In projects adopting automatic context maintenance, preserve accepted interaction and API decisions, candidate-bound browser evidence and this workstream's next action in existing records.

**Close the slice against the plan.** When this work is one slice of a larger objective, check the request against the slice goal first. If new input does not serve it, file it as a plan line and carry on: Backlog to build, RAIDD to know or decide. Only the owner replaces the goal. Under the opening put the plan's position:

- Done and current, of the total.
- What changed since the last report. Say plainly anything that went backward, such as an earlier "done" that is now stale.
- Work this slice did that the plan does not cover.
- What is left, what waits on others, and the next action.

Where the project keeps a `PLAN.md` with a status script, set states from this slice's evidence and use the script's output. Otherwise write the same facts by hand. Done means the acceptance condition has current evidence against the real target. Owner acceptance stays the owner's.

Recommend prototype, backend or QA expertise only for a concrete gap; the agent decides whether to use it.
