---
name: project-manage
description: Plan, recover and steer project delivery toward accepted outcomes without losing the thread across slices or weeks. Keep one plan checked against evidence: a charter with the slice goal, an ordered backlog of opportunities and items, and RAIDD memory. File new input without letting it displace the goal. Report what is done and what is left after each slice. Forecast dates, risk and AI/tool cost with proportionate governance. This is the default companion for any project, whichever skill started it: use it alongside that skill once the work will take more than one slice, has three or more outcomes, or is resumed after a gap. Also use for substantial delivery planning, project-position questions and material scope/resource trade-offs. Contained corrections need no separate management exercise; keep an already-adopted plan current when the work changes it.
---

# Project Manage

**Help the owner understand where delivery stands and choose the next action that advances the accepted outcome.**

- Maintain a credible relationship between scope, evidence, remaining work, constraints, time and available cost information.
- A useful status view improves visibility; an optimization claim also needs an intervention and an observed result.

**Apply the method at the depth the decision needs.**

- Keep detail that protects quality or avoids rework.
- Fewer documents, words, tokens or questions are not success measures by themselves.
- This skill owns delivery reasoning; the agent selects additional expertise and the project owns its records.

## Recover the outcome before planning the work

Recover the project's objective, accepted scope, success/acceptance conditions, current evidence, decisions and existing plan/tracker.

- Establish the task/workstream and source identities.
- Distinguish missing information from information that is merely dispersed; reconcile contradictions rather than creating a competing plan.
- A standalone status or plan review needs no prior skill invocation or prescribed records.

For application delivery with a use-case specification, use selected flows, priorities, done-checks and linked blockers to form outcome increments and assess coverage against current proof.

- Use analysis findings for value, rationale and unresolved scope, and technical design for dependencies and implementation risk.
- Specified/Built/Verified labels are evidence claims to check, not percentages or automatic owner acceptance.
- Reuse adequate equivalent records when no specification exists.

On material scope expansion or a new route/content path, compare the increment with the smallest accepted complete journey and its outstanding acceptance.

- Distinguish enabling work, requested partial delivery and demonstrated usable outcomes; name the next integration gap.
- When usefulness depends on domain assets such as content or a dataset, relate their readiness and authoritative approval gaps to software readiness using existing domain records.
- Counts or fixture success alone do not establish real-use readiness.
- Honor an explicit owner priority for partial work, keep the remaining journey visible and continue authorized independent work without a new approval gate.
- Contained corrections with unchanged acceptance need no replanning.

Treat an AI-led delivery agent as a combined delivery function, not a simulated hierarchy of PM, analyst, developer and approvers.

- Keep actual owner/client/product decisions and delegated technical authority distinct.
- The agent may verify explicit criteria and make routine implementation/sequence choices within delegation.
- Ask only for unavailable judgment or a material decision outside that authority; a forecast update or reversible choice is not automatically an approval request.
- Preserve existing permissions and accepted spending boundaries.

**Real users, operators, suppliers or authorities remain stakeholders even when absent.**

- Inferred needs are assumptions, not their consent.
- Self-review is not independent assurance; use grounded acceptance expectations, observable evidence and fresh challenge where consequences justify it.
- A second role label or shared-model reviewer does not guarantee independence.

## Keep one plan that survives slices, resumptions and new input

**The recurring failure is losing the thread.** It happens after weeks away, after many slices, or when a recent request pushes critical waiting work out of view. The cure is established practice, applied lightly:

- **PMBOK 6:** baselined scope, integrated change control and logs.
- **Scrum:** a slice goal, and one ordered backlog with one owner.
- **XP:** the owner sets priority and the agent estimates.
- **Product Book:** write each result back to its opportunity.

**Project management is the default for every project.** Whichever skill starts or advances it, the agent also applies this skill, and the starting skill need not mention it. From the second slice of one objective, whenever the work has three or more outcomes, and when resuming a project after a gap, keep a `PLAN.md` in the project (or reuse an equivalent existing record). A single contained correction, a standalone review and a one-off answer need none. Creating or updating the plan is local work in the project's own directory and needs no extra approval; it does not authorize a commit or push. A small project may leave out opportunities and RAIDD until it has something to put in them. Format and example: [assets/PLAN.example.md](assets/PLAN.example.md).

**Four sections**

