# Current toolkit checkpoint

Current state only. Git history holds earlier workstream reports and test results.

## Current position

- **Design options by bare calls, 2026-12-07:** owner-approved trial on one made-up screen: one brief, three direction lines, one bare call each (58k tokens), script checks, assignment tried in each. Owner kept the week-board layout and chose a cool "mist" restyle with the third version's serif type and gap notes, made by CSS override without model calls. Owner is tired of beige/cream; app-prototype's "tinted off-white" wording and warm-paper example may contribute (untested). Limits: each call invented its own data; not compared with a normal session; not tried on a real project screen. Evidence: ../skill-os-test/design-options. Applied to app-prototype source on the owner's approval: show two or three versions when layout or look is open, and do not default the tint to cream (warm-paper example changed too). Library 25 skills, 0 errors; unit tests 49 run, 48 passed, 1 skipped. Behavior untested, not installed. The unapplied drafts in ../skill-os-test/rewrite-20261207 predate this and must carry it over. Next: try it on a real project screen.
- **Cheap testing adopted and tokens in real work, 2026-12-07:** owner decision; runner moved to evals/cheap, rule in AGENTS.md. Startup context measured with one call each (Claude Code CLI): bare no tools about 0.7k; tools only 21k; normal setup 32k; in this repository 38k; all skill listings about 10k of it, Skill OS descriptions about 2k. Desktop subagents started at 53k. This session: 65 lead calls, about 11M cached re-reads. The portable project instructions carry no session-length, bounded-reading or lean-delegation rule: added on owner approval the same day; savings unmeasured, not installed, projects already set up are unchanged.
- **Craft comparison of the two 2026-12-06 references, 2026-12-07:** 12 Sonnet builds, 6 blind pairs, pass rule fixed first. Neither reference met it. API list: new preferred 2 of 2 (error handling, operability), but no old build had the pilot's faults. Screens: new preferred 1 of 4; visual identity 3.0 for both. Every new build read its reference. About 21M tokens processed, mostly cached re-reads. The visual reference's examples match the two screen tasks. No skill text changed. Evidence: ../skill-os-test/craft-compare/REPORT.md. Next: improve both references. Cheap probe built 2026-12-07 (../skill-os-test/cheap-runner/cheap.py): one bare call per build plus script checks, about 37k tokens for a screen pair and 18k for an API pair; checks caught deliberately broken examples. First API pair: old and new both 8/8, so that case cannot yet tell versions apart. It does not test flows, reference selection or looks (owner judges the side-by-side). Rewrites of both references drafted in ../skill-os-test/rewrite-20261207 (visual-direction merged into visual-system); untested, not applied, awaiting owner review. Applying also needs the visual-direction link in evals/craft/pilot.md repaired.
- **Stateful application guidance, 2026-12-02:** updated source for app-analyze, app-prototype and app-frontend. Carry affected guarantees through scope, inspect risky recovery and the first narrow viewport, and exercise ordered save/restore conflicts with stored-state readback. Added a reusable field-notes evaluation case. Library: 25 skills, 0 errors. Unit suite: 48 passed, 1 skipped. Matched field-notes trial: both bundles passed all 9 independent Chromium checks. Six checks rejected their isolated deliberate faults. Revised performer used 12.3% fewer cumulative tokens, with longer elapsed time and a slightly late cutoff. Both preserved the required state in this explicit brief. One pair gives no general savings estimate. Evidence: ../skill-os-test/field-notes-matched-20261202/REPORT.md. Git records the source revision.
- **Held-out recipe-cards runs, 2026-12-02 to 12-04:** one Sonnet builder per variant, a brief that states situations but not the guarantees (test names supplied), and a calibrated grader (9 checks pass on a healthy fixture and each fails on its own fault). Strict part-one checks: previous skills 4 of 6, revised 5 of 6, plus cancel wording 5 of 6, plus one-command checks 6 of 6. Both earlier versions hid Cancel until a slow read finished; the cancel wording fixed that in the next build. Leaving unreadable records in place varied between near-identical builds, so it is builder variance, not a skill effect. Requirements notes: previous skills named 5 of 6 hidden needs (failed restore missing), every revised build named all 6. Cost: previous 92k tokens, 114 s, 11 calls; revised builds 97k to 106k, 193 s to 211 s, 23 to 26 calls. By the last builder's own recollection, the extra calls are mostly browser checking and its setup, which the previous build skipped; wording can trim perhaps 2 to 4 calls without dropping checks. Applied and pushed as 8714686: cancel while running (app-analyze requirements, app-frontend transitions) and repeatable checks as one command (app-frontend). Not installed. Limits: one run per variant, one non-blind reader for the notes, two supplementary checks written after first results, different model from the earlier Codex pair. Evidence: ../skill-os-test/held-out-draft/REPORT.md. Next: library-wide speed review; repeat on another held-out brief before any general claim.

