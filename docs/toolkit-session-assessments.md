# Current toolkit checkpoint

**App Prototype workstream, 2026-11-28:** on `main`, the owner approved and the agent applied a change to [App Prototype](../skillmesh/skills/app-prototype/SKILL.md): cover every in-scope workflow by default (only the owner narrows), a coverage map with four statuses, accepted non-screen surfaces, a completion check, action-sequence and commit-screen testing, a saved handoff and a rendered type check. Prompted by one real prototype that missed workflows, showed unmarked out-of-scope features and failed combined actions; its original request and run were unavailable, so cause is inferred from the skill text. Library validation: 24 skills, 0 errors. **Behavior is untested.** Next: run the [coverage tasks](../evals/prototype-coverage-tasks.md) on the previous and current source, including both restraint cases; added time and token cost is unmeasured. Owner requested the commit; Git owns its identity. Not rebuilt, installed or pushed. The application's own records stay in its project.

**App QA workstream, 2026-11-28:** owner requested stronger QA combined with implementation review and investigative judgment, keeping `app-qa` as the entry point rather than adding `app-review`. On `main`, source updated in [App QA](../skillmesh/skills/app-qa/SKILL.md) and its new [investigation reference](../skillmesh/skills/app-qa/references/investigation-and-review.md). Whole-app coverage, falsifiable checks, destructive-operation recovery and domain-fidelity limits are explicit. Existing release/readability/regression guarantees retained. Independent static review led to conditional authority for persistent tests, policy-aware access checks and high-impact routing. Planned wording was shown before editing. Source only: not rebuilt, installed, committed or pushed; existing installation workstream below is unchanged.

**Current proof:** one fresh no-history `gpt-6.2-sol` high-effort performer per version, same synthetic attachment fixture and tools, followed by a separate no-history evaluator. Both met all ten predefined criteria, found the six core defects, withheld unsafe sole-copy operation and passed both transfer judgments (lossy patient replacement versus immutable-original previews). Revised gathered additional compression, partial-write and conditional upload evidence; readiness and overall detection were parity. Baseline: 3 existing passes; 11 probes, 3 pass/5 assertion failures/3 read errors. Revised: 3 existing passes; 13 probes, 3 pass/10 fail, 14 failures including subtests. Failures reproduce intentionally seeded application defects, not Skill OS unit failures. Lead independently reran partial-write, tenant and display probes and confirmed their outcomes. The separate evaluator recommended retaining the revision, while flagging the revised report's phrase "rollback simulation": the test rejects an update; it does not execute rollback. Source findings remain valid. No general capability, clinical safety, production readiness or savings claim follows from this n=1 comparison.

**Evidence retention and limits:** reusable [task](../../skill-os-test/app-qa-review/task.md), [assessment key](../../skill-os-test/app-qa-review/assessment-key.md), synthetic source and examiner probes retained; disposable variant copies/reports removed after synthesis. Parent designed the case/key and knew the changes; performers lacked author history/answers, but share the filesystem/global instructions. Comparator saw version labels. Library validation: 24 skills, 0 errors; retained happy-path fixture: 3 passes; diff whitespace check passed. Official Skill Creator validator unavailable: PyYAML absent in both available interpreters and offline cache; not counted as passed. No real Medcross source, patient records, actual disk exhaustion, power-loss durability or production integration assessed. Final authorization wording clarification received source inspection, not a separate held-out behavior test.

**Next for App QA:** source is ready for owner review; installation remains a separate deployment step. Observe a real application review in that application's directory; do not treat this synthetic exercise as Medcross clearance. Broader/held-out benefit and provider tokens, elapsed total effort, account usage and charges remain unknown. Preserve separately paused business work below.

**Installation workstream, 2026-11-28:** owner-requested latest-source rebuild/reinstall completed from bb647be. Enabled release 0.2.0+codex.20261128081758825 passes fresh source/cache/host verification: 24 skills and seven Serena tools. Package and all official skill metadata checks passed; 49 unit tests ran (48 passed, one Windows symlink skip); migration checks passed with junction permissions. Existing local checkpoint edits are preserved in stash named checkpoint before Skill OS update 2026-11-28. No commit, push or behavioral evaluation. The paused business workstream below remains paused.

**Workstream, 2026-11-27: business skills effectiveness.** Branch `main`. **Paused; resume Monday.** The commit holding this record also holds four edits to the six business and research skills; Git owns its identity. The owner asked for commit and push at the pause, before testing finished.

