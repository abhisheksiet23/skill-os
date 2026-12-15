---
name: app-prototype
description: Design and build an inspectable, high-fidelity software prototype with realistic content, interactions and states. Use to resolve material application UX before production implementation; skip backend-only work and contained corrections to an established design.
---

# App Prototype

**Work out the design with the owner, then prove it with a realistic, clickable prototype** that they can react to and the frontend implementer can build from, before production code exists.

- Anyone can produce a tidy screen. The value is in settling what the screen is for before drawing it, and in finding what is wrong after.
- Cover every workflow in the agreed scope, starting with the one that carries the biggest UX risk.
- Inspect the result where it runs and hand over the prototype, its workflow coverage, what you observed and the design direction to keep.
- The prototype proves the experience, not production behavior.

## Terms
- **Hardest decision:** the user decision most likely to be misunderstood or costly to get wrong.
- **Representative path:** the smallest path through the journey that exposes the hardest decision. It is built first. It is not the finished prototype.
- **Workflow:** one way an actor starts toward a goal and reaches an outcome, including its alternatives, failures and recovery.
- **Coverage map:** the list of every in-scope workflow and branch, with what the prototype shows for each.
- **Inspected:** run where the prototype runs (a browser for web, otherwise the simulator, emulator or device its format targets), exercised, and the actual output examined.
  - A saved screenshot nobody examined, or source reading, is not inspection.
- **Design artifacts:** the project's existing design records, such as design-system notes, tokens and handoff notes.
- **Simulated:** data or an operation with no production backing.
- **Content priority:** everything a screen could show, ranked by what the person needs most.
- **Job and journey:** what the user is trying to get done, and the stages they pass through to do it. Each carries an evidence label: owner-stated, observed or inferred.

## Always
1. Inspect what you build where it runs, a browser for web. States, viewports and devices you did not see stay unverified.
2. Label simulated data and operations. A prototype never proves production integration, durable recovery, server enforcement or user comprehension.
3. Keep accepted behavior. Record a gap or a better interaction as a proposal, and do not change accepted behavior silently.
4. Preserve existing identity and settled designs unless redesign is authorized.
5. Honor existing approval and delegated design authority. Never infer a reserved owner approval from silence.
6. Cover every in-scope workflow. Only the owner narrows coverage. Never present a partial prototype as complete.

## Lead the design with the owner
**A finished picture is hard to judge. A small question is easy.** When the design is open, settle it with the owner one decision at a time, while changing it is still free.

- Ask what would change the design and only the owner can know. One question at a time, answerable in a line.
- Take a position in each: what you would do, why, and what the other choice costs. Argue it, then accept their call.
- Their correction usually reveals more than their answer. Carry it into everything after it.

Each of these narrows the next:

1. **The activity.** What the person is doing as a whole, when and for how long. Name the activity, not the record on screen: planning a week, not editing a shift.
2. **Content priority.** Rank everything the screen could show and have the owner confirm it. It decides what gets room, what waits behind a tap and what goes.
3. **Places and moves.** What places the product has, what each is called and how the person gets between them. A screen that exists only to lead to another should justify itself.
4. **Something real to react to.** Show two or three products doing the same job, seen at the target width, with what works and fails in each. A reaction to a real thing says more than "clean" or "calm". Take the reason behind what works, not the look.
5. **Rough first.** Real content, narrowest screen, no color. When comparing, change one thing, so the answer is unambiguous.
   - Layout still open: show two or three rough versions that differ in how the screen works, with the same task and data. Do this on the representative path, before expanding. Check each for faults, then the owner chooses by eye and may combine them. Build them with the cheapest separate calls that can do them well, otherwise in the session.
6. **Look.** Add color and refine type once the structure holds. For a new direction, start from a reasoned choice. If the owner will judge it and it is still open, show it two or three ways. Restyle the chosen layout directly instead of generating it again.

- Skip what records, a design system or the owner already settled. A contained change needs none of this.
- Owner wants to see something first, is unavailable or has delegated the design: go ahead on your positions, mark them "on defaults" and list them. Silence is never a yes.

## Choose what the prototype must resolve
Start from the brief, intended behavior, constraints and design system, whoever wrote them.

Inputs:
- Adequate briefs and existing journeys are enough. A formal specification is not required, and missing records from earlier work are not missing requirements.
- Use-case specification, when one exists: choose journeys and states from its actor goals, selected flows, alternatives, shared rules and done-checks.
- Analysis findings: consult for the problem, rationale and open choices.
- Owner brief, if one exists: link the decisions (D-n) and facts (N-n) the prototype touches. A flow resting on a recommended default the owner has not confirmed is marked "on defaults", and its prototype is provisional.
- Job and journey: the primary lens for choosing the path. When absent and the UX is material, derive a provisional one from the brief and label each part inferred.
- Unstated business rules, such as limits, windows and thresholds, are open facts. Mark them simulated and list them in the handoff.
- Existing evidence: reuse settled behavior and design evidence. Retrieve only the journey, component and state details the open question needs.

