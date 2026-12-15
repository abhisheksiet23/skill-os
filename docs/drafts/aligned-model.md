# Aligned model: Product Management, PMBOK 6, Scrum and XP in one flow (draft for owner review)

**Status:** draft, nothing built. Revised 2026-12-15 after your direction: PMBOK 6 is the project-management base, Scrum fills the rest, XP comes from reputed unofficial sources. Replaces the continuity design as the base.

## Decision for you (read this first)

**Finding:** PMBOK 6 already has what we lack, under other names. Its Control Quality (verified) and Validate Scope (accepted) are our Built and Done. Its Perform Integrated Change Control is our input gate. Its logs are our ledger. Our one real gap is that nothing carries a result back to the opportunity (Product Book: assess, then move on, iterate or sunset).
**Proposal:** three levels with three rules: opportunities (hypotheses judged by evidence), items (ordered deliverables with acceptance) and tasks (steps inside a slice, thrown away after it). New input is classified, and cannot replace the slice goal unless you cancel it.
**You decide:** approve this as the base for the PLAN.md redesign.
**Read the limits:** the PMBOK 6 content below is from my knowledge, not read this round. Every PMBOK source I could reach was blocked or lacked the text. Scrum and XP points are source-read.

## Source status

| Claim | Source | Status |
|---|---|---|
| Product Goal, Sprint Goal, Definition of Done; nothing may endanger the Sprint Goal; only the Product Owner cancels; one ordered backlog, one Product Owner; work broken to a day or less; no WIP limit (that is Kanban) | Scrum Guide 2020 | Read on the page |
| Outcome, then opportunity, then solution, then assumption tests; one outcome and one small opportunity at a time; log tests with success criteria | Product Talk | Read |
| Life cycle find, design, build, share, assess; never change a committed sprint backlog; recommendation triage | Your Product Book skill | Read locally |
| Customer "sets the priorities, and steers the project"; programmers estimate; release plan revised regularly; "a feature story was completed, or it was not"; stories are reminders for a conversation; tasks are the programmers' breakdown; customer can cancel if progress is insufficient | Ron Jeffries (ronjeffries.com), James Shore (jamesshore.com) | Read |
| New requirements arriving at an iteration meeting are planned for the next iteration; customer always available; small releases every few weeks | Wikipedia, Extreme programming | Read |
| Slack: about 10 hours per iteration to stabilise capacity (page calls it illustrative); capacity feedback loop | James Shore | Read |
| "Add a story only by removing one of equal size"; "yesterday's weather"; charts | c2 wiki unreadable, extremeprogramming.org certificate error | **Not found.** Drop these claims |
| PMBOK 6: 5 process groups, 10 knowledge areas, 49 processes; logs; baselines; change control | Wikipedia confirms only 5, 10 and 49 and that agile guidance was added; PMI, simplilearn, projectmanager.com and the archive all blocked or 404 | **Counts confirmed; the process detail below is from my knowledge, not verified** |

## PMBOK 6 as the base: what we use and why

PMBOK 6 groups: Initiating, Planning, Executing, Monitoring and Controlling, Closing. Ten areas: Integration, Scope, Schedule, Cost, Quality, Resource, Communications, Risk, Procurement, Stakeholder. Tailoring is allowed, so we adopt the processes that answer your pains and mark the rest not applicable.

| PMBOK 6 process (area) | Our mechanism | Fixes which pain |
|---|---|---|
| Develop Project Charter (Integration) | Outcome, success metric, owner, constraints at the top of PLAN.md | Returning after weeks: the first thing read |
| Develop Project Management Plan, baselines (Integration) | Scope baseline = items with acceptance; schedule baseline = forecast from recorded slices | Losing track of the whole |
| Direct and Manage Project Work; Manage Project Knowledge (Integration) | A slice against a slice goal; knowledge kept in the ledger, not in chat | Agents lose context |
| Monitor and Control Project Work (Integration) | The plan script's status: actual against plan, variances, changes since last report | Tasks lose track unnoticed |
| Perform Integrated Change Control (Integration) | Input classification: every change is reviewed against all constraints, approved or refused, logged in the change log | Redirects from recent input |
| Collect Requirements, Define Scope, Create WBS (Scope) | Opportunities become items; the WBS is the one-level items list | Missing work |
| Control Quality then Validate Scope (Quality, Scope) | **Built** = verified by checks; **Done** = acceptance evidenced; **accepted** = owner formally accepts | Mock results called done |
| Control Scope (Scope) | Unplanned work and stale detection | Scope creep, silent drift |
| Develop Schedule, Control Schedule (Schedule) | Dependencies and forecast from recorded slices only | Dates from hope |
| Identify, Monitor Risks (Risk) | Risk register: unproven assumptions, stale proofs | Surprises |
| Identify, Manage Stakeholder Engagement (Stakeholder) | Waiting column and open decisions with age | Work stalls on others |
| Close Project or Phase, lessons learned register (Integration) | Slice and phase close, with results written back to the opportunity | The gap we have today |
| Not applicable here: Procurement (the toolkit never purchases); Cost beyond AI and tool spend; Acquire and Develop Team; formal Communications plan beyond the owner report | | |