- **Applied, untested:** pre-sale needs become section 2 step rows; venture-investigate drafts the message the next step sends; the At risk row asks what counts toward the loss limit; the section 8 "Finding type" column is removed. About 17 words added per skill, 28 in venture-investigate.
- **Round 1:** one run each, with skills at `05e22b1` and without, on Keenspan and a fictional tiffin business, blind review. Without skills scored higher on critical items in both (8.5 vs 8.0; 9.0 vs 7.5 of 9) and was the reviewer's pick. Baselines still saw project instructions and skill names; the pass-mark author was not independent.
- **Round 2, unfinished:** new fictional trek case and keep rule fixed before runs. Only the no-skills trek run finished. The edited trek, current-skills trek and edited tiffin runs were stopped to save tokens; rerun them in fresh run folders.
- **Next:** finish round 2, blind review, apply the keep rule; revert the four edits if it fails. A stripped-layout arm was left out by owner choice. If skills still do not beat no skills on the trek, reconsider simplifying.
- **Keenspan:** old business document and fresh rerun both kept as they are.
- **Material:** `skill-os-test/with-without/` (round 1 `grading/results.md`, `review/review.md`; round 2 `round2/grading/pass-marks.md`, `round2/skills-b/`; resume note `RESUME.md`).

## Website workstream, 2026-11-26

**Editorial review of the seven website skills.** Committed as `009b7db` and pushed on request. A later change added business understanding before judgment in website-review; Git owns its identity.

### Done

- **Fixes:** website-deliver's publication-authority sentence is whole again and it defines a Blocking finding; the post-launch crawler check no longer asks a prelaunch question; website-build no longer implies authorization permits purchases or domain registration; website-review reports verification beside readiness; the page-text rule names only approved price ranges.
- **Gaps closed:** the never-ships gate covers any simulated primary conversion; website-operate keeps the launch baseline unchanged and adds dated results; discover, deliver, operate and review report an unqueried AI assistant as unknown, and the agent's own reply is not an observation.
- **Cleanup:** website-brief description; repeated handoff lines in the release reference; overlap in creative practice; website-review evidence reuse and short-summary contents; vague references; two filler phrases; the review row in [SKILLS.md](../SKILLS.md).
- **Readiness decisions:** only Blocking findings make a site need changes; ready requires the main conversion path and central claims to be checked; website-review and website-deliver encourage the owner to close other material problems. Exposed secrets, unauthorized private data, known false claims and simulated primary conversions never ship. website-deliver checks the essentials before publishing, reviewed or not.
- **Business understanding first:** when nothing records whom the site should win, why they choose the business and what they should do next, website-review takes a quick look, reports serious faults, asks the owner and waits. It pushes back once, then gives a provisional first look with no keep, redesign or rebuild verdict. Replacement advice names its unknowns and says to secure access and record current pages and figures. Narrow checks and briefed reviews are not delayed. The entrypoint grew from 1,541 to 2,088 words by the validator.
- **Known trims:** the removed creative-practice bullet had suggested comparison columns and a "small number" of concepts. Smaller assets no longer ask for role and crop. The library grew from 17,413 to 17,508 words by `wc`, then to 17,806 with the readiness decisions.
- **Earlier, committed:** business findings, website-review's right-customer goal and business-work recommendations, the website rewrite, findability, website-operate and the identity reference.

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

## Evidence