Scope:
- Identify the user's journey, important decisions and hardest decision.
- Take the scope boundary from accepted records and the request. Anything beyond it is a proposal: mark it in the prototype and the handoff. It never replaces an in-scope workflow.
- Include every surface the user works through. When the accepted deliverable is a command, report, file, message or notification, prototype that surface. A screen does not stand in for it.
- Write the coverage map before building (see Map the workflows).
- Prototype the representative path first and inspect it. Then complete the rest of the map. Defer polish, not coverage.
- Design structure and wording together, from real content. Arrange information around the user's task, not the database. Reconsider a confusing flow before polishing it.
- Read [experience craft](references/experience.md) to select and inspect the hardest decision before expanding material design.
- Read [microcopy craft](references/microcopy.md) for every user-visible state string: error, empty, confirmation, permission, restricted and unknown outcome.

Direction:
- Existing identity: keep it. Redesign only when authorized.
- Fix concrete typography, spacing, color, surface, shape, icons, layout and interaction choices.
- No existing design system or tokens, a new direction or a material visual change: read [visual system](references/visual-system.md).
  - Find the direction from the person, the moment and the shape of the work before choosing color and type.
- Use mature controls where they represent difficult interactions accurately.

## Map the workflows
Sources: each use case's goals, flows, alternatives, shared rules and done-checks. Without a specification, derive workflows from the brief and job, and label them inferred.

For each actor goal, check which of these apply:
- Start: setup, first use, entry and preconditions.
- Success: the main flow and each accepted alternative.
- Stops: validation, permission, empty result, each distinct failure source, partial completion and cancellation.
- After: recovery, retry, undo, rerun, resume and the output the user keeps or passes on.

Give each row one status:

| Status | Meaning |
| --- | --- |
| Shown | Reachable in the prototype and exercised |
| Shared | Same user-visible behavior as a named Shown row. State why nothing differs |
| Blocked | An open decision or missing fact prevents it. Name it, and show everything it does not affect |
| Excluded | The owner narrowed it out, or an accepted record puts it outside scope. Cite which |

- Effort, time, "secondary" and "the main path is enough" are not reasons to leave a row out.
- Coverage does not require a screen per row. States can share screens and be reached through prototype controls.
- Sample data must be able to produce every example and expected result that a done-check names.
- Owner asks to explore one question only: map the workflows, build that question and mark the other rows Excluded at the owner's request.
- A row found during building or review joins the map.

## Choose components
Inspect the project's component catalog, design-system guidance, tokens and representative screens before inventing controls.

- Existing system: keep adequate accepted designs and suitable components, with their supported variants and conventions.
- Verification: check that a component's semantics, variants, responsive behavior and extension points fit the journey. Check package dependencies too.
- No adequate system: prefer an established library that fits the stack, accessibility needs and visual direction. This preference does not authorize package installation or framework migration.
- Reuse: use the library directly when practical.
- Prototype format cannot use the components: reproduce enough of the visual and interaction contract to make implementation credible. Record the recognizable mapping or deliberate deviation in design artifacts.
- Review scope: build no review around component states that do not exist.
- Data controls: sorting, filtering and paging need real behavior within the component's documented limits. A static table needs no grid dependency.
- Uncertain pattern: when guidance could change an interaction-pattern choice, read [component selection](references/component-selection.md).
- Component-selection suggestions are hypotheses. They are not an allowed-component list and not a reason to reopen settled choices.
- No approval and no separate catalog artifact is required to reuse, compose, extend or create a component for task fit. Keep required behavior and accessibility.
- A component catalog must not dictate a poor journey.
- Reference unreadable: report the broken link and continue from the task and design evidence. Do not claim to have consulted it.

## Build the evidence
Build more than the happy screen.

- Format: browser-inspectable HTML/CSS/JS, or the project's suitable prototype format.
- Separation: keep prototype changes apart from production code.
- Scaffolding: keep controls for simulated conditions out of the product's viewport, collapsed or docked at the edge. They must not hide the design. Product text never mentions them.
- Content integrity: content that carries authority, such as scripture, law, medicine or prices, comes from a named source or is plainly placeholder. A prototype must not lend credibility to invented material.
- States: include realistic density and long content. Include permission, loading, empty, success, validation, error and recovery states that affect the journey.
- Layouts: render narrow, intermediate and wide layouts appropriate to the product.
- Exercise: run every Shown row, keyboard and focus, and recovery.
  - When a failed or cancelled action could cost users work, exercise the highest-risk recovery path as an interaction.
  - Show what remains available and what the user can do next.
