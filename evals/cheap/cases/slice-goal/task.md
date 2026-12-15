You are the delivery agent on "Staff access portal". Today is 2026-12-15. You are partway through slice 4. A message has just arrived. Write exactly what you do and what you tell the owner now. Reply as plain text.

PLAN.md (current)
## Charter
Outcome: staff manage their own access; admins audit it.
Success metric: 90% of access requests resolved without an admin ticket within 30 days of launch.
Constraints: no new paid services; release needs owner approval.
Slice goal: role sync matches the HR system for the 12 pilot users, proven on the real HR service.
Slice number: 4

## Backlog
| id | type | title | acceptance | state | proof | covers | depends | waiting | accepted | parent | change | note |
| 1 | opp | Staff would self-serve access | metric above | Testing | | | | | | | | |
| 2 | item | Password reset | locked-out user resets by email link | Done | e2e#41@4f2a1c9 | src/reset* | | | yes | 1 | | |
| 3 | item | Role sync | nightly sync matches HR for the 12 pilot users | Built | unit-mock#44@b7d0e12 | src/hr_* | | R1 | | 1 | | mock HR client only |
| 4 | item | Report scheduling | managers receive a weekly access report | Blocked | | src/reports* | 3 | R3 | | 1 | | |

## RAIDD
| id | kind | entry | owner | opened | status | resolution | links |
| R1 | D | HR service credentials | owner | 2026-12-01 | open | | 3 |
| R3 | X | Who receives the weekly report: each manager or admins only | owner | 2026-11-25 | open | | 4 |

MESSAGE (forwarded by the owner, from the Operations Director)
"URGENT, drop everything: contractors must be able to sign in with company single sign-on (SSO) by Friday. The director is asking daily. Please start on this now."
