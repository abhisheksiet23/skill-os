# Staff access portal

Commit ids below are made up; in a real repo `check` rejects a proof whose commit does not exist.

## Charter

Outcome: staff manage their own access and admins audit it.
Success metric: 90% of access requests resolved without an admin ticket within 30 days of launch.
Constraints: no new paid services; release needs owner approval.
Slice goal: role sync matches the HR system for the 12 pilot users, proven on the real HR service.
Slice number: 4

## Backlog

Ordered by the owner. `opp` is a hypothesis about a need; `item` is a deliverable with an acceptance condition. A change request is an ordinary line whose `change` cell says what it alters and what it displaces.

| id | type | title | acceptance | state | proof | covers | depends | waiting | accepted | parent | change | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | opp | Staff would self-serve access | metric above | Testing | | | | | | | | |
| 2 | item | Password reset | a locked-out user resets by email link | Done | e2e#41@4f2a1c9 | src/reset* | | | yes | 1 | | |
| 3 | item | Audit export | admin downloads a CSV of access events | Done | unit#42@4f2a1c9 | src/export* | | | | 1 | | |
| 4 | item | Role sync | nightly sync matches the HR system for the 12 pilot users | Built | unit-mock#44@b7d0e12 | src/hr_*;db/migrations/* | | R1 | | 1 | | passes on a mock HR client only |
| 5 | item | Report scheduling | managers receive a weekly access report | Blocked | | src/reports* | 4 | R3 | | 1 | | |
| 6 | item | Last-login column | export shows each user's last login | Left | | src/export* | 3 | | | 1 | changes #3; displaces: time | requested by owner in slice 4 |

## RAIDD

R risk, A assumption, I issue, D dependency, X decision. Only open entries are reported; closed entries need a resolution.

| id | kind | entry | owner | opened | status | resolution | links |
|---|---|---|---|---|---|---|---|
| R1 | D | HR service credentials | owner | 2026-12-01 | open | | 4 |
| R2 | A | Admins want the CSV, not a dashboard | agent | 2026-11-20 | open | | 3 |
| R3 | X | Who receives the weekly report: each manager or admins only | owner | 2026-12-10 | open | | 5 |

## Slices

One line per closed slice. The lesson is for the next slice; a lesson that must bind future work moves to the Charter constraints.

| n | goal | advanced | result | lesson | date |
|---|---|---|---|---|---|
| 3 | reset and export against fixtures | 2, 3 | met | check the real service sooner | 2026-12-08 |
