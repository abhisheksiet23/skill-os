# Design guidelines

Draft. Status meanings are in the [README](README.md).

## Notifications

**When:** designing or building anything that shows the messages covered by [functionality](functionality.md#notifications).

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| DES-NOTIF-01 | A very brief message stays about 5 seconds and pauses while hovered or focused | Time it; hover and focus it | Accepted (owner, 2026-12-23) |
| DES-NOTIF-02 | On-screen messages are announced to assistive technology without taking focus | Run a screen reader | Proposed (WCAG 4.1.3 already requires this) |
| DES-NOTIF-03 | History opens from one consistent place with an unread count, newest first, unread visibly marked | Inspect the rendered history | Accepted (owner, 2026-12-23) |

Placement, stacking and mobile behavior are undecided. The benchmark did not view any application.

## Record screens

**When:** a screen is about one person or thing.

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| DES-REC-01 | The header names the person or thing the record is about, not only its IDs | Read the header alone | Proposed |

Evidence: one candidate screen the owner supplied, 2026-12-22.
