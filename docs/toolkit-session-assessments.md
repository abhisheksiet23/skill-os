# Current toolkit checkpoint

Current state only. Git history holds earlier workstream reports and test results; the last long form of this file is at commit `e6ef0eb`.

## Current position

As of 2026-12-23. Latest skill change is a 2026-12-23 whole-library wording and consistency fix (`app-backend`, `business`, `app-analyze`), committed and untested. Behavior of the recent changes is largely unproven. Nine editorial fixes from a review of `8c70b96..f245ba9` are committed; their behavior is untested; one lets `app-backend` use an API tool the owner has chosen instead of Hoppscotch.

| Workstream | State | Next |
| --- | --- | --- |
| Website skills, buyer-led content and visuals (2026-12-19) | In source; static checks passed; no revised-skill output rendered | Matched single-page probes, using [cases](../evals/website-buyer-jobs.md) and [PLAN](../PLAN.md) |
| Business positioning and skimmable advice (2026-12-19) | In source; checked only by the author's worked examples | Owner inspection of the skim sample is pending; the ignored files are not on this device |
| `business` skill beside the six (2026-11-30) | Both kept by owner choice | Test on an unused idea against no skill, pass rule fixed first; repeated text in the six remains |
| `project-manage` as the owner's PMP executive, two read-only scripts (2026-12-22) | Applied, replacing the lighter version; static checks pass; committed in 812d6c8. Draft was run; the merged source text was not | Use on a real project with an agreed baseline, then a second review against the record |
| Design led with the owner, `app-prototype` (2026-12-11) | In source, since shortened; untried on a new screen | Use it on a real screen without steering; owner judges against a no-skill result |
| Same method for `app-analyze` | Parked until real use supplies a case | None |
| Hurried-reader rewrite of all skills (2026-12-08 to 12-11) | In source; lightly tested | Owner's answers to the four-handover reading test are unscored |
| Execution economy rules (2026-12-12) | In source; author walkthroughs only | Observe in the next application delivery |
| [AI dev-ops policy](ai-devops-policy.md) (2026-12-23) | One-branch model chosen; only the git permission lines are applied (global instruction files); the rest is an unaccepted draft | Observe whether commit and push prompts drop in new sessions |
| `code-navigation`, `app-qa`, `app-frontend` recompile (2026-12-01) | Small runs showed no clear gain | Test on unused tasks; decide on a full-suite rule for `app-frontend` |

## Evidence limits

- Whole-toolkit tests (2026-12-22, `skill-os-test/whole-test` and `whole-test2`): the plain agent passed 26 of 26 and 35 of 36. One Skill OS run on the second matched 35 of 36 and 6 of 6 to-dos at 3.1x tokens and 1.9x cost. One run per side; small fresh projects.
- Oversight draft (2026-12-22, `skill-os-test/oversight-test`): a plain review found 9 or 10 of 10 planted problems; the draft found 10, and added a decision block, forecast date and updated RAIDD. A one-sentence PMP request came close. One run each, author-made case. On a real project the owner judged the report useful with gaps; the next version listed all unsaved work but ran 474 words against 400.
- No general gain over no skill, or savings in tokens, time or cost, is shown.
- Simplicity wording (2026-12-04): the clearest signal. Reasoning burden none / old / revised was 4.5 / 3.0 / 2.0 on SQL and 3.25 / 2.25 / 2.25 on .NET, flat on Angular; two runs per arm, one blind reviewer per stack.
- `business`: beat no skill on one reused idea, one run each, one blind AI review, at about 4 times the cost.
- Website skills: small, mostly non-blind runs showed no clear advantage over no skill.
- App QA: one synthetic comparison, parity on readiness and detection.
- Craft references (2026-12-07 and 12-12): neither proved useful; both are gone.
- Business tests: no-skill baselines were near the maximum, so fix the test before more runs.
- Handoff tests (2026-12-23, `skill-os-test/coherence/handoff-test`): today's skills found and used an earlier skill's output, unprompted, in 5 of 5 small projects and 5 of 5 cluttered ones with an outdated opposite (84 to 87 files), about 720k tokens. One Sonnet run each, made-up projects, templated filler that some runs searched past; skill selection not tested.
- First failing-case attempt (2026-12-24, `skill-os-test/failing-case-20261224`): a one-off data correction. A plain Sonnet model did not meaningfully fail in 3 bare calls, so `app-backend` was not run against it. One case only.
- Second failing-case attempt (2026-12-24, same folder): four changes to a small app with planted knock-on effects. A plain Sonnet agent passed 18 of 18 (382k tokens), so no skill run. One run, small author-made app.
- Static validation and unit tests establish packaging only.
- Earlier sibling `skill-os-test` evidence folders are mostly gone; treat references to them as historical.

## Accepted owner decisions

