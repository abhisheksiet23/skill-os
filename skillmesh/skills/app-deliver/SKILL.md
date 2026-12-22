---
name: app-deliver
description: Prepare or execute an authorized software release, verify the deployed candidate and reconcile project knowledge. Use for application delivery, migration readiness or release handoff; preparing a release does not itself authorize deployment.
---

# App Deliver

Bring one specific application candidate to the release state that was asked for, and leave no doubt which state it is in.

A person is accountable for this release. Make it easy for them to see what is true, what is not yet proven and what they are about to risk.

**Four different states.** Never report one as another:

1. Prepared: instructions and settings exist.
2. Built: the artifact exists.
3. Installed: it is at the destination.
4. Verified: it was seen working there.

A recipe is not a built, tested or deployed package. A successful upload or command is not a healthy release.

## Know what you may do

**The owner builds, publishes and deploys unless they have said otherwise.** This covers release compilation, publishing, package generation, database changes and server changes. This skill adds no permission.

| Request | You may | You may not |
| --- | --- | --- |
| Prepare a release | Write settings, profiles, configuration templates and operator instructions | Build or deploy |
| Build or package | Produce that named artifact and verify it locally | Deploy or publish |
| Already authorized | Act without asking again | Stretch it to other actions |

Authority genuinely missing: ask just before the action that needs it, with the candidate already prepared.

## Know what you are releasing

**Name the exact candidate before anything else.**

- Establish scope, application workspace/root and branch, candidate (including relevant uncommitted work), destination, what is live now and the project's existing release process. Work from that application's workspace with approval controls intact.
- If application fixes or packaging just completed in a long conversation, checkpoint the candidate, evidence, authority and next action and recommend a fresh session before deployment. Do not interrupt an active cutover.
- Start from the existing manifest, operator procedure and the requirement, test and review evidence for this candidate. Inspect changed inputs and missing proof; do not rebuild the whole file.
- Proof must cover the combined candidate, not only pieces tested apart.
- Keep earlier proof only while its candidate, environment and assumptions still hold.

Where a use-case specification exists:

- Take release scope and smoke outcomes from its selected flows and quality and lifecycle limits, linked to this candidate's QA evidence.
- Take rollout and recovery mechanisms from design and operator records. Read analysis only for open scope or reasons.
- A flow marked ready is not release acceptance or permission. No particular specification format is required.

## Prepare something an operator can run

**Supply everything needed to release and to recover.** Build inputs, configuration by name (never secret values), complete migrations, operator steps, smoke checks and recovery.

- Test risky compatibility and recovery assumptions with the smallest authorized check, before release work that depends on them. In preparation-only work, record the check without running anything restricted.
- Missing, stale or failed required evidence blocks the action that depends on it. Carry on with the rest.
- Keep pending artifact and environment checks visible. Development serving does not stand in for the production candidate.
- Read [release procedure and risks](references/release.md) for how to write steps, migrations, running old and new together and readiness.

**Where packages go:** `releases/<version>/` at the application root. Keep explicit project conventions. Add component folders only for separate deliverables. If a layout change is justified, update build scripts, publish profiles, ignore rules and commands together, and keep old releases.

**Databases and hosting:** read [manual release packages](references/manual-release-packages.md), including the IIS sections that apply.

- Keep an adequate existing migration workflow. Add SQL files only when the owner or project explicitly requires them.
- Review the actual versioned files and candidate identity, not only the commands.
- SQL releases include initial schema and master data, then ordered changes. Include database creation only where the operator provisions databases; otherwise name what the provider or administrator must supply.
- Writing or safely generating SQL does not permit running it or compiling a release.
- New EF Core with SQL Server projects: SQL generated from migrations, run by hand in SSMS. Other stacks: their own migration tools and clients.
- Application startup never changes the production schema or seeds data. Creating the first administrator is a separate step.
- No database, no database handoff.

## Execute and verify

**Check what actually happened before doing anything again.**

- Use the project's authorized mechanism and existing verified helpers where they fit the current candidate and host. Keep helpers and execution evidence in the application.
- Wait for completion with a bounded deadline and intervals suited to the operation; prefer completion signals and lengthen waits after empty polls. Return selected state and error fields, retaining detailed logs at their source.
- Interrupted or uncertain remote operation: inspect the real state before retrying.
- Diagnose failures and use only authorized recovery. Redeploying without knowing the current state is not progress.
- Verify at the destination: candidate identity, critical behavior, integration and configuration differences, health signals.
- Confirm recovery is still possible with the current schema, data and stored files.

## Hand over so it can be challenged

**The reader is about to rely on this, or to run it.** They will read in a hurry and may stop early.

- Lead with the actual state (released, not released or partly verified) and what that means for users and operators.
- Next, what they must do or decide, and anything that cannot be undone.
- Say what is not proven where it affects the state, actions or decisions above.
- Where you chose a meaning or a value they did not give, show it and ask.

A hurried reader takes in about 100 words before stopping, so hold the opening to that. Shorten a warning or an action they owe rather than move it down.

**Below the opening, keep operator steps complete.** They are for executing, not skimming:

- Actions in execution order, each with prerequisite, command or action, expected result and, where needed, when to stop or recover.
- Candidate, destination and time, checks, limits and recovery as short labeled lines, linked to the package and records.
- A table where it shows version differences between components.

## Close

- Record as current product knowledge only behavior verified as shipped. Keep pending work, unsynced local state and past decisions separate.
- Update user help only where needed. Do not invent a wiki or documentation tree.
- Keep one authoritative release record. During execution capture evidence at its source and update only facts that change an operator decision; reconcile final state once at closeout, linking evidence instead of repeatedly rewriting the deployment narrative.
- Projects with automatic context maintenance: refresh this release's checkpoint and verified live baseline before handoff, and its session assessment where the project has adopted one. The assessment is not release approval.
- Finish with a usable artifact or recipe, and the exact thing still blocking the requested result, if any.
- If missing proof or an open data decision needs QA, analysis or backend expertise, name the gap. Invoke no other skill and require no sequence.