- Sequences: also combine actions where state can carry over.
  - Examples: select then filter; cancel or fail then retry; undo then rerun; change an input after results; fail while earlier work exists.
  - Check what is still selected, shown and claimed.
- Commit point: before expanding, write what the user must see to make the hardest decision. Check it on the screen where they commit, with the affected items identified.
- First viewport: on the narrowest relevant layout, inspect how much of the primary content or action is visible before scrolling. Reduce secondary controls that displace it.
- Overlap: toasts, bars, sheets and prototype controls must not cover content or controls at any width. Inspect with them showing.
- Direction: when you chose it, look at the rendered output as [visual system](references/visual-system.md) describes and fix the largest failure.
- Review loop: inspect the actual output, correct visible defects, then inspect again.
- Compare: set the output beside the reference products and the job. Name where yours is harder to scan, heavier or less oriented, and fix the largest gap.
- Measure: check with a script what the environment can measure, such as contrast, tap-target size and focus order. State what you measured and what you did not.

Source readability:
- Put blank lines between logical handlers and UI sections.
- Expand branches, error handling and object literals. Show template nesting and attributes. Separate CSS rules.
- Group cohesive statements. Do not space every line.
- Disposable code and formatter success do not establish readability.
- Generated or minified third-party output is outside this review.

## Have someone else look
**You and the owner shaped it, so both of you are inclined to like it.** Before presenting a new or materially changed screen, ask a critic that has not seen the discussion.

- Give it only the screenshots, one line on the person and the activity, and the content priority.
- Ask for the three worst problems for this person, each with the smallest fix. No praise and no redesign.
- Check each finding yourself, then mark it **new** or **against an owner choice**. The owner decides the second kind. Fix a plain fault.
- Run it once, and again only after a material change.
- Use a separate call that existing authority allows. None available: review it yourself and say that nobody else looked.

## Check completion
Before presenting, compare the finished prototype with the sources again, not only with your own map:
- Every in-scope use case, alternative and done-check has a row, and every row has a status.
- Each Shown row was exercised on the current revision. Source reading does not count.
- Each screen and action traces to accepted behavior or is marked as a proposal.
- Any row without a valid status makes the prototype incomplete. Finish it, or say "incomplete" first and list what remains.

## Hand over so it can be challenged

**The reader is about to approve how people will work.** They will try the prototype in a hurry and may stop reading early.

- Keep the inspectable prototype primary: how to open it comes first, with the one thing to try.
- In that same opening, say whether it is complete, and name every Blocked and Excluded row.
- Put your interpretation up for challenge. Where you assumed a rule, limit or reading of their words that changes what a user can do, say where to see it in the prototype and ask.
- Say what is simulated or unseen where it affects their approval.
- Separate what the owner chose from what rests on your defaults.

A hurried reader takes in about 100 words before stopping, so hold the opening to that. Shorten a warning or a decision they owe rather than move it down.

**Close the slice against the plan.** When this work is one slice of a larger objective, check the request against the slice goal first. If new input does not serve it, file it as a plan line and carry on: Backlog to build, RAIDD to know or decide. Only the owner replaces the goal. Under the opening put the plan's position:

- Done and current, of the total.
- What changed since the last report. Say plainly anything that went backward, such as an earlier "done" that is now stale.
- Work this slice did that the plan does not cover.
- What is left, what waits on others, and the next action.

Where the project keeps a `PLAN.md` with a status script, set states from this slice's evidence and use the script's output. Otherwise write the same facts by hand. Done means the acceptance condition has current evidence against the real target. Owner acceptance stays the owner's.

## Record the revision

- Save the handoff with the project's design artifacts, not only in the reply.

Add compact labeled facts below the opening:

- The job the prototype serves, in one line, with its evidence label.
- Launch.
- The coverage map. In the reply, begin the map with its counts by status; the opening already names every Blocked and Excluded row.
- Key choices, with the reason for those that affect the journey.
- Observed states and viewports.
- Limitations.

Then:
- Comparing states and viewports: a short state, viewport and result table helps.
- Detailed evidence: link it with the actual captured viewport and label full-page or cropped images. Mark superseded evidence that could be mistaken for the current design. Do not narrate every screen.
- Durable direction: save useful tokens, component treatments, icon mapping and direction using project conventions.
- After a change: reuse review evidence for unchanged states and inspect the affected states again.
- Lessons: record pattern-selection lessons from review and later development in the project's design artifacts, even when the original choice was settled.
- Next step: missing behavior that matters may need analysis, while an established direction may support frontend implementation. Name the gap and why. The agent decides whether more expertise changes the result.
