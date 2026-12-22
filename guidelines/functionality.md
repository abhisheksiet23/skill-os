# Functionality guidelines

Draft. Status meanings are in the [README](README.md).

## Notifications

**When:** a web application tells the user the outcome of an action or an event.

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| NFR-NOTIF-01 | Support three routes: normal on-screen display, very brief display, and straight to history with no interruption. Messages state the actual outcome and keep uncertainty where confirmation is unavailable | Trigger each route; trigger an unconfirmed outcome and read the wording | Required (owner) |
| NFR-NOTIF-02 | A user-accessible history includes the notifications routed there without display | Find a history-only message in the history | Required (owner) |
| FUN-NOTIF-03 | History also keeps every message shown on screen | A dismissed message can be found again | Proposed |
| FUN-NOTIF-04 | Very brief display is for routine success only | No error, warning or action uses it | Proposed |
| FUN-NOTIF-05 | Errors, warnings and messages with actions stay until dismissed | Wait past the brief duration | Proposed |
| FUN-NOTIF-06 | History is stored against the user, not the session, and is shown at next sign-in | Sign out with an unconfirmed outcome, sign in, find it | Proposed |
| FUN-NOTIF-07 | Users see only their own history; access is rechecked before showing linked content | Remove access, then open an old notification | Proposed |
| FUN-NOTIF-08 | History offers read/unread and clear, with no user hard delete | Clear a message; the record remains in the system | Proposed |
| FUN-NOTIF-09 | Each application sets a retention age; 90 days unless it decides otherwise | Read the configured value and test expiry | Proposed |

Evidence for the proposals: [benchmark](../docs/notification-benchmark.md).

## Records that move through stages

**When:** an application shows one record that waits on people or offers actions. Settle the data it needs during requirements and service contracts, not at screen building.

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| FUN-REC-01 | A waiting record says who it is waiting on, to do what, and since when | Open a waiting record signed in as someone who is not the next actor | Proposed |
| FUN-REC-02 | An unavailable action shows its reason as text, not only on hover | Read the screen with an action unavailable | Proposed |

Evidence: one candidate screen the owner supplied, 2026-12-22.
