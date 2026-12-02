# Current toolkit checkpoint

Current state only. Git history holds earlier workstream reports and test results.

## Current position

- **Stateful application guidance, 2026-12-02:** updated source for app-analyze, app-prototype and app-frontend. Carry affected guarantees through scope, inspect risky recovery and the first narrow viewport, and exercise ordered save/restore conflicts with stored-state readback. Added a reusable field-notes evaluation case. Library: 25 skills, 0 errors. Unit suite: 48 passed, 1 skipped. Matched field-notes trial: both bundles passed all 9 independent Chromium checks. Six checks rejected their isolated deliberate faults. Revised performer used 12.3% fewer cumulative tokens, with longer elapsed time and a slightly late cutoff. Both preserved the required state in this explicit brief. One pair gives no general savings estimate. Evidence: ../skill-os-test/field-notes-matched-20261202/REPORT.md. Next evidence: held-out brief with implied guarantees and a separately metered small change. Git records the source revision.

- **Reinstallation, 2026-12-01:** fetched origin/main with fast-forward-only pull; already current at 13064c9. Installed and enabled SkillMesh 0.2.0+codex.20261201154017997 with 25 skills. Library, migration and official per-skill validation passed; unit checks: 49 run, 48 passed, 1 skipped. All 88 cached files match source after normalizing manifest versions and line endings. Serena 2.1.0 and three language-server dependencies prepared. Native installer and personal-marketplace verification succeeded. Behavioral tests were not run. Earlier entries below describe source work before this installation.

- **Code reading and writing, 2026-12-01:** on `main`: rewritten `code-navigation` (with a project snippet), `app-qa` (with a bounded test runner), `app-frontend`, edits to `app-backend` and `SKILLS.md`. One run per cell on two tasks in one Python project: all solutions passed; project rules plus the runner used less and finished sooner than the code alone, but the time limit never fired; code notes and the facts script showed no clear benefit. The rewritten skill files were not tested. Details are in `skill-os-test/code-io/results2.md`. The owner then chose to remove the code notes and facts script; copies are in `skill-os-test/code-io/removed-code-notes/`. After removal: library check 25 skills, 0 errors; 49 tests, 48 passed, 1 skipped. No independent review. A 10-minute old-against-new skill test followed (`code-navigation`, `app-backend`, `app-qa`; `app-frontend` untested; one run per cell): no gain seen. The new versions used more; both bug-fix runs fixed the bug but ran the whole suite and hit the 8-minute cutoff (`skill-os-test/code-io/results3.md`). With the owner's approval, full-suite rules were then rewritten in `app-qa`, `app-backend` and the project snippet (when to run it, five-minute default with no recorded time, required runs stay required). Loose wider-run guidance remains in `app-frontend`. After the edit: library check 25 skills, 0 errors; 49 tests, 48 passed, 1 skipped. A short comparison followed (one bug fix, one run each): both the previous and revised wording fixed it without a full-suite run, so no effect is shown. The revised run skipped tests of checks that read the changed output (`skill-os-test/code-io/results4.md`). The owner approved naming readers of written data in "what uses it" in the three places; added, untested. After it: library check 25 skills, 0 errors; 49 tests, 48 passed, 1 skipped. Committed on the owner's request as unproven work; not installed. Git owns the commit identity and push state. Next: test on tasks not used to shape the wording, and decide whether `app-frontend` gets the same full-suite rule.
- **`app-backend` simple-code recompile, 2026-11-30:** applied to `main` from `skill-os-test/simple-code/` after the owner approved the summarized wording; committed and pushed on the owner's request, not installed; Git owns the commit identity. Raised by the owner's report of over-structured recon SQL; those scripts were not inspected, so the cause is inferred from skill text. Simplest-correct code is now the main rule; read-only SQL and one-off data correction have their own paths; release rules cover only released schema or master-data changes; the data reference now loads for writes and stored-data changes. `app-frontend` unchanged. Library check: 25 skills, 0 errors. Unit tests and behaviour tests not run. Next: try a real recon SQL request after installation.
- **Editorial fixes, 2026-11-30:** applied to `main` from `skill-os-test/editorial-fixes/` on the owner's request; committed, not installed. Git owns the commit identity and push state. They are targeted edits, not whole-skill recompiles, and no skill behaviour was tested. Library check: 25 skills, 0 errors. Unit tests: 49 run, 48 passed, 1 skipped. Migration and live-host checks not run. Next: owner review of the commit.
- **Style fixes, 2026-11-30:** applied to `main` from `skill-os-test/style-fixes/` on the owner's request; committed, not installed. "Consequential" replaced throughout the skill files (its shared definition removed), 35 split label lines repaired, and long paragraphs and lists split. Replaced wording may change how strict some rules read. No skill behaviour was tested. Library check: 25 skills, 0 errors. Unit tests: 49 run, 48 passed, 1 skipped. Still open: repeated text in the six business skills. Next: owner review of the changed wording, starting with rules where a replacement could change strictness.
- **`business` skill, 2026-11-30:** in source beside the six business and research skills; the owner chose to keep both. Not installed. Next: test on an unused owner idea against no skill, with the pass rule fixed first, then the app and website handoff. Do not tune further on the old idea.
- **App QA, 2026-11-28:** strengthened source is ready for owner review. Next: observe a real application review in that application's directory.
- **Website skills, 2026-11-26:** editorial rewrite committed. The website-looks work is closed by the owner.