PMBOK 6 registers and logs we adopt, kept as sections of PLAN.md rather than separate files: change log, issue log, assumption log, risk register, decision log (owner decisions), lessons learned register. Each entry has an id, date, status and owner.

## Scrum fills what PMBOK 6 leaves open

PMBOK 6 says what to control, not how to run short cycles. Scrum supplies that: the **slice** is a sprint. The **slice goal** is the Sprint Goal, a commitment that nothing may endanger, renegotiable only with the owner (our Product Owner), cancelled only by the owner. The **items list** is the Product Backlog: one ordered list, one owner. The **Definition of Done** is a standing checklist (checks pass, no mock-only proof, acceptance evidenced). The **slice close** is the Sprint Review and retrospective: inspect the increment, adjust the backlog, write down what to change.

## XP fills the engineering practice and the planning split

- **Priority and estimate are separate roles.** The owner sets priority; the agent estimates. This is Ron Jeffries' customer and programmers split, and it matches the owner-orders, agent-sizes rule already in the plan.
- **Stories are conversations; tasks belong to the builder.** An item is a story: a reminder of an outcome with an acceptance test. Tasks are the agent's breakdown and stay out of the ledger.
- **Mid-iteration input waits.** XP plans new requirements for the next iteration, which agrees with Scrum and gives us a firm default: new input is filed and waits unless the owner cancels the slice goal.
- **Release plan revised, iteration plan fixed.** The plan is regularly revised at slice boundaries; inside a slice only the goal-preserving tasks change.
- **Acceptance tests first, small frequent integration.** An item's acceptance condition is written before building, and Done is "completed, or it was not".
- **Slack.** Shore recommends planned slack so capacity stays stable. Our slices should leave room for the corrections that checks reveal, rather than counting them as scope growth.
- **Customer available.** XP assumes it. We cannot, so unavailable owner decisions are logged with age, and the agent proceeds only on items not waiting for them.

## Product Management on top

Opportunities live in PLAN.md as hypotheses with a success metric, evidence and assumptions to test, one outcome at a time and one small opportunity in progress (Product Talk), ranked by the owner with effort left out until solutions are compared. When a release or slice finishes, the result is written back: **move on, iterate or sunset** (Product Book). That closes the loop PMBOK 6 treats as benefits realisation.

## Three levels, three rules

| Level | Unit | Ordered by | Work limit | Done means | Lives in |
|---|---|---|---|---|---|
| Opportunity | Hypothesis, evidence, success metric, assumptions | Owner, on evidence | One outcome, one small opportunity | Validated, rejected or parked with test results | PLAN.md |
| Item | Deliverable with acceptance condition (PMBOK work package, XP story) | Owner orders; agent sizes | One or two active | Acceptance evidenced; owner accepts | PLAN.md |
| Task | Step of a day or less | Agent | Inside the slice | Finished or discarded at slice end | Agent's working list only |

A task left at slice end becomes an item or is dropped, and the report says which.

## How new input is classified (integrated change control)

Before acting on a request the agent states one of:
1. **New opportunity:** filed as a hypothesis; ranked at the next review; not in the current slice.
2. **Change to an item:** change request. State what it displaces (scope, time, cost, quality, risk), log it, then add or reorder.
3. **Task inside the slice:** do it if it does not endanger the slice goal.
4. **Answer to a decision:** close it in the decision log.
5. **Cancel the slice goal:** only the owner, and the agent records why.

Input is welcome and always filed, but cannot silently displace the goal.

## Returning after weeks

Read in this order, which `resume` will print: charter (outcome, metric); opportunity status and stale assumptions; slice goal and last working increment; last review's notes and lessons; open decisions with age; top of the backlog. After a long gap, re-check assumptions and every Done claim first.

## What carries over

Kept: evidence-bound Done, stale detection, Built, waiting column, plan script. Added: charter block, logs, opportunity ledger, slice goal, Definition of Done, result written back to the opportunity, tasks kept out of the ledger. Dropped: Critical/Normal flag, separate Inbox.

## Risks and limits

- **PMBOK 6 detail is unverified.** The process names and logs are from my knowledge. Check them against your copy before we cite them in a skill.
- **Ceremony.** Contained fixes need none of this; tailoring is allowed.
- **Naming.** Using PMBOK terms (change log, WBS) with Scrum terms (slice goal, backlog) must stay consistent in the skill; one glossary line each.
- **No evidence yet for any 100x claim.** Measures needed: owner minutes per accepted outcome, decision latency, intent misses, rework.

## Next steps
1. Your approval of the model; optionally, a PMBOK 6 process list or page text so I can verify the mapping.
2. Draft the PLAN.md format: Charter, Opportunities, Items, Logs, Slices.
3. Rederive the script commands (`resume`, slice goal, classification check) and the compiled skill rewrite.
4. Cheap probes and one live run, including a request that tries to replace the slice goal.
