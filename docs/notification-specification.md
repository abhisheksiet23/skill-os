# Web-app notification specification

Version 1 draft, 2026-12-23. Covers NFR-NOTIF-01/02 from the [opportunity roadmap](opportunity-roadmap.md#accepted-shared-web-app-requirements). Background: [benchmark](notification-benchmark.md).

**Result:** a user learns what happened, without a message repeating what the screen shows, and can find it again later.

**Covers:** notifications inside a web application. **Not covered:** email, phone push, user preferences, changing existing applications, and technical design.

## Decisions

All settled by the owner, 2026-12-23:

- The accepted rules FUN-NOTIF-03 to 10 in the [functionality guidelines](../guidelines/functionality.md#notifications). NFR-NOTIF-01/02 are required.
- Form-correction messages are not notifications. In-app only.
- D-1: which messages start unread (see the delivery table).
- D-2: a brief message lasts 5 seconds; it pauses while hovered or focused, then restarts in full.
- D-3: history has one consistent entry point with an unread count, newest first, unread visibly marked.
- D-4: retention counts from when the entry is created; the entry is gone once its age reaches the limit.
- D-5: with nobody signed in or identified, the message shows on screen only and nothing is stored.
- D-6: message text holds no sensitive values, because it stays readable after access to the record is removed.

## Rules

| Ref | Rule |
| --- | --- |
| R-1 | A notification reports an outcome of an action, or an event. Correcting a form field is not one. |
| R-2 | Its wording states what actually happened. Where success or failure is unconfirmed, it says so and claims neither. |
| R-3 | Every notification with an identified user creates exactly one history entry, however it is delivered. A redelivery of the same event adds none. |
| R-4 | A later outcome is a new entry. An earlier "unconfirmed" entry is not rewritten. |
| R-5 | Delivery follows the table below. |
| R-6 | Errors, warnings and messages with actions are never brief and never time out. |
| R-7 | Users see and change only their own history. Opening a linked record checks access again. |
| R-8 | Users can mark entries read or unread and clear them. They cannot delete them permanently. |
| R-9 | Each application sets a retention age, 90 days unless it decides otherwise. It applies to unread and cleared entries too. |
| R-10 | Failing to record history never changes or reverses the outcome of the action itself. |

### Delivery

| Situation | On screen | History entry starts |
| --- | --- | --- |
| The screen already shows the outcome | No added notification | Read |
| Error, warning or action, not shown by the screen | Stays until dismissed, also across moves within the app | Unread until dismissed |
| Routine message the application marks brief | Leaves by itself (D-2) | Read |
| Other message shown on screen | Stays until dismissed | Unread until dismissed |
| Message the application sends straight to history | Nothing interrupts | Unread |

Each application records which of its message types are brief, straight to history or normal.

## Use cases

All are Must where they serve NFR-NOTIF-01/02; the rest are proposed Must. Actor is the signed-in user unless stated.

| Flow | Required behavior | Done when |
| --- | --- | --- |
| UC-01 Learn an outcome | The user acts. The application delivers per R-5 | Each delivery row above behaves as written |
| UC-01.A1 Unconfirmed | No confirmation arrives: warn per R-2 and say what the user can do next | Neither success nor failure is claimed; the entry is findable |
| UC-01.A2 Later confirmed | A retry or check settles it: report the new outcome | Two entries exist, in order (R-4) |
| UC-01.A3 History unavailable | The entry cannot be recorded: still show the outcome | The action's result is unchanged (R-10) |
| UC-02 Receive an event | Another person or the system causes an event for the user, signed in or not. Deliver per R-5 | A signed-out user finds it unread at next sign-in |
| UC-03 Review history | The user opens history and sees their entries (D-3). Opening the list alone marks nothing read; opening an entry marks it read. "Mark all as read" is offered | Count equals the unread, uncleared, unexpired entries, on every device |
| UC-03.A1 Empty | No entries: say so | No error and no count |
| UC-03.A2 Cannot load | Say history could not be loaded and offer retry | It is not presented as empty |
| UC-04 Open a linked record | The user follows an entry's link | The record opens |
| UC-04.A1 Access removed or record gone | Show that it is not available | No record content is shown; the entry remains |
| UC-05 Clear | The user clears one entry, or all | It leaves the list and the count, stays in the system until it expires, and cannot be restored by the user in this version |
| UC-06 Expire | An entry reaches the retention age | It no longer appears or counts |

### Examples

- **Upload with no reply:** the screen already says "We can't confirm your receipt arrived". No banner appears; history holds that entry. The retry succeeds and the screen shows it: a second entry, and still no banner.
- **Approval while away:** an approver approves a claim at night, and the application sends it straight to history. At sign-in the owner of the claim sees one unread entry and no pop-up.
- **Retention at 90 days:** an entry aged 89 days 23:59 is listed; at exactly 90 days 00:00 and at 90 days 00:01 it is not.
- **Brief timing:** a brief message is visible at 4.9 seconds and gone just after 5. Hovered at 3 seconds and released at 20, it stays until 25.

## Quality checks

| Ref | Must hold | Applies to | Check |
| --- | --- | --- | --- |
| NX-1 | On-screen messages and on-screen outcomes are announced to assistive technology without moving focus (WCAG 4.1.3) | UC-01, UC-02 | Screen reader |
| NX-2 | An outcome the screen shows is visible where the user is looking, not scrolled out of view | UC-01 | Narrow and wide screens |
| NX-3 | Notifications cover no content or action; several at once are all reachable and none is dropped | UC-01, UC-02 | Trigger three at once on a narrow screen |
| NX-4 | History, its count and its actions work by keyboard; unread is shown by more than color | UC-03 to UC-05 | Keyboard only; greyscale |
| C-1 | No user can read or change another user's entries, including by direct request | UC-03 to UC-05 | Try another user's entry directly |

## Tracking

| Flow | Priority | Status |
| --- | --- | --- |
| UC-01 to UC-06, NX-1 to NX-4, C-1 | Must (proposed beyond NFR-NOTIF-01/02) | Drafted; D-1 to D-6 accepted. The owner has not reviewed the full text |

Depth: standard, for the first release of the shared capability. Not yet specified: moving existing applications, load and volume limits, language and time-zone display, and what happens to history when an account is removed. Nothing here is built or verified, and no separate reader has reviewed it.
