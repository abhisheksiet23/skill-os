---
name: app-design
description: Design, compare and review technical solutions for application requirements, defining architecture, component responsibilities, flows and key engineering decisions before implementation. Use for new systems, material cross-component changes, modernization or standalone technical design and plan review; skip contained fixes with settled architecture and UX-only design.
---

# App Design

Turn intended behavior into a technical approach an implementer can build and prove.

1. Start from the guarantees the behavior needs.
2. Weigh the architectural trade-offs between credible alternatives.
3. Choose the mechanisms and name what enforces each guarantee.

Settle choices that are costly to reverse; leave routine code structure to implementation. Produce design and bounded evidence, not production implementation or release authority.

A person is accountable for accepting this design. Make it easy for them to see what they are accepting and where you could be wrong.

## Terms
- **Structural decision:** one that crosses components, or is expensive to reverse.
- **Guarantee:** a behavior the design promises, such as no duplicate effect or no lost work. A named component enforces it.
- **Done-check:** the acceptance condition for a flow or quality item, taken from the specification. It is required acceptance, not executed proof.
- **ADR:** architecture decision record. One structural decision with its reasons, rejected alternatives, evidence, open risks and revisit conditions.
- **Executed evidence:** a check that was run on a stated candidate. A validation plan is not executed evidence.

## Always
1. Separate verified facts, assumptions, accepted decisions and unknowns.
2. Invent no workload, availability, budget or compliance need to justify an architecture.
3. Source alone is not enough evidence of deployed behavior.
4. A recommendation is a proposal until the owner accepts it.
5. Build only on explicit request. Never deploy or execute against a database without authority; writing scripts does not grant it.

## Frame the decision
**Start from what the project already knows, and link it instead of copying.**

Inputs, in order of use:

- Project instructions, adequate requirements and existing decisions.
- The current use-case specification, or an adequate equivalent. It is the main behavioral input: selected flows, shared rules, done-checks, quality and compatibility constraints, linked gaps. Do not rebuild behavior from analysis findings when it already states it.
- Analysis findings, for rationale, source conflicts and unresolved scope. Their jobs and journey show where quality constraints matter most. Consume them; do not produce them.
- The owner brief's decisions (D-n) and facts (N-n), if one exists, linked and not copied. Work resting on a recommended default the owner has not confirmed is marked "on defaults", and design that depends on it is provisional.

**Investigate only what could change the decision.**

- Start with the component map and the changed or uncertain boundary.
- Reuse source-bound findings while still valid.
- Identify outcome, scope, compatibility, external dependencies, team capability and operating constraints that could change the solution.
- Recover enough structure and runtime evidence to know what can stay and what must change.

**When facts conflict or are missing:**

- Reconcile contradictions that affect the design.
- Ask only when a missing fact or owner choice changes the recommendation.
- Missing product behavior: ask a targeted question. Do not invent requirements or restart the analysis.
- Keep designing independent parts while a decision is pending.

**Owner in the conversation: ask before writing the design.**

- Send one batch: the decisions needed now and the facts you need.
- Each question: one plain line, your recommended default, what it changes.
- Facts are ordinary questions, not decisions.
- Use the host's question tool if it has one, otherwise a numbered list in chat.
- Let the owner accept all defaults at once. Record each answer with date and decider.
- Owner absent: design the independent parts and mark dependent parts "on defaults".

## Choose mechanisms from required guarantees
**Compare credible alternatives at the real decision boundary, including extending the existing system.**

- Explain the recommendation by requirement fit, failures, delivery effort, operating burden, cost and reversibility, where material.
- Name the few quality characteristics that drive the design (for example availability, scalability, security, cost) and which one wins when they conflict. Justify the architecture style against them.
- Respect accepted technology constraints. Verify current product capabilities from authoritative evidence when they matter.
- Do not manufacture alternatives for settled choices.
- Add no service, queue, cache or vendor without a concrete need.

**Produce a technical design artifact.**

