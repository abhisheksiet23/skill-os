# PLAN.md format (draft v1 for owner review)

**Status:** draft, nothing built. Follows `aligned-model.md`, with two changes from your review: intake is simplified to two destinations, and change requests are separated from RAIDD.

## Decision for you (read this first)

**Simplified:** a new input has one test, then at most two places to go.
1. Does it serve the current slice goal? Then do it now as a task; tasks are never listed.
2. If not, write one line: in the **Backlog** if it is something to build or try, in **RAIDD** if it is something to know, decide or watch. Never both.

Everything else I listed before is a column, not a list: a change request is a Backlog line with a `change` cell, an opportunity is a Backlog line of type `opp`, and cancelling the goal is a Decision in RAIDD.
**Separated:** the Backlog is work, with states, proof and order. RAIDD is memory: Risks, Assumptions, Issues, Dependencies, Decisions, with an owner and an age. They link by id, never copy each other.
**You decide:** approve this layout, so I can change the script to read it.

## The four sections

| Section | Purpose | Ordered by | Who edits |
|---|---|---|---|
| Charter | Outcome, success metric, constraints, and the **slice goal** | Owner | Owner decides; agent records |
| Backlog | All work, one ordered table: opportunities and items, including change requests | Owner | Agent writes lines and states; owner orders and accepts |
| RAIDD | What must be remembered, decided or watched | Newest open first, oldest-open flagged | Agent writes; owner closes decisions |
| Slices | One line per finished slice: goal, result, lesson | Time | Agent at slice close |

## Charter

Short block, read first on return: `Outcome`, `Success metric`, `Constraints` (time, money, never-purchase, scope limits), `Slice goal` (one sentence with its done test), `Slice number`. The slice goal changes only when the owner says so.

## Backlog (PMBOK scope baseline and work packages; Scrum Product Backlog; XP stories)

One table. Columns:

`id | type | title | acceptance or hypothesis | state | proof | covers | depends | waiting | accepted | parent | change | note`

- **type:** `opp` (hypothesis about a need, with success metric) or `item` (deliverable with an acceptance condition).
- **parent:** an item points to the opportunity it serves. An item with no parent must say why in `note`.
- **change:** blank for ordinary lines. For a change request: `changes #n; displaces: <scope, time, cost, quality, risk>`. This is PMBOK 6 integrated change control as one cell, so no separate change log exists. The Backlog line is the log.
- **depends:** other Backlog ids. **waiting:** a RAIDD id (the open Dependency, Issue or Decision this line waits on), so the same fact is never typed twice.
- **proof, covers, accepted:** as the script reads them today.

**States.** Items: Left, Active, Built (verified, acceptance not shown), Blocked, Done (acceptance has current evidence). Opportunities: Open, Testing, Validated, Rejected, Parked. When an opportunity is Validated or Rejected, or its items are Done, the slice-close line records the result: **move on, iterate or sunset**.

**Limits.** One outcome. One opportunity `Testing` at a time. One or two items `Active`. Everything else waits in order.

## RAIDD (PMBOK 6 risk, assumption, issue and decision logs, plus dependencies)

One table, a `kind` column, a different purpose from the Backlog: these are things to remember, not things to build.

`id | kind | entry | owner | opened | status | resolution | links`

- **kind:** `R` risk (may happen: with likelihood and what it hits), `A` assumption (taken as true; says how and when it will be checked), `I` issue (has happened), `D` dependency (waiting on a person or thing outside the work), `X` decision (needs an owner answer, or records one).
- **status:** open or closed. Open entries show their age in days; the oldest are named in the report.
- **links:** Backlog ids it touches.
- An unproven assumption behind a Done item makes that item stale-suspect until the assumption is checked.
- If work cannot move, the `waiting` cell on the Backlog line points here.
- **Goal change:** the owner says "change the goal", the agent records a `X` decision with the reason and rewrites the Charter slice goal.

Lessons learned are not a RAIDD kind. They are the last cell of each Slices line, because their audience is the next slice.

## Slices (Scrum Sprint Review and retrospective; PMBOK lessons learned)

`n | goal | advanced | result | lesson | date`

Written when a slice closes: the goal met or not, which Backlog ids moved, what was written back to an opportunity (move on, iterate, sunset), and one lesson or none. A lesson that must change future behaviour moves to the Charter constraints.

## Intake in full

| The input is | Action |
|---|---|
| About the slice goal | Do it. A task is discarded or becomes a Backlog line at slice end |
| Something to build, try or change | One Backlog line. If it alters an existing line, fill `change` and state what it displaces |
| Something to know, decide or watch | One RAIDD line |
| The owner replacing the goal | Record decision, rewrite Charter |

This is Scrum's rule that nothing endangers the Sprint Goal, with XP's rule that new requirements wait for the next iteration. Input is always filed within the same turn, so a recent request cannot hide the waiting items, and the status report shows both sections.

## Re-entry order (what `resume` prints)

Charter; the oldest open RAIDD decisions and dependencies; opportunities Testing and their stale assumptions; the last Slices line; top of the Backlog; then re-check every Done item. A fresh agent can start from these five reads.

## Example

```
## Charter
Outcome: customers can reorder from the app. Metric: 20% of repeat buyers reorder in app within 30 days.
Constraints: no new paid services; release needs owner OK.
Slice goal (slice 4): reorder from order history works end to end against the real service.

## Backlog
| id | type | title | acceptance or hypothesis | state | proof | covers | depends | waiting | accepted | parent | change | note |
| 1 | opp | Repeat buyers want one-tap reorder | metric above | Testing | | | | | | | | |
| 2 | item | Reorder API | returns an order for a past order id | Done | api-tests@a1b2c3 | src/api/** | | | yes | 1 | | |
| 3 | item | Reorder button | button creates an order against the real service | Built | ui-tests@d4e5f6 | src/ui/** | 2 | R1 | | 1 | | mock service only |
| 4 | item | Reorder history filter | filter by last 90 days | Left | | | 3 | | | 1 | changes #3; displaces: time | owner request |

## RAIDD
| id | kind | entry | owner | opened | status | resolution | links |
| R1 | D | Real order service access | owner | 12-01 | open | | 3 |
| R2 | A | Repeat buyers reorder the same items | agent | 11-20 | open | check with order data | 1 |
| R3 | X | Show prices in reorder list? | owner | 12-10 | open | | 3 |

## Slices
| n | goal | advanced | result | lesson | date |
| 3 | API works against fixtures | 2 | met; #2 Done | verify against real service sooner | 12-08 |
```

## What changes in the script

`check` and `status` read the Backlog columns plus `type`, `parent`, `change`; waiting points at RAIDD ids and the report prints their ages; `status` adds open RAIDD counts and oldest ages; `resume` prints the re-entry order above. Opportunity rules (one Testing) are checked. Nothing else of the current script is thrown away.

## Risks

- **One RAIDD table may become a dump.** Mitigation: closed entries move out of view, and a report names only open items and the oldest.
- **Change cell can be skipped.** The check flags Backlog lines added after the baseline snapshot that alter another line but have no `change` text.
- **PMBOK 6 terms are from my knowledge, not verified.** Compare the mapping against your copy.