## Evidence limits

- `business`: one reused idea, one run per version, one blind AI review. It beat a no-skill answer on all four owner goals at about 4 times the cost. No benefit is shown on an unused idea, with the app or website skills, in choosing between it and the six, or in any real business result. Its reading is heavy and uses internal codes.
- App QA: one synthetic comparison. It showed parity on readiness and detection, and some extra evidence. No general capability, production readiness or savings claim follows.
- Website skills: small, mostly non-blind runs showed no clear visual or overall advantage over no skill.
- Static validation and unit tests establish packaging only.
- Test material, 2026-11-30: the owner had the contents of the sibling `skill-os-test` folder deleted, so earlier references to files there are historical. It was moved to the Recycle Bin, except the last draft copy of this repository; availability after the bin is emptied is not expected. New experiments still go in that folder.

## Accepted owner decisions

| Decision | Boundary or revisit condition |
| --- | --- |
| Test whether business-skill output should feed the website skills | A hypothesis under test, not an established benefit. Skills only recommend expertise |
| Apply the revised business-findings wording | Approved 2026-11-26. Local commit authorized; push not authorized |
| Judge website design by effect: what colors connote and how well type works, not how distinctive fonts are | Owner direction, 2026-11-26. The wording matched the owner's meaning but showed no visible difference in testing and is not applied |
| website-review's goal is helping the site win more of the right customers | Owner choice and approved wording, 2026-11-26. A review cannot show that a change will win customers |
| website-review makes the case for missing business work | Wording approved 2026-11-26. Persuade honestly; never block or push |
| Close the website-looks workstream | Owner, 2026-11-26. Reopen only on request |
| Search and AI search are part of the existing process, not a new skill | None set |
| `website` is renamed `website-brief` | Legacy migration names keep the old `website` |
| `website-operate` covers post-launch work | More post-launch processes can join it. Recurring review needs owner authorization |
| Brand identity lives in website-create | Reconsider a separate skill if standalone identity requests appear |
| Ongoing content program is deferred | Think it over later |
| Skill OS never purchases anything | The rule is in [AGENTS.md](../AGENTS.md). Per-skill blocks were removed at the owner's request. Short in-line reminders remain; the website-build line was approved 2026-11-26 |
| Only blocking problems make a site not ready; encourage the owner to close the rest | Wording approved 2026-11-26. Do not press again without new evidence |
| Never publish exposed secrets, unauthorized private data or known false claims | Owner, 2026-11-26. No risk acceptance covers them |
| Check the main conversion path and central claims before publishing, or get explicit acceptance of the gap | Owner, 2026-11-26. A fake conversion still cannot ship |
| Readiness wording choices | Approved 2026-11-26: unproven receipt may remain a named gap; unsupported central claims and inaccessible main journeys block; an unfinished look blocks only if it defeats safe intended use |
| A review that starts a project must push to get business understanding | Owner, 2026-11-26: plan it, mature it, then add it. Persuade; never withhold the review |
| Apply the editorial review draft | Approved 2026-11-26, including the wider never-ships gate and the short-summary contents. Commit and push not requested |
| Working rules | `main` only; experiments in the sibling `skill-os-test` folder; show planned skill wording before editing; commit or push only when asked |

The accepted permission model is unchanged. See [retained decisions](lessons-learned.md) and the [owning contract](../skillmesh/skills/app-backend/references/identity-and-authorization.md).

## Open

1. Website: a larger multi-page comparison with a rubric fixed first and a separate blind grader, including a case with no business findings. Fresh independent review of the final website text is also open.
2. Website: whether website-brief earns its place is unsettled. Do not remove it without a test. It has no fix-or-rebuild guidance yet.
3. Installed copies do not carry the AGENTS.md purchase rule. Adding it to the [portable project instructions](../skillmesh/skills/project-context/assets/project-instructions.md) is a proposal only.
4. [Roadmap](opportunity-roadmap.md) items such as CR-02/03 remain proposals.

**Installation:** verified on 2026-12-01 from `13064c9`, including all 25 skills and `business`. The ignored `docs/installation-status.local.md` records the current device status.

**Next:** commit or push only when asked. Real-application adoption, cross-device rollout, account usage, charges, rework and savings remain unknown.

## Latest session assessment, 2026-12-02, self-assessment

| Factor | Score | Reason |
| --- | --- | --- |
| Continuity | 2 | Used the frozen comparison to select and bound the changes |
| Decision fidelity | 2 | Preserved fresh readback, rendered review and explicit handoff while adding targeted state checks |
| Evidence freshness | 1 | Current static checks and two frozen before/after browser runs. One pair and an imperfect time cutoff limit inference |
| Retrieval economy | 1 | Batched checks and reused the comparison. One combined read exceeded its output limit |
| Project/workstream separation | 2 | Application evidence stays in its workspace. Toolkit carries generic guidance and a synthetic case |
| Review independence | 2 | Fresh isolated performers with common acceptance and browser grading independent of both performers |

Performer token usage is measured in the matched report. Provider charges, general savings and small-task-only usage remain unknown.
