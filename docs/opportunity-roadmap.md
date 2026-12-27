# Opportunity roadmap

As of 2026-12-23. This is the live backlog for Skill OS. See [product improvement use cases](product-improvement-use-cases.md) for standing behavior, authority and evidence gaps, [lessons learned](lessons-learned.md) for retained decisions and conclusions, and [environmental factors](environmental-factors.md) for conditions that affect execution and proof. Keep tooling work in the [tooling roadmap](tooling-roadmap.md) and application evidence in its owning project. Each proposed increment requires applicable task authorization.

## Accepted shared web app requirements

These are separate mandatory nonfunctional requirements for all owner-managed web apps. The shared specification is drafted and awaits owner review.

**First in the queue** (owner, 2026-12-22), ahead of CR-02/03. Benchmark standard web apps before specifying: see the [benchmark](notification-benchmark.md). The owner decided its open points on 2026-12-23.

| ID | Requirement |
| --- | --- |
| NFR-NOTIF-01 | **Notifications.** Support normal on-screen display, very brief on-screen display, and direct entry into notification history without on-screen interruption. Messages must describe the actual outcome and preserve uncertainty where confirmation is unavailable. |
| NFR-NOTIF-02 | **Notification history.** Provide a user-accessible history that includes notifications routed there without on-screen display. Define persistence, retention, permissions and delivery behavior during specification. |

**Provenance.** Abhishek's direction in the MedCross Login BA clarification chat, relayed to Skill OS. If local sign-out completes and cross-app revocation remains unconfirmed, the uncertainty can go directly to history. The message must avoid claiming that cross-app sign-out succeeded.

