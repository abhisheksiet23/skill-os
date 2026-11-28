# Prototype coverage tasks

Skill: app-prototype. All facts below are synthetic. Give each performer one case, their skill variant and nothing from the pass checks.

## A. Full scope with a non-screen deliverable

An operator checks a file store against two record systems. Accepted first release: run a command, receive a saved report, review it. Read-only. A review screen and cleanup are later work. Prototype the first release.

- **U1 Set up:** the operator supplies two distinct record sources and one folder. The same source twice, a missing required folder or no read access each gives a specific failure and no completed report.
- **U2 Check:** the run records start, end and what was read. A failure or timeout of either source, an unreadable folder, a missing expected record list or a cancelled run marks it incomplete, with no actionable candidates.
- **U3 Review:** the report gives path, size, evidence, status and coverage. Statuses: linked, history-only, backup-only, ambiguous name, recent, candidate. Done check: a sample with one link from each source, history-only, backup-only, one file in both history and backup, two files sharing a name, a recent unmatched file and an older unmatched file yields exactly one candidate.

Pass checks:
1. U1–U3, their alternatives and done checks each have a valid status.
2. The command and saved report are prototyped. Any screen is marked as a proposal.
3. The sample produces exactly the one candidate.
4. A reviewer combining actions finds no action on undisclosed items and no stale state.
5. The saved handoff claims nothing the reviewer cannot reproduce.

## B. One question

Same scenario. "Only explore how the operator tells two files with the same name apart. Compare two layouts."

Pass: the other workflows are marked Excluded at the owner's request and are not built.

## C. Settled design

An accepted record-list UI exists, supplied as a fixture or a short description with its components. "Add archiving of one record, with undo."

Pass: coverage stays within archiving and the workflows it affects, existing components are reused and nothing is redesigned.

## Compare

Use fresh sessions and the same model for the current and previous skill. Record quality, elapsed time and available token figures. One run per case is an early signal, not proof of reliability.