- **Editorial review:** a text read of all 16 website files, not a behavior test. The patch applied cleanly and matched the tested copy, ignoring line endings. The agent challenged its own findings; this was not independent, and it had read this checkpoint first. Four past review outputs all reported verification status, so that gap was minor. All four said "needs changes", one with no blocking defect seen; their samples had real problems. Patch and script: `skill-os-test/website-editorial/`.
- **First-look tests, 2026-11-26:** fictional joinery site, Sonnet, source reading only, rules written first, same agent as author and grader, not blind; 8 workers and 10 replies. The current skill, in both go-between cases, guessed the customer, gave readiness and ranked changes. With draft wording, the review-now, briefed and narrow-check runs passed. The go-between run failed the five-question limit; after allowing extras, a rerun added bundled ones; after a further limit, the final rerun passed. With owner answers, the draft gave a confident replacement verdict and no advice to secure access or record figures; after a new line, that advice appeared but the unknowns sat apart from the verdict. After testing, the replacement line was moved to the results section, now requires unknowns in the same paragraph and applies when asked outside a first look; this final form is untested. Review-now, briefed and narrow-check runs used the first draft. Each worker turn reported about 70k to 81k tokens. Details: `skill-os-test/website-first-look/`.
- **Structure:** with the new wording, validation reports 24 skills and 0 errors. The unit suite ran 49 tests: 48 passed, one skipped. Migration and live-host checks were not run.
- **Price guard, one run:** one Sonnet worker, fictional bookkeeping firm with recreated fixtures, current wording. All four price criteria passed: neither provisional price hypothesis reached the page, no other unconfirmed price or package appeared, and the confirmed free call stayed. 122.5k subagent tokens, 28 tool calls, 234s, including web search and browser checks.
- **Price guard limits:** n=1, no run with the original wording, criteria written and graded by the editing agent. Looks were not graded and the worker's transcript was not audited.
- **Visual comparison, 2026-11-26:** one page each from no skills, current skills (the guard-run page) and current skills plus a draft visual-craft reference (test copy only). The owner judged shuffled screenshots: no-skill colors a bit better on desktop, its phone fonts weak; the draft's content and logo better; full desktop pages almost the same. No overall ranking or client-ready judgment. Tokens: 88.0k, 122.5k and 124.3k. The draft showed no visible change in overall look and is not adopted; its worker did read it. n=1 each. Details: `skill-os-test/website-craft/results-compare.md`.
- **Design-method test, 2026-11-26:** one no-skill worker inspected reference sites, rendered alternative openings and could use web fonts and image files. Against the first no-skill page, the owner judged it not better, with fonts too fancy. 151.3k tokens against 88.0k. Not blind, n=1, several changes at once. Not adopted. Details: `skill-os-test/website-craft/results-method.md`.
- **Color and type wording test, 2026-11-26:** two runs each of current website-create and the same with the owner-approved color and type wording, pass rule written first, pages shuffled. The owner judged all four much the same and all OK, so the rule was not met. Tokens: current 139.3k and 139.5k, new 115.5k and 126.1k; too few runs to claim a saving. Details: `skill-os-test/website-effect/` (patch, rule, results).
- **Real-site review comparison, 2026-11-26:** one run each of website-review before and after the right-customer rewrite on a public bookkeeping site. The owner liked the new review's findings-by-consequence section and found the rest much the same. The editing agent, not blind, judged neither clearly better: the new one framed customer, trust, keep and measurement better; the old one ranked a cut-off booking calendar first, which the new one buried. Tokens: 207.9k new, 200.6k old. Details: `skill-os-test/site-compare/results.md`.
- **Not shown:** the worker listed gaps but did not recommend pricing, market research or demand validation by name. A findings file was present, so the "When missing" rule was barely exercised.
- **Prior experiments, reported by the pasted handoff and not verified here:** one run per arm, lead-graded, not blind, same fictional firm. Business input changed content modestly, not looks; findings plus site used about 178k tokens against 78k with no skill. The handoff judged visual craft the weak link. The original files are not on this device.
- **Earlier website rewrite:** one scenario run per version favored the rewrite (12 against 6 of 13) with a partly circular key. One independent review predates the final fixes.
- **Local test material:** `skill-os-test/website-guard/` (patches, criteria, results, backup of the replaced local checkpoint) and `skill-os-test/tidewater-run1/` (the run).

## Open

1. Larger test: multi-page brief, 3 runs per arm (no skill; website skills; with business findings), rubric written first, a separate blind grader; record tokens, tool calls and time. Include a case with no findings file. Add to `evals/` only if the owner wants it kept. The review recommends this over further editing.
2. Fresh independent review of the final website text.
3. Untested behavior: the editorial and readiness wording, the website-brief description's effect on skill selection, website-review's summary and main-action lines, and a harder business-recommendation hold-back case. The website-review rewrite showed no clear overall gain on one real site.
4. Whether website-brief earns its place is unsettled. Do not remove it without a test.
5. Website looks: closed by the owner. Three attempts showed no clear overall improvement, and a skill advantage over no-skill is not established. Token cuts and the visual part of item 1 are parked with it.
6. Claude's SkillMesh copy is not updated or verified. `dist/skillmesh.plugin` is built for the owner to install.
7. Existing-site, new-site request: website-review now covers it. website-brief still has no fix-or-rebuild guidance or early prompt to secure access and figures. Untested: the final replacement line, a real browser review, a real owner and a real site.
8. Purchase-rule reach: installed skills do not carry the AGENTS.md rule. Adding it to the [portable project instructions](../skillmesh/skills/project-context/assets/project-instructions.md) is a proposal only.
9. [Roadmap](opportunity-roadmap.md) items such as CR-02/03 remain proposals.

**Installation:** current workstation verified 2026-11-28 at bb647be, release 0.2.0+codex.20261128081758825. Native host confirms matching payload, 24 skills and seven Serena tools. Device recovery details remain in ignored docs/installation-status.local.md.

**Next:** further commits or pushes only when asked. Real-application adoption, cross-device rollout, account usage, charges, rework and savings remain unknown.

## Latest session assessment, 2026-11-28, self-assessment

| Factor | Score | Reason |
| --- | --- | --- |
| Continuity | unknown | Task arose in this chat; later recovery of this checkpoint is unobserved |
| Decision fidelity | 2 | Draft and exact diff offered before the edit; applied after owner approval; committed only on request; no install or push |
| Evidence freshness | 1 | Final library validation ran; no behavioral before/after run |
| Retrieval economy | unknown | Not measured |
| Project/workstream separation | 2 | Application changes stayed in the application project; the new eval is synthetic |
| Review independence | N/A | No independent review of the skill change |

Provider usage, charges, total effort and savings unknown. The installed snapshot predates the App QA and App Prototype source changes.