| Section | Holds | Who decides |
|---|---|---|
| **Charter** | `Outcome`, `Success metric`, `Constraints`, `Slice goal` (one sentence with its done test), `Slice number` | The owner; the agent records |
| **Backlog** | All work, one ordered table: opportunities and items | The owner orders and accepts; the agent writes lines and states |
| **RAIDD** | What must be remembered, decided or watched | The agent writes; the owner closes decisions |
| **Slices** | One line per closed slice: goal, advanced, result, lesson, date | The agent at slice close |

**Backlog** columns: `id | type | title | acceptance | state | proof | covers | depends | waiting | accepted | parent | change | note`.

- `type` is `opp` or `item`. An **opportunity** is a hypothesis about a need with its success metric. An **item** is a deliverable someone can use or see, with an acceptance condition (a story with its acceptance test). Items carry `parent`, the opportunity they serve; an item with no parent says why in `note`.
- Item states: **Left**, **Active**, **Built**, **Blocked**, **Done**.
  - **Built:** code exists and its checks pass, but the acceptance condition is not shown, for example because it ran only against a mock.
  - **Blocked:** it cannot move until someone else acts.
  - **Done:** the acceptance condition has current evidence. It does not mean the owner accepted it: `accepted` is `yes` only when the owner says so, and an owner telling you to call something done does not make its acceptance condition met.
- Opportunity states: **Open**, **Testing**, **Validated**, **Rejected**, **Parked**. Rank opportunities with effort left out until solutions are compared; log each assumption test with its success criterion and result.
- Proof is `label@commit` for a check run against the real target. A mock, fixture or stub run leaves the item Built.
- **Limits:** one outcome; one opportunity Testing; one or two items Active. Everything else waits in order. The script warns past these.
- A **change request** is an ordinary line whose `change` cell reads `changes #n; displaces: <scope, time, cost, quality or risk>`. The line is the change log; there is no other.
- Detail only the next uncertain increment; keep later lines to one. Split an item that cannot be proved in one slice. Over about twelve items, group rather than list. The table is a work breakdown, not a forecast, and a test count is not progress.

**RAIDD** columns: `id | kind | entry | owner | opened | status | resolution | links`. Kinds:

- **R** risk: may happen.
- **A** assumption: taken as true. Say how and when it will be checked.
- **I** issue: has happened. Move a risk here when its trigger fires.
- **D** dependency: waiting on a person or thing outside the work.
- **X** decision: needs an owner answer, or records one.

- RAIDD is memory, not work. It never holds a deliverable, and the Backlog never holds a risk or a question. They link by id: a Backlog line's `waiting` cell names the open RAIDD entry it waits on, so nothing is typed twice.
- Closed entries need a resolution and leave the report. Open entries show their age, and the oldest are named to the owner.
- A Done item that rests on an assumption still open is reported as resting on it. Check the assumption before building on that item.
- Lessons learned are not a RAIDD kind. They go in the Slices line, because the next slice needs them.

**Slice goal and new input.** The slice goal is a commitment. Nothing endangers it, and only the owner replaces or cancels it. Before acting on any new input, ask one question: does it serve the slice goal?

1. **Yes:** do it now as a task. Tasks are the agent's working steps of a day or less. They are never listed. At slice end a leftover task becomes a Backlog line or is dropped, and the report says which.
2. **No:** write one line, in the Backlog if it is something to build, try or change, in RAIDD if it is something to know, decide or watch. Never both. File it in the same turn, so a recent request cannot hide waiting work, then carry on with the goal.
3. **The owner replaces the goal:** record an `X` decision with the reason and rewrite the Charter's slice goal. Do not infer this from a request that merely sounds urgent; ask.

New input is welcome and always filed, and the status report always shows the Backlog and RAIDD together.

**Run the plan script instead of tallying by hand.** [scripts/plan.py](scripts/plan.py) reads the plan and the project's git history.

- `python scripts/plan.py check` rejects a Done item with no proof, no acceptance condition, a proof on a mock or a commit that does not exist; also a bad type, state, parent, change cell, RAIDD kind or `waiting` reference.
- `python scripts/plan.py status` prints the footer. `status --save` records it as the last report. Neither edits the plan otherwise.
- `python scripts/plan.py resume` prints the re-entry brief for a fresh agent or a return after weeks.
- Without git or Python, keep the same sections and say the counts are unchecked.
- The script's counts are the counts. Do not write a different tally.
- It shows an item as **Stale** when a file the item covers changed after its proof. Say so and re-verify before calling it done again.
- It lists changed files that no item covers as **unplanned work**. Resolve each: add an item, extend `covers`, or say why it belongs to none. Work the owner asked for in chat is a new line, added before you report.

