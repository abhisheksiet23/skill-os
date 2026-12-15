# Method fit: what PMP, Scrum and XP already solve for us (draft for owner review)

**Status:** draft study, nothing built. Written 2026-12-15 from my knowledge of the PMBOK Guide (6th and 7th editions), the Scrum Guide (2020) and Extreme Programming (Beck). I have not re-read the sources for this draft; checking them is step 1 below.

**Source check, 2026-12-15 (see [aligned-model.md](aligned-model.md)):** the Scrum Guide 2020 claims below were confirmed on the page, except that Scrum sets no WIP limit (that is Kanban). These XP statements are **unverified**, because the XP site was unreachable: "add a story only by removing one of equal size", "yesterday's weather", stand-up and charts, and the unavailable-customer rule. The PMBOK statements are unverified, and an 8th edition (2025) exists that this draft did not use.

## Decision for you (read this first)

**Finding:** the three things you lose (the thread after a gap, direction mid-run, critical waiting work) are exactly what these methods were built for. Most of what I drafted in the continuity design already exists in them, in better-tested form. Several things I left out matter more than what I put in: a **single ordered backlog**, a **fixed goal per slice that new input cannot silently replace**, a **shared definition of done**, a **work-in-progress limit**, and **tests as the written memory of the project**.
**Recommendation:** use Scrum as the backbone, XP for how the agent builds, and PMP only for baselines, logs and gates where the stakes justify them. Re-derive the continuity design from them instead of keeping my version.
**You decide:** approve a source-checked read of the three before we redesign. Cost is reading time, not code.

## What each method is for

| Method | Core idea | Its answer to losing the thread |
|---|---|---|
| Scrum | Short fixed slices (sprints) toward a stated goal; one ordered list of everything wanted; inspect and adapt on a rhythm | Product Goal and one ordered Product Backlog; Sprint Goal that nobody changes mid-sprint; a Review and Retrospective at the end of every sprint |
| XP | Small, always-working increments, with the customer present and tests as the specification | Stories on cards as external memory; customer-written acceptance tests; continuous integration; small releases; visible charts; collective ownership |
| PMP | Plan against baselines, log everything that can change, control change formally, review at gates | Project management plan with baselines; issue, risk, assumption, decision and change logs; integrated change control; lessons-learned register; phase-gate reviews |

## The three pains against the mechanisms

| Pain | Scrum | XP | PMP |
|---|---|---|---|
| Cold return after weeks | Product Goal; backlog ordered by value; last Increment is working and inspectable; Review notes record what was agreed | Tests still pass and describe behaviour; stories say what was promised; small releases mean the last state always runs | Plan and baselines show intended against actual; lessons-learned and decision logs; gate review re-confirms the goal before resuming |
| Drift to recent input | The Sprint Goal is a commitment. New requests go to the backlog and are ordered by the Product Owner, not into the running sprint. Only the Product Owner can cancel a sprint. Daily re-check against the goal | Planning Game: the customer sets priority. Mid-iteration, add a story only by removing one of equal size | Integrated change control: every change is assessed for scope, time, cost, quality and risk, then approved and re-baselined |
| Critical work waiting, especially owner decisions | Impediments are raised openly every day and removed; the Product Owner owns ordering and must be reachable | An on-site customer who answers questions the same day; a team that cannot get answers stops and says so | Issue log with owner and due date; escalation path; action-item follow-up |

## How we work today against them

| Mechanism | Have | Gap |
|---|---|---|
| One ordered backlog | Partly: items in a table | No order meaning priority; my Critical/Normal flag is weaker than a strict order |
| Goal per slice, protected from new input | No | Nothing says what this slice is for, or that new requests wait |
| Definition of done (shared) | Per-item acceptance only | No project-wide bar for what "done" always includes |
| Review at slice end with the owner | Footer in the report | One-way report; no explicit accept or adjust step |
| Retrospective | Session assessment | Not linked to changing how the next slice runs |
| WIP limit | No | Nothing stops starting new work while critical work is open |
| Change control | Partly: new item rule, unplanned-work list | No assessment of what a change displaces; no baseline |
| Decision and issue log with owner and date | Notes in `waiting` | No age, no due date, no escalation |
| Tests as specification, run every slice | Per-agent habit | Not required by the skills |
| Information radiator | Footer text | No standing view the owner can open any time |
| Velocity from actuals (yesterday's weather) | No | Nothing recorded per slice |
| Lessons learned | Sanitised lessons policy | Not tied to the next slice |

## What changes when the team is AI plus one owner

- **Timeboxes shrink.** A slice is hours, not weeks. The goal and review matter more than the length.
- **The Product Owner is you, and you are often absent.** XP's on-site customer assumption breaks. This is where defaults and a delegation envelope earn their place, as a way to keep working when the customer is away, not as new inventions.
- **No daily meeting.** Its job, re-anchoring to the goal, moves to the start of every session.
- **Collective ownership is free and strong.** Any session can pick up any file, if the repo holds the memory.
- **XP's test practices fit agents unusually well.** Tests written first are a written, executable memory that cannot drift with the conversation.
- **Self-managing, sustainable pace, pairing** do not apply as written.

## Synthesis to test

1. **Slice = sprint.** Each slice has one stated goal. New input during a slice goes to the backlog and is ordered, unless you cancel the slice's goal explicitly.
2. **One ordered backlog** replaces Critical/Normal flags. The top of the list is what is next.
3. **Definition of done** is stated once per project and applies to every item, alongside each item's own acceptance.
4. **Slice review is two-way:** the report lists what is done, what is not, and what you are asked to accept or reorder.
5. **WIP limit:** at most one or two items active. Starting another means finishing or parking one, visibly.
6. **Decision log** with owner, date raised, and due date; escalation is the re-entry brief.
7. **Tests first, run every slice** (XP), with the plan's proof pointing at them.
8. **Record per-slice actuals** so later slices can be forecast (yesterday's weather).
9. **PMP baselines and gates** only when the project's stakes warrant: capture the baseline at start, show variance, and hold a gate review before resuming after a long gap.

Kept from earlier work: the evidence-bound Done, stale detection, the Built state. Reframed: the footer becomes the Sprint Review report; the re-entry brief is built from the Product Goal, the last Increment and the Review notes. Dropped for now: the Critical/Normal flag, the separate Inbox, a bespoke neglect score. Aging and WIP replace them.

## Limits of this draft

- Written from memory of the sources. Wording and mechanisms must be checked before we claim to follow them.
- Scrum is one framework among several; Kanban's WIP limits and aging charts are borrowed here without a full study.
- PMBOK 6 (process-based) and 7 (principle-based) differ; I used both loosely.
- Following Scrum's names does not make an AI-and-one-owner project Scrum. We adopt the mechanisms, and we test that they work in this setting.

## Next steps
1. Source-checked read of the Scrum Guide 2020, a short XP reference and the PMBOK 7 principle text, noting exactly which statements we rely on.
2. Re-derive the design from the confirmed mechanisms, replacing the continuity draft.
3. Then cheap probes and a live run as before, with one added: a mid-slice request that tries to replace the slice goal.