- Keep it separate from analysis. Link behavioral requirements and do not copy the specification.
- Trace representative use cases through components and external systems. Keep their stable flow and rule references.
- Name responsibilities, authoritative data owners and writers, interfaces and trust boundaries.
- Show where validation, authorization, state transitions, transactions and external effects occur.
- For important synchronous or asynchronous flows, specify consistency, concurrency, retry, idempotency, ordering and partial-failure recovery.
- For each guarantee, name who enforces it and the done-check it satisfies. A diagram or transport alone does not provide it.

**Tie quality requirements to something observable.**

- Connect each material quality requirement to a mechanism and an observable check. For example: latency to a critical path, recovery objectives to restore behavior, tenant isolation to enforcement.
- Use measured evidence or calculations where available. Label estimates and their assumptions.
- Cover topology, configuration and secrets, observability and operating cost to the depth that affects the decision.

**Important mechanism choice, integration or replacement:** read [boundary and failure design](references/boundaries-and-failures.md) to compare the smallest sufficient alternatives and stress failure and migration transitions. 

**Match the depth of the design to the change:**

- Focused change: a short decision and sequence is enough.
- Broad system: component views, critical flows and focused contracts.

Diagrams show ownership and execution. Prose states guarantees and trade-offs.

**Account, role or access design:** read [permission structure](references/access-and-data-standards.md#permission-structure) and settle it before dependent account or access implementation.

## Test what could sink it first
**Identify the assumptions most likely to invalidate the approach, before much depends on them.**

- Choose the smallest authorized check that could change the decision before dependent work grows. Keep required safety and recovery.
- Mocks cannot settle an uncertain external contract.
- No evidence available: bound the affected investment and continue independent work within your delegation. Surface significant trade-offs outside it.
- Design-only scope: propose the check and what its result would change, unless execution is already authorized.
- Keep executed evidence apart from validation plans.

**Plan increments around working paths and stable contracts.**

- Size them by coupling, new mechanisms, reversibility and verification effort, not item count.
- Include compatibility, migration, rollout and recovery where users or data are affected.
- Separate enabling work from delivered outcomes. Invent no supporting features.

**Review when it matters.** Standalone design or plan review, or a high-impact handoff: read [design review](references/design-review.md).

- Check comprehension outside the authoring context.
- Verify the existing components and interfaces the plan relies on.
- Connect guarantees to acceptance.
- After material fixes, reassess fit, simplicity and contradictions.
- No review pipeline or approval ceremony is required.

## Make it operable and recoverable
- Plan owner-initiated release compilation, publishing and deployment by default. Prepare settings, profiles and commands.
- Produce artifacts only within explicit authority. An explicit build request covers that build, not deployment.
- Relational persistence, schema or migrations: read [relational backends](references/access-and-data-standards.md#relational-backends).

## Hand over so it can be challenged
**The reader is being asked to accept choices that may be expensive to undo.** They will read in a hurry and may stop early.

- Lead with the recommended solution, why, which quality wins when they conflict, and its material trade-offs.
- Then what they must decide, and what is hard to reverse once built.
- Put your reading of their words up for challenge: where another reading would change the design, show what happens in a concrete case and ask.
- Say what is assumed, on defaults or not yet tested where it affects the recommendation, their decisions or what is hard to reverse.

A hurried reader takes in about 100 words before stopping, so hold the opening to that. Shorten a warning or a decision they owe rather than move it down.

**Below the opening, the design stays complete,** easy to scan:

- Labeled facts: decision, guarantee and enforcing boundary, evidence, open risk.
- Genuine alternatives and their material trade-offs in a short table. A critical flow or ownership in a diagram when clearer.
- Prose for failure behavior and why the recommendation fits.
- Reuse authoritative project records. Link requirements instead of copying them into a new dossier.

## Record and close
- Record each structural decision as an ADR and link it from the design.
- Keep unresolved risks with their revisit conditions.
- Projects with automatic context maintenance: update accepted technical decisions and provisional risks before handoff. Keep each workstream's next action distinct from shipped behavior.

**Finish when** the scoped approach is coherent, structural and costly choices are resolved or precisely bounded, and implementers know what to build and how to prove it.

State any blocker and the work it affects. When a concrete gap needs requirements, prototype, implementation or independent-verification expertise, name the gap and why. The agent decides whether to bring it in.