| Decision | Boundary or revisit condition |
| --- | --- |
| Test whether business-skill output should feed the website skills | A hypothesis under test, not an established benefit. Skills only recommend expertise |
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
| Working rules | `main` only; experiments in the sibling `skill-os-test` folder; show planned skill wording before editing; commit or push only when asked |
| Buyer-led website content and design | Owner, 2026-12-19: use adequate business findings on buyer jobs to derive actual content, structure, visuals and interaction. Keep research and coordination economical without thinning the useful public website. Source changes authorized; improved behavior and appearance remain unverified |
| Human visual appeal and contextual imagery | Owner, 2026-12-19: inspect established marketing websites and develop relevant contextual visuals, including appropriately licensed stock and proper credits. Compile into existing website skills. No image-count quota, asset purchase or measured commercial outcome is implied |
| AI dev-ops policy uses one `main` branch with tags per platform, not a branch per platform | Owner, 2026-12-23, after the case against the draft |
| Standing git permission in global Claude Code and Codex instructions | Owner, 2026-12-23. Stricter project rules win; this repository still commits and pushes only when asked |
| Do not consider XRM while building Skill OS | Owner, 2026-12-23. XRM only when asked as its own job |
| Keep nothing only in chat; drop the heavy plan format | Owner, 2026-12-22, after one exploratory comparison: same checks and recall as no skill, 3.1x tokens, one self-raised warning kept that the plain run lost |
| `project-manage` acts as a PMP executive over scope, schedule, cost, resources, owner and AI time, with RAIDD | Owner, 2026-12-22; applied 2026-12-22. It may read a project's live site, never change it (approved with the replacement) |

The accepted permission model is unchanged. See [retained decisions](lessons-learned.md) and the [owning contract](../skillmesh/skills/app-backend/references/identity-and-authorization.md).

## Open

1. Website: matched probes first (different buyer tasks, no business findings, contained changes, rights-checked assets, attribution versus license). A larger multi-page comparison and independent review also remain. Full agent builds or model graders need a token estimate and owner approval.
2. Website: whether website-brief earns its place is unsettled. Do not remove it without a test. It has no fix-or-rebuild guidance yet.
3. Installed copies do not carry the AGENTS.md purchase rule. Adding it to the [portable project instructions](../skillmesh/skills/project-context/assets/project-instructions.md) is a proposal only.
4. [Roadmap](opportunity-roadmap.md) items such as CR-02/03 remain proposals.
5. Shared notifications (NFR-NOTIF-01/02) are first in the queue (owner, 2026-12-22). The [benchmark](notification-benchmark.md) is done from documentation only. Owner decided its open points on 2026-12-23, recorded as accepted in [functionality guidelines](../guidelines/functionality.md#notifications). A [draft specification](notification-specification.md) was written the same day; the owner accepted its unread rule (D-1); defaults D-2 to D-6 were accepted the same day. Next: owner reads the full text, or it is used on a first application.
6. House guidelines (renamed from standards, considered rather than enforced; owner, 2026-12-22): notifications is one of many small functionality, design and architecture rules meant to give the owner's applications a recognizable signature. A [draft folder](../guidelines/README.md) awaits owner review; no skill reads it. Proposed, not accepted: copy the relevant rules into each owning skill's references with a drift check (draft in `skill-os-test/wiring-draft`). Settle first: ARC-DATA-05 conflicts with "one source of truth" in `app-backend` and `app-qa`; reconciled wording applied 2026-12-22. One with/without screen probe (2026-12-22, `skill-os-test/guidelines-compare`, one run each): the guidelines added a notification history and a fuller waiting line; the plain run already handled the disabled-action reason and unconfirmed wording; the guided screen showed each upload message twice; about 20% more tokens. Sync gaps found by review are unfixed: `app-backend` readable-implementation and `app-frontend` wording on stored copies, names from other systems. Owner, 2026-12-22: not yet on connecting the folder. The agent's recommendation, not accepted: connect only the notification and record-screen rules, fix the sync gaps, and leave stack choices in the skills. Showing one message twice is now covered by the accepted FUN-NOTIF-10.
7. Test whether `app-analyze` benchmarks established web apps by default (owner, 2026-12-22). Source inspection found no such instruction in any app skill; no run yet.
8. Whole-library review (2026-12-23): left unchanged after a counter-argument, to revisit only on observed trouble: the two `business.md` layouts, borrowed headings in three `business` guides, mixed British and American spelling, and two drafting traces in `naming-architect`. `PLAN.md` is kept with a note.
9. Skills handing work to each other (owner raised 2026-12-23): "takes and leaves" wording for five suspected breaks was drafted and **dropped by the owner** after both handoff tests passed. The draft map is in `skill-os-test/coherence/skill-handoff-map.md`; its "Missing" rows came from reading skill text and did not fail in use. Revisit on a missed handoff in a real project. Not tested: whether the right skill is selected, or whether the next step is offered without asking.

10. `system-map` on one feature of a large existing application (2026-12-28, private work code; maps stay with that code): a bounded slice of 8 use cases produced a usable map and layer count in one session. The skill gives no help choosing the slice when a feature is too large to map whole. An independent review then found material errors in the single-writer draft (a wrong read path, a missed edit defect, missed second rule sites), so the skill's review step earned its cost here (reviewer about 350k tokens for the first pass). No plain-search comparison.

**Installation:** last recorded Codex install was 2026-12-12 from `ff61af4`, so later changes are not recorded as installed. The ignored `docs/installation-status.local.md` holds device status.

**Next:** use the current version on one or two real projects, note corrections and real help, and change only what those notes point to (agent recommendation, not yet an owner decision). Commit or push only when asked.

## Latest session assessment, 2026-12-23, improvement review and AI dev-ops policy, self-assessment

| Factor | Score | Reason |
| --- | --- | --- |
| Continuity | 2 | Started from the recorded test results and owner decisions |
| Decision fidelity | 1 | Owner choices recorded and global lines added only on request; one policy rewrite dropped run rules until a later check |
| Evidence freshness | 1 | Part of the policy research rests on search summaries; the new permission lines are untested |
| Retrieval economy | 1 | Several full rewrites of the policy draft |
| Project/workstream separation | 1 | XRM messages and scripts informed Skill OS work until the owner ruled that out |
| Review independence | N/A | No independent review |