**The slice loop**

1. **Before a slice:** confirm the slice goal in the Charter, and name the items it advances. Add missing ones, each with an acceptance condition someone could observe.
2. **During:** file new input by the rule above. Keep tasks in your working list.
3. **After:** set each state from evidence, update RAIDD, run `check`, then `status`, and fix what they raise.
4. **Close the slice:** add its line to Slices (result, one lesson or none). Write the result back to any opportunity it touched: **move on, iterate or sunset**, with the evidence. Propose the next slice goal; the owner confirms or changes it.
5. **Report** with the footer under your opening. Say anything that moved backward in plain words: "Audit export was done; it is now stale, because export dates changed after its tests."
6. **Then save** the report so the next slice compares against it.

**Resuming after a gap.** Run `check`, then `resume`. Read in that order: charter; oldest open decisions, dependencies and issues; opportunities Testing and open assumptions; the last slice; the top of the backlog. Then re-verify every Done claim and every open assumption before building on them. The plan and the evidence decide what is done, not a remembered summary.

The footer, whether printed by the script or written by hand, always holds:

- The slice goal.
- Done and current, of the total items; built but not yet proven, stale, active, blocked and left; accepted by the owner; opportunity counts.
- What changed since the last report, line by line.
- Unplanned work.
- Everything waiting on someone else, whatever its state, and the open RAIDD entries with the oldest ages.
- The next action.

A project may opt in to an end-of-turn hook that only runs `status` read-only, so the footer cannot be forgotten. This skill neither installs nor assumes one.

## Choose controls that change a decision or protect an outcome

**For each proposed control, identify the outcome protected, credible failure, lightest effective action and trigger.**

- Retain it when expected decision/risk benefit justifies execution, upkeep and owner-interruption cost.
- Combine responsibilities; do not create a document, agent or ceremony for each activity.

Apply the following as decision lenses, not a fixed sequence:

- **Outcome and acceptance:** preserve what matters, what is excluded and who can decide completion. The accepted scope, schedule and cost form the baseline; report variance against it. Reopen intent only when evidence or scope changes it.
- **Next path and forecast:** identify useful deliverables, prerequisites, capacity, the critical path (the dependency chain that sets the date) and the next meaningful milestone. Keep committed targets, observed actuals and conditional forecasts distinct.
- **Risk-led investment:** resolve decision-critical assumptions before disproportionate dependent effort or irreversible effects. Continue useful independent work while blocked, within existing authority. Size increments by coupling, new mechanisms and verification burden rather than item count.
- **Evidence-backed completion:** connect important completion claims to accepted conditions and current evidence. Distinguish implemented work, checks performed, unproved boundaries and reserved owner acceptance. The plan's states and the script's checks carry this; add no further status taxonomy.
- **Change control (exceptions and changes):** assess effects across value, scope, schedule, cost, quality and risk before the change is accepted; update affected forecasts and preserve important decisions. A scope change is a plan change: a Backlog line with its `change` cell, never a silent edit. Escalate only when the decision exceeds delegation or needs the owner's judgment.
- **Applied learning:** diagnose the constraint, select a bounded corrective action, predict its effect and inspect the result with quality/scope guardrails. Retain relevant failures and alternative explanations.
- **RAIDD:** kept in the plan's RAIDD section, as defined above. Trigger or date and next action go in the entry; link evidence and the decision's own record.

**Choose the next action by its contribution to the next accepted outcome, not by availability alone.**

- Compare advancing delivery, resolving its driving blocker, reducing high-impact uncertainty and stopping/deferring low-value work.
- Useful independent work can proceed while blocked, but must not become an expanding side backlog that delays the highest-value path.
- Use a short rationale for an important choice, not a ranking ritual for every task.

When several actions compete, use the constraint/action comparisons in [tailoring and assurance](references/tailoring-and-assurance.md). Identify what each action can actually unblock and its observable completion signal; do not replace that reasoning with an arbitrary weighted score.

Compress internal meetings, role handoffs and reporting into direct coordination and decision-useful visibility.

- Adapt resource management to real expertise, access, tools, environments, context and concurrency limits; do not assume unlimited AI capacity.
- Human-team development/appraisal is irrelevant when there is no human delivery team.
- Procurement, quantitative risk analysis, compliance, organizational change and formal assurance activate when actual commitments or consequences require them.
- Fewer participants do not remove external obligations or safety requirements.

When AI execution cost affects the delivery choice, consider an explicit lower-cost model for bounded work with clear inputs and acceptance, within existing delegation and spend authority.

