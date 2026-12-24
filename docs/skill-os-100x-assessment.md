# Where could a much bigger Skill OS come from? (static assessment)

2026-12-23. Desk study of outside work against this library. No tests were run. Ideas here are hypotheses, not decisions.

## Verdict

- No source read supports a 100x gain from skills. The measured gains are percentage points.
- Skills help most where the agent otherwise fails and lacks a specific procedure. Our tests mostly used tasks the plain agent already passed, so they could not show this.
- A much larger gain, if it exists, would come from more trusted unattended work: checks the agent cannot talk its way past, then longer and parallel runs.

## What outside work found

| Finding | Source | Strength |
| --- | --- | --- |
| Curated skills raised pass rate from 33.9% to 50.5% on 87 tasks. All 8 domains gained; software engineering +11.6 points | [SkillsBench](https://arxiv.org/html/2602.12670v4) | Read in part |
| 1 to 3 skills per task gained about 18 to 19 points; 4 or more gained 10. "Comprehensive" skills gained 0.7 (only 5 tasks) | same | No significance tests |
| Skills the agent wrote for itself while solving scored 8 to 11.5 points below no skills | same | Not the same as agent-drafted, owner-reviewed skills |
| 13 of 87 tasks did worse with skills | same | |
| Repository context files did not generally improve success and added over 20% cost. Instructions were followed; overviews did not help | [AGENTS.md study](https://arxiv.org/abs/2602.11988) | Abstract only |
| A planner, builder and independent evaluator built much richer apps than one agent: 6 hours and $200 against 20 minutes and $9. With a newer model, parts of the harness became unnecessary | [Anthropic harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps) | One vendor's examples |
| A loop of plan, work, review and record the lesson, with recorded lessons fed back | [Compound engineering](https://every.to/guides/compound-engineering) | Practice, no measurements |
| Keep or drop learned skills by whether they improve a checker's result | [CODESKILL](https://arxiv.org/pdf/2605.25430) | Search summary only |
| Agent-written skills can carry poisoned content forward | EVOMAL, seen in search | Search summary only |

Others package workflows: Superpowers (enforced tests and review), Spec Kit and OpenSpec (specification files), BMAD (role-based planning). These descriptions come from third-party blogs.

## Skill OS against this

| Area | Now | Gap |
| --- | --- | --- |
| Content | 25 skills, mostly general method a strong model partly knows | Little that is demonstrably unknown to the model |
| Size | `SKILL.md` about 500 to 2,600 words; several skills total 5,000 to 12,000 with references | Possible overload; word counts are not SkillsBench's categories |
| Checks | Three helper scripts; acceptance is mostly written instruction | Almost nothing fails mechanically |
| Proof | Few one-run comparisons near the ceiling | No skill has a task it is known to fix |
| Learning | Records and memory; lessons added by judgment | No rule that a lesson must change a result |

## Theoretical ideas

| # | Idea | Why it might work | Cheap test that could kill it |
| --- | --- | --- | --- |
| 1 | **Every skill earns its place with a failing case.** Keep a task a plain agent fails and the skill fixes | Gains appear only where the baseline fails | Try to build one for three skills. None found means those skills add little |
| 2 | **Ship checks with skills.** Turn rules into scripts, tests or a browser pass | A failed check cannot be skimmed past | Same task, rule as text against rule as check; count misses |
| 3 | **Independent evaluator** that runs the product against agreed "done" criteria | Strongest outside example for long work | One app slice with and without; compare defects found and cost |
| 4 | **Proven-lesson loop.** A failure becomes a check or a line only if it flips that case | Compounds without bloat or self-written noise | Five real failures; see how many become lasting, verified fixes |
| 5 | **Small and specific.** At most about three skills a task; core short, detail on demand | Focused skills did better | One large skill against a compact version on a failing case. A loss of any guarantee rejects it |
| 6 | **Retire with each new model.** Rerun the cases; delete what the plain model now passes | Harness parts expire | Cheap once idea 1 exists |
| 7 | **Parallel attempts, checker picks** | Turns spare compute into quality or speed | Three attempts against one on a failing case; needs idea 2 first |

## Suggested direction

Turn Skill OS from a library of advice into a library of **skill + failing case + check**. Start with idea 1, because 2 to 7 need cases to measure against. This could show which parts matter; it does not promise a multiplier.

It also meets an existing rule: before any run, show the current version can fail the case ([AGENTS.md](../AGENTS.md)). Full agent runs still need a cost estimate and the owner's yes.

## Limits

- Two 2026 papers on self-improving agents would not open as text ([2612.07455](https://arxiv.org/pdf/2612.07455), [2608.02636](https://arxiv.org/pdf/2608.02636)); nothing here rests on them.
- The search was one short pass, not a systematic review.
- SkillsBench tasks were chosen to need domain procedure, so its gains may not carry to everyday app work.