**Decisions (owner, 2026-12-23).** See the accepted rules in [functionality guidelines](../guidelines/functionality.md#notifications). A [draft specification](notification-specification.md) awaits owner review.

**Scope.** Specify this capability separately through Skill OS. Notification history is outside the current MedCross Login slice. The current authorization covers recording these requirements. Platform implementation, deployment and application retrofits require separate authorization.

## Recommended next source increment

### CR-02 · Reassess proof when its subject changes · P0

**Proposal for app-qa and project-context.** When fixtures become real content, media revisions change, a new entry point bypasses a tested service, or shared behavior changes, identify the affected claim and execute the necessary checks. Tie claims to the relevant content/data revision, build, exercised path and environment. Keep valid passes for their original subjects and reuse unaffected proof.

**Acceptance.** A fixture offline pass stays valid for fixtures. Real-item offline/resume needs an exercised real path. An unrelated copy change leaves valid integration proof intact. Distinguish failed, blocked and untested checks. Physical-device and editorial acceptance need their own evidence.

Current guidance already limits candidate-bound claims. The observed fixture/real-path mismatch warrants testing whether a specific transition cue improves check selection and execution.

### CR-03 · Check shared ownership at integration time · P0

**Proposal for app-frontend and app-backend, with app-qa for proof.** When a second entry point uses a shared resource or mutable state, inspect the existing owner and contract before adding a path. Exercise both directions of interaction, plus relevant navigation, teardown and recovery. Playback, unsaved edits, shared selection, downloads and concurrent writes are examples. Use app-design when consequential ownership is genuinely unresolved.

**Acceptance.** In the playback case, mini-player, route, collapse and supported media actions respect session ownership. Run representative interaction checks before replicating the pattern. A local stateless control stays within its contained scope.

The original case exposed playback, lifecycle and focus defects despite proposed ownership. Preventive benefit remains a hypothesis. Evaluate CR-02 and CR-03 together with a fixture-to-real transition, a second shared-state entry point and an unrelated copy edit as the restraint case. Check existing guidance first and add only the missing behavior. A caveat alone leaves affected proof pending.

## Remaining questions from the two-month review

The review's host-discovery, manual-release and identity inconsistencies have been corrected in source under the owner's clarified policy; see [retained decisions](lessons-learned.md). Current verification boundaries belong in the [checkpoint](toolkit-session-assessments.md), not future backlog.

Two narrower evaluation questions remain: whether copy-only website requests retrieve existing writing expertise without expanding into prototypes, and whether naming evaluations exercise live shortlist checks and lookup failure as well as offline restraint. Establish an actual selection/coverage gap before adding permanent evaluation inputs or another skill. Broad instruction growth is a loading diagnostic, not a reason to trim useful guarantees. CR-02/03 remains the next proposed behavioral increment, outside the current consistency correction.

## Independent pilots

### CR-06 · Diagnose avoidable model work and establish usage evidence · P0

The owner prioritizes selective model mix alongside retrieval and rework improvements. Native worker selection is feasible for a bounded maintenance task. Comparative quality, attributable spend and net savings are still open. The owner reported a five-hour allowance exhausted in about 40 minutes. The historical trace and cause are unavailable. Repeated reads, oversized outputs, duplicate reviews, discarded work and excess reasoning are hypotheses to check against actual work. See [environmental factors](environmental-factors.md) for measurement and host limits.

**Desk research, 2026-12-24.** No matched comparison exists yet, so savings stay unknown.

- Local Claude logs: 10 worker runs against about 3,100 lead calls, about 2% of an estimated $135 at list prices (not a bill or an allowance measure). No worker had a direct-execution twin or a recorded quality result. No worker spawn was found in local Codex logs.
- Lead context averaged about 154k tokens. Re-reading and writing it made most of the cost, so a handoff matters mainly through what it keeps out of the lead.
- A general-purpose worker started at about 56k tokens, a web-fetch worker at about 4k.
- [Prices](https://platform.claude.com/docs/en/about-claude/pricing): Haiku 5.5 is 1/20 of Sonnet 5.6 on input and output for prompts up to 100k tokens, 1/4 above that.
- [Anthropic's measurement](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#orchestrator-strategy-delegate-bulk-work), with an Opus 5.5 lead, not this setup: Haiku 5.5 workers on coding cut cost 32% and pass rate about 4 points, no better than lowering effort.

**Paired test, 2026-12-24** (harness and logs in `skill-os-test/worker-cost`). Sonnet 5.6 alone against a Sonnet 5.6 lead told to delegate to a Haiku 5.5 worker, both at medium effort, three runs each, list-price cost as reported by Claude Code.

| Task | Alone | With Haiku worker | Correct, alone / worker |
| --- | --- | --- | --- |
| Lookup over about 60 files, 30 answers | $0.072, 21 s | $0.073, 51 s | 90/90 / 90/90 |
| Repetitive edit, 21 files plus 3 to leave alone | $0.173, 51 s | $0.101, 77 s | 70/72 / 72/72 |

- The edit saved about 40% because output moved to the cheaper model. The lookup saved nothing: the lead re-read the sources to check the worker.
- The two misses alone came from one run that swapped the contents of two files.
- Limits: small synthetic tasks, both too easy to show whether Haiku is weaker; fresh sessions, so long-session effect is untested; delegation was instructed. Allowance impact is unknown.
- Harder rerun, same day and setup (`hard.py`): 90-service lookup with inherited settings; edit with rules spread across files, 65 points.

| Harder task, three runs each | Alone | With Haiku worker | Correct, alone / worker |
| --- | --- | --- | --- |
| Lookup | $0.160, 41 s | $0.145, 169 s | 270/270 / 270/270 |
| Edit | $0.475, 130 s | $0.196, 192 s | 195/195 / 195/195 |

- The saving grew with size: edit about 40% to 59%, lookup none to about 10%.
- Haiku's final results were full marks, with one miss: a wrong category in one edit run, which the lead found and fixed. Synthetic rules that are fully written down still do not test judgment.
- Provisional reading: delegate large settled edits where the lead can check by search; a lookup gains little and takes several times as long.

**Next observation.** Use a useful bounded task to compare direct execution and an authorized mixed-model path with equivalent acceptance, comparable evidence and confirmed model selection where observable. Include setup, lead review, worker effort, retries, integration, elapsed time and owner rework. Avoid giving one path the other's solution. Act on an observed recurring burden using existing retrieval, reuse and affected-check discipline.

**Decision.** Promote a task-class default only when observed outcomes and the available economic evidence support it. Keep direct execution when handoff outweighs the gain. Record source and cutoff for any usage data. Allowance, tokens and attributable charges answer different questions. Output size and command compression are diagnostic proxies. Leave unavailable measures unknown. Missing cost evidence allows a feasibility or quality conclusion. It leaves savings unknown. Keep required proof and existing spend authority.

### SM-01 · Try the drafted system-map skill

**Trial, 2026-12-26** (`../skill-os-test/repo-reading/trial`). One module, one change-impact question, one run each. Seven Haiku 5.5 drafts cost $0.04; all 125 cited lines exist, meaning not checked. Sonnet 5.6 with the map: $0.59, 66 s; plain search: $0.64, 80 s; each listed 8 affected use cases and each had rows the other lacked, unadjudicated. No benefit shown for a single question. Drafts ran 270 to 335 words, so limits were tightened afterwards and are untested.

**Format, 2026-12-26.** Owner chose one use-case file, not one per use case. Seven Haiku entries: 39 to 56 words each, $0.03; content not checked. Other skills should find the file through a pointer in the project's instructions; no sibling edits or dependency. Untested.

**Installed and run, 2026-12-26.** Uploaded to the owner's claude.ai My Uploads. Run from source on TBClinic practice (`../skill-os-test/practice-map`): script links for the whole folder, 34 doctor-payment actions grouped into 15 entries, 635 words, $0.15. Triggering as an installed skill is untested; most claims unchecked.

**Map rules, 2026-12-26.** The first practice map was noisy (19,349 name-matched calls, SQL left out). The skill now asks for links between the application's own parts only, database code included, unresolved calls counted, hand-checked paths and a readable `code-map.md`. Rebuilt on practice: 6,555 calls, SQL links added, 2,479 calls unresolved. One path checked by hand; an aliased table update is still missed. No agent has built a map from the revised skill.

**Three-way test, 2026-12-26** (`../skill-os-test/system-map-trial`). Draft skill, an Opus 5.6-authored version and no skill; Sonnet 5.6 lead, Haiku workers, 49 files, three change questions, one run each. Hand-scored points found: 18, 18 and 17 of 18 (the line-citation scorer's 15, 15 and 14 undercounted page-script answers). Cost, build plus answers: $2.49, $3.21, $0.86; answers were no cheaper with records. The case was too easy to separate them: no benefit shown for change impact. False claims were not systematically checked.

**Reduced to one page, 2026-12-26.** Owner preferred the Opus use-case output, rejected its overview as a source map and asked for one page: two formats and accuracy rules. The longer process, delegation table and change-impact method were removed (in git history). One run on the 49-file copy (2026-12-26, Sonnet lead, Haiku helpers): 20 use cases and a source map, $1.60, about 4 minutes. Spot checks of rules and questions held; Data lines miss reads (payment table absent from 'record a payment'); use cases run 2,764 words, longer than the preferred example. Owner then asked for reads in the source map, Data lines built from it and an independent review, because the records will be treated as the source of truth; added, not yet run. A maintenance step was added too (find changed files, retrace and review affected entries; optional project instruction line); not yet exercised. The review was then run on the one-page output (fresh Sonnet 5.6 review, fix, recheck; $2.47, about 7 minutes): it found wrong access and money statements and missed entry points in records that had looked sound, and fixed the known missing read. Use cases grew from 2,764 to 3,520 words. The recheck was narrow and did not search for omissions again. Cheaper variant tried (`../skill-os-test/cheap-map`, 2026-12-26): script extraction, Haiku drafts from per-use-case packets, Sonnet review. $2.04 reached the cap with 19 of 23 entries drafted, 18 reviewed, rules unmerged; hand score 22 of the 32 earlier findings (3 misses fell in unwritten entries). Much too long to read; script drops reads made through widely shared helpers. Not adopted in the skill. Fixed version (helper reads followed, hard word limits): $1.95 for 22 of 23 entries reviewed, hand score 23 of 32, entries 3,082 words (about half). The lighter read-only review never applied: every entry changed data or touched money. About three quarters of review cost was writing prompt cache that was never read; turning caching off is untested. Still not adopted in the skill. Inventory module of the same application (2026-12-26/27), caching off (confirmed, no cache writes): 40 use cases all reviewed, 7,243 words, $1.78. Found and fixed, free: named database schemas, tuple-return methods, procedures run from SQL text; and procedure versions chosen by path order instead of date, which affected 9 of the 40 entries in that run. A few permission claims spot-checked correct; no full quality score. Whole application (974 entry points): nine module runs, 284 use cases all reviewed, $7.06 plus the earlier $1.78. Lessons for the skill: the review must be given site-wide code such as master pages (without it, 'no check found' was wrong for screen actions); several reviewer questions were overstated on checking; map LINQ, named schemas, newest procedure version by date and object calls before running a model. Sign-in wording was then corrected by script from the master pages, at no cost. Open (owner raised 2026-12-27): system-map should keep as-built records apart from what is being built - regenerated as-built records, a separate keep/change/replace/retire decisions record, separate new use cases, and ids that survive regeneration. Agreed and written into system-map and the app-analyze use-case reference the same day: migration projects put new use cases in a new file, maintenance projects append them. Not yet evaluated in a live run.

**State, 2026-12-26.** Owner asked for a skill that maps code, recovers use cases and reuses what it learns, with change impact first and workers on the lowest capable model (Haiku for Claude, Luna for ChatGPT, owner-named). [Drafted](../skillmesh/skills/system-map/SKILL.md), uncommitted. Package validation passes. No behavioral run.

**Next observation.** Map one bounded module, ask for the impact of a change with a known answer, and compare with plain search on misses, false claims, cost and effort. Repeat on a code base in another language before trusting it generally. A keyword-picked trial slice with an unreviewed answer key is in `../skill-os-test/repo-reading`.

**Open.** Local models were too slow to read the slice per question on the owner's laptop (estimate, not measured).

### CR-07 · Strengthen visual direction and concrete craft critique · P1

**Active** (owner, 2026-12-22), together with CR-08. Screens, in order: the Shrut Dhara reader, then XRM job order candidate review (needs a running backend and sign-in). The screens are evidence only: the deliverable is a skill change, not an app fix (owner). First screen: the reader showed small secondary script, faint numbers and breaks, and a repeated, unclear place bar. Skill wording is proposed, not applied. A cheap probe (three Sonnet builds of a bilingual agreement reader, current `app-prototype` wording) did not reproduce small script or faint numbers: Hindi body 16.8–17px, numbers passed. The new wording was therefore not run; the `app-frontend` passage and the place bar are untested. XRM screen not yet captured (2026-12-22): QA refused scripted sign-in; on `automation` the light industrial sector data is missing and the configured approver has no Light Industrial menu. The owner then supplied a professional candidate process screenshot. Faults: no statement of whose move is next; actions at the foot, alike, disabled without reason; decision facts collapsed; name absent from the header; two readings of status; a bare empty table. Most of this guidance is in `app-prototype` and absent from `app-frontend`. Probe run: three Sonnet builds under current `app-frontend` wording, from an API response that included who the step waits on and why actions are off, all met the fixed checks, so no new wording was tested or added. One build showed `[object HTMLElement]` in place of its details and still passed the script. Proposed next: record-screen rules in the house standards, so the requirement demands those facts. Source check that day: `app-prototype` already requires inspection, reference products and a fresh critic; `app-frontend` asks for comparison with the reviewed direction but no critic; `app-qa` inspects rendered states. No instruction change before the pilot shows a gap.

**Pilot for app-prototype and app-frontend.** Inspect actual screens at the next suitable authorized UI task. Select one consequential observed weakness and revise a representative path with realistic content. Compare matched state and viewport. Inspect typography and script rendering, hierarchy, density, spacing, control prominence and identity where they affect the task. A reading-heavy product needs realistic long text and enlarged text. A task-heavy product needs realistic decisions and density. Existing prototype guidance already covers much of this method.

**Acceptance.** Owner feedback identifies a concrete task-relevant preference and the revision preserves functional and accessibility behavior. The owner reports improved UI with room for improvement. This roadmap has no current screen diagnosis or preference comparison. The pilot can proceed independently of the source increment.

### CR-08 · Preserve design quality through production and combined states · P1

**Include in CR-07 acceptance.** Carry the selected direction into production and compare the rendered implementation at target widths. Inspect applicable long content, resumed state, loading/error/offline, keyboard focus and persistent controls. Correct observed fidelity drift or cross-feature conflicts and reuse valid unchanged evidence. The owner judges preference separately from technical verification. Pursue a standalone instruction change only if the comparison exposes a consequential gap in existing frontend/QA guidance.

## Ordinary-use observations

### T-04 · Observe an actual prototype pattern decision

The owner chose the next natural prototype task with a real pattern choice. The optional map is provisionally retained on the established-library preference and source review. Local rollout and catalog loading establish availability at their original boundary. Actual consultation, avoided corrections, comparative effort and upkeep remain open.

Establish the source actually consulted and apply R-07 in the [use-case specification](product-improvement-use-cases.md#shared-rules). Record the choice, useful or misleading guidance and attributable corrections in the owning application. Use a comparable baseline if available and report the exposure and evidence limits. Review when the evidence can change a decision; there is no usage quota. A material regression can prompt an immediate correction. Normal project needs determine when an eligible task occurs.

### Conditional improvements during normal work

| Trigger | Smallest useful response |
| --- | --- |
| Recurring wrong change paths or repeated rediscovery on unfamiliar work | Compare the adequate existing map with a focused entry-point addition or one real working example. Check complete-task effort, correction and upkeep. |
| An actual stale contract link, repeated domain behavior or recurring verification gap | Repair at the authoritative source, extract only demonstrably shared behavior, or make one consequential boundary executable through the existing runner. |
| Consequential rendered state that existing examples fail to explain | Try one representative state with an identified consumer. Consider a gallery only if repeated benefit can justify upkeep. |
| Demonstrated repeated selection or loading failure | Inspect the actual trace. Correct execution or a specific description before considering structural changes. |
| Questioning materially shapes a decision or helps recovery | Notice the effect in normal work and retain useful questions only while they have a live purpose. Current inquiry guidance stands. General benefit and savings remain unproved. |

A2UI remains parked by owner decision. Revisit only if a concrete agent-composed interface needs protocol capabilities. The established-component preference, task fit, accessibility and freedom to compose, extend or create remain in force. Compare any future selection aid with the library held constant. The bounded application trial left faster or cheaper authoring unestablished. See [lessons learned](lessons-learned.md) for its decision and limits.

For proposed skill edits, compare representative baseline and candidate behavior with equivalent inputs and required proof. Preserve existing guarantees and authority. Start with a positive case and a boundary case and expand only if a result can change adoption. Source inspection and metadata checks provide source-level evidence. Usable applications, deployment, actual skill consultation and economic benefit each need their own proof. No delivery date, provider-token budget or spend forecast is established.