- Keep tiny tasks direct when handoff/review overhead dominates; reserve capable judgment for high-impact uncertainty and visual direction.
- Compare total accepted-outcome effort and cost, including supervision, retries, integration and verification.
- Skills do not select or invoke workers; the agent does.
- Use the model-allocation guidance in [forecasting and cost](references/forecasting-and-cost.md#choose-models-by-the-cost-of-an-accepted-outcome) when this trade-off matters; missing model controls or cost telemetry need not block useful authorized work.

## Explain position, forecast and financial coverage together

For an early roadmap, the plan's items are the roadmap: what, why (the outcome), acceptance as the success measure, next step and done when.

- Link an existing outcome measure instead of restating it.
- Defer schemas, exhaustive test cases and future operating procedures until they affect execution; do not create another document just to relocate speculative detail.
- Keep hypotheses beside the work they inform instead of repeating the plan in a second table.
- Measurement should support decisions without becoming a prerequisite for independent useful work.

Use the existing current view.

- Lead with **Position**, then the footer. Add a compact milestone/path table only where it helps: outcome | current evidence/state | dependency/owner | forecast or next action.
- Include the as-of cutoff (the script prints the commit) and known spend coverage once.
- Keep assumptions and uncertainty beside their figures.
- Link specialist evidence instead of repeating it, omit unsupported percentages, and keep self-assessment out of the owner-facing view.
- A status answer should not require reading a narrative history.

Use [forecasting and cost](references/forecasting-and-cost.md) when estimating dates, reconciling expenditure or evaluating financial/schedule variance.

- A date comes from this project's own observed slices and the open items on the critical path, with a range and its assumptions. With no recorded slices, give none rather than a generic estimate.
- Default financial scope is AI/tool spend unless the project specifies otherwise; human availability and external waiting still affect schedules.
- Report unavailable measurements honestly rather than block unrelated useful work or fabricate totals.

## Keep controls current as delivery changes

When ongoing management is adopted, identify authoritative control sources and the agent's update responsibility in the project's existing instruction map, within authorization.

- **Completing a slice, completing or invalidating a milestone, changing its driving blocker, or accepting a material scope change triggers the plan update and the footer, without waiting for a status request.** The owner sees it at the end of the slice.
- At resumption run `check`, then `resume`: the plan and the evidence decide what is done, not the last summary.
- A bounded factual update to an existing record is usually enough; do not reload the full method or produce a new report for routine work.
- No background monitoring or new approval ceremony is implied.
- Read-only review reports proposed corrections instead of editing records or saving a report.

Inspect management's contribution alongside delivery: time to acceptable outcomes, waiting and rework, owner corrections, quality failures and AI/tool spend where observable.

- Count repeated reads, duplicate entry, unnecessary decisions and ineffective updates as overhead.
- Retain controls whose protection or decision value justifies that effort; simplify optional controls when it does not.
- Preserve explicit owner-adopted obligations.
- Use [tailoring and assurance](references/tailoring-and-assurance.md) for important choices about control intensity or combined responsibilities.

Reuse this evidence for required session assessments in their mapped record, or an existing work report if no destination is mapped.

- Keep self-assessment scores out of the owner-facing current view and avoid a second report solely for scores.
- Unmatched work, token counts and a successful retrospective cannot establish causal savings.

## Hand over so it can be challenged

**The owner reads to decide, in a hurry, and may stop early.**

- Lead with where delivery stands and the next action you recommend.
- Then state what they must decide, what blocks the date or the outcome, and what happens if nothing is done.
- Where you assumed a priority, a date or the meaning of "done" they did not give, show what it changes and ask.
- Keep essential reasons, evidence limits and important constraints, without repeating them across sections.
- Respect an explicit brevity preference.

A hurried owner takes in about 100 words before stopping, so hold the opening to that. Shorten a warning or a decision they owe rather than move it down. The footer follows, then plans, tables and evidence for those who want them, easy to scan.

## Close at the requested delivery boundary

At the requested boundary, reconcile what is accepted, still owed, blocked or changed; identify handover/operational and benefits ownership where applicable, and check each success measure against its evidence or name who will.

- Do not make the owner's acceptance or an external decision on their behalf.
- Report the project position, recommendation, evidence/limits and next useful action, position first.
- Planning or status scope does not authorize implementation, spending, contacting others, deployment or new external access.

**Wording:** be truthful and growth-minded. Say "not yet" where something can still happen, and keep evidence, warnings and results exact.
