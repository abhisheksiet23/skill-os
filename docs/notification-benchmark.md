# Notification benchmark for NFR-NOTIF-01/02

As of 2026-12-22. Input to the shared notification specification, requested by the owner before that work starts. The requirements are in the [opportunity roadmap](opportunity-roadmap.md#accepted-shared-web-app-requirements). Nothing here is an accepted decision.

## Findings

- Transient messages and a revisitable history are a common pairing. Carbon advises a notification center for past notifications; PatternFly says dismissed toasts cannot be recovered and its drawer preserves them.
- Anything urgent, critical or needing action should persist. It should not rely on a timed message or on the drawer alone.
- GitHub's Primer advises against toasts altogether and uses persistent feedback, or none for simple successes.
- A 5-second toast can satisfy WCAG 2.2.1 when the same information is available elsewhere, such as an inbox. This makes history part of the accessibility case for NFR-NOTIF-01.
- Retention differs widely. No common value exists.

## Products

| Product | History | Retention | Triage |
| --- | --- | --- | --- |
| [GitHub](https://docs.github.com/en/subscriptions-and-notifications/concepts/about-notifications) | Inbox | 3 months; saved kept indefinitely | Read/unread, done, save, unsubscribe |
| [Microsoft Teams](https://support.microsoft.com/en-us/office/explore-the-activity-feed-in-microsoft-teams-91c635a1-644a-4c60-9c98-233db3e13a56) | Activity feed | 30 days | Unread filter, mark all read |
| [Linear](https://linear.app/docs/inbox) | Inbox | Cap of 2,000 open; no age limit stated | Read/unread, snooze, delete, unsubscribe |
| [Slack](https://slack.com/help/articles/19693583638803-Get-your-work-done-from-the-Activity-view) * | Activity view | Not established | Clear (still viewable), pause, choose types |
| [Asana](https://help.asana.com/s/article/inbox) * | Inbox | Not established | Archive and restore, bookmarks |
| [AWS console](https://docs.aws.amazon.com/notifications/latest/userguide/what-is-service.html) * | Notifications center behind a bell | Not established | Not established |

\* From search-result summaries; the page was not read.

## Design systems and standards

| Source | What it states |
| --- | --- |
| [Carbon](https://carbondesignsystem.com/components/notification/usage/) | Toasts persist by default and may auto-dismiss after 5 seconds. Actionable and inline notifications do not auto-dismiss. One action each. Use sparingly |
| [Atlassian flag](https://atlassian.design/components/flag/usage) | Never auto-dismiss critical warnings or errors. At most two links |
| [PatternFly drawer](https://www.patternfly.org/components/notification-drawer/design-guidelines) | Newest first, unread in bold with a count and badge, mark read, clear and undo clear. Clearing does not delete from the system. Expiry is the application's policy. Not the only notice for urgent events |
| [Primer](https://primer.style/accessibility/toasts/) | Toasts are not recommended. Use banners or progressive disclosure |
| [WCAG 4.1.3](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html) | Status messages must be announced to assistive technology without taking focus |
| [WCAG 2.2.1](https://www.w3.org/WAI/WCAG22/Understanding/timing-adjustable.html) | Time limits must be adjustable or removable, unless the information is available another way |

## Decisions the specification needs

The owner decided these on 2026-12-23; the accepted rules are in [functionality guidelines](../guidelines/functionality.md#notifications). They differ from the proposal in one place: each app decides what may use the very brief display.

Proposals are the agent's, drawn from the findings above.

| Decision | Proposal |
| --- | --- |
| Are shown messages also kept in history? NFR-NOTIF-02 only requires history for the ones not shown | Keep all of them |
| What counts as "very brief", and what may use it | About 5 seconds; routine success only, always also in history |
| Errors, warnings and messages with actions | Persist until dismissed |
| Retention | Age limit set per app; 90 days by default |
| Read, clear, delete | Read/unread and clear; no user hard delete |
| History after sign-out (the MedCross case) | Store against the user, not the session, and show it at next sign-in |
| Permissions | Own history only; recheck access before showing linked content |

## Limits

- Documentation review only. No app was used or rendered, so visual placement, stacking and mobile behavior are unexamined.
- No source read states a permission model for history. The permissions row is agent judgment.
- Salesforce could not be read. Jira and Notion returned nothing useful.