- **Reinstallation, 2026-12-01:** fetched origin/main with fast-forward-only pull; already current at 13064c9. Installed and enabled SkillMesh 0.2.0+codex.20261201154017997 with 25 skills. Library, migration and official per-skill validation passed; unit checks: 49 run, 48 passed, 1 skipped. All 88 cached files match source after normalizing manifest versions and line endings. Serena 2.1.0 and three language-server dependencies prepared. Native installer and personal-marketplace verification succeeded. Behavioral tests were not run. Earlier entries below describe source work before this installation.

- **Code reading and writing, 2026-12-01:** rewritten `code-navigation`, `app-qa` (with a bounded test runner) and `app-frontend`, with edits to `app-backend`, the project snippet and `SKILLS.md`. The owner removed the code notes and facts script (copies in `skill-os-test/code-io/removed-code-notes/`). Full-suite rules were rewritten in `app-qa`, `app-backend` and the snippet: when to run it, five-minute default, required runs stay required. The owner approved naming readers of written data in "what uses it" in three places. Evidence: small one-run comparisons (`skill-os-test/code-io/results2.md` to `results4.md`) showed no clear gain from the new wording; the latest revised run skipped tests of checks that read the changed output. Loose wider-run guidance remains in `app-frontend`. No independent review. Installed 2026-12-01 as unproven work. Next: test on tasks not used to shape the wording, and decide whether `app-frontend` gets the same full-suite rule.
- **`app-backend` simple-code recompile, 2026-11-30:** simplest correct code is the main rule; read-only SQL and one-off data correction have their own paths; release rules cover only released schema or master-data changes; the data reference loads for writes and stored-data changes. Raised by the owner's report of over-structured recon SQL, which was not inspected, so the cause is inferred from skill text. Tested 2026-12-04 on one reconciliation task: the pre-recompile skill gave the most layered SQL; evidence ../skill-os-test/recon-sql/REPORT.md.
- **Simplicity as an explicit outcome, 2026-12-04:** owner feedback applied to app-backend, app-frontend and app-qa source on the owner's approval (draft and revision.diff in ../skill-os-test/simple-test); not installed. Library 25 skills, 0 errors; unit tests 49 run, 48 passed, 1 skipped. Tested on SQL, .NET and Angular, two Sonnet runs per arm, calibrated hidden checks, one blind reviewer per stack: all 18 correct. Reasoning burden (1-5) none / current / revised: SQL 4.5 / 3.0 / 2.0, .NET 3.25 / 2.25 / 2.25, Angular 2.0 / 2.0 / 2.0. No-skill runs held the only latent defects in SQL and Angular. app-backend's Postman default added 160-417 lines to every .NET run. The revised handover line (what became simpler, what complexity remains) was not followed. Evidence: ../skill-os-test/simple-test/REPORT.md. Next: owner decides whether Postman stays the default for small new APIs; the handover line may need firmer wording if later runs still skip it.
- **Editorial and style fixes, 2026-11-30:** targeted edits, not recompiles, applied from `skill-os-test`. "Consequential" replaced throughout the skill files (shared definition removed), 35 split label lines repaired, long paragraphs split. Replaced wording may change how strict some rules read; skill behaviour not tested. Still open: repeated text in the six business skills. Next: owner review starting with rules where a replacement could change strictness.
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

## Latest session assessment, 2026-12-07, self-assessment

| Factor | Score | Reason |
| --- | --- | --- |
| Continuity | 2 | Recovered the cheap-probe work from commits and notes |
| Decision fidelity | 2 | Skill text changed only after the owner approved the shown wording; nothing committed |
| Evidence freshness | 1 | One made-up screen; sample data differed between versions |
| Retrieval economy | 1 | Generation calls matched the estimate; lead session cost not measured |
| Project/workstream separation | 2 | Run artifacts outside this repository; no work-project code used |
| Review independence | N/A | The owner judged the looks; no review was run |
