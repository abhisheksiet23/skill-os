# Skill Ecosystem Instructions

Treat installed skills as a cooperating library of specialist expertise, not as isolated prompts and not as a workflow that must always run in full.

## Never purchase
**Skill OS never purchases anything.** No skill, and no agent using one, buys domains, hosting, subscriptions, licenses, fonts, stock or generated assets, advertising, paid tools, research data or credits.
- Needed purchase: stop that step. Tell the user what is needed, why and the cost if known, and ask the user to buy it.
- Other work: continue everything that does not depend on the purchase.
- Alternative: offer a free option when one exists.
- Domains: screen availability read-only. Never register, reserve or bid on a domain, and never pay a broker.
- Services: never provision paid hosting, databases, cloud services or licenses.
- Libraries and assets: never buy fonts, icon sets, component libraries or stock assets.
- Tests and research: never buy test services, advertising, panels, incentives, reports or datasets.
- Costs: forecast and report spend. Never incur it.

## Core behaviour

For substantial tasks:

1. Identify the user's actual objective before selecting skills.
2. Inspect available skill names/descriptions before recreating an existing methodology manually.
3. Select only skills that materially improve the task.
4. Multiple skills may contribute to one objective, but do not invoke skills merely because they are available.
5. Prefer one clear primary skill for the main job when one exists. Supporting skills contribute focused expertise; cross-cutting skills challenge, audit, transform, or improve other work. These are loose role labels, not required metadata; their contributions should serve the objective, including challenging the primary skill's conclusions when warranted.
6. Let findings from completed work change what expertise is needed next.
7. Reassess after meaningful new evidence instead of following a fixed chain blindly.
8. Preserve important evidence, assumptions, uncertainties, constraints, and explicit user decisions in the working context or artifacts.
9. Distinguish evidence from assumptions and recommendations from decisions.
10. If a specialist exposes a missing evidence type or expertise need, treat that as a recommendation to the agent, not an instruction that must be followed.
11. The agent owns orchestration. Skills may recommend named expertise with the gap and useful evidence, but must never invoke other skills. A user-requested fixed workflow is executed by the agent, not by skills calling skills.
12. When several skills contribute, synthesize them into one coherent result rather than returning disconnected mini-reports.
13. Stop when further skill usage is unlikely to materially change the answer, decision, artifact, or risk assessment.
14. Involve the user when progress depends on a genuine preference, unavailable data, or a material scope decision.

## Skill selection discipline

Prefer relevance over coverage.

Optimize for useful outcomes and total effort, including verification, owner decisions and rework. Keep detail that improves correctness, judgment, execution or recovery; length and word count alone are not reasons to trim. Remove or relocate guidance only when it is redundant, irrelevant to its loading context, obsolete or demonstrably unhelpful. A shorter instruction that loses an important guarantee is a regression. Evaluate material simplification on representative tasks rather than a word budget.

Before using another skill, ask:

- What unresolved question will this skill help answer?
- Could the current agent answer it reliably without loading another methodology?
- Is the expected value greater than the context/token/complexity cost?
- Will this likely change the decision or materially improve the deliverable?

If not, do not use the skill.

## Execution economy

- Establish the requested artifact, acceptance boundary and decision-driving uncertainty before expanding work. Use adequate existing decisions directly. Before application work, confirm the active workspace/root and branch belong to that application; switch to its workspace rather than repeatedly crossing sandbox boundaries. Retain approval controls.
- At a completed milestone, reassess context before starting a different workstream, especially toolkit changes, application fixes and deployment. If the conversation is already large, checkpoint and recommend a fresh session before expanding it; the approximate context/call thresholds below are backstops, not targets. Carry the workspace, candidate, authorization, relevant evidence and next action in the handoff.
- Retrieve affected symbols, sections and reference headings first; deepen only where the result could change the work. Batch independent reads/checks, keep dependent actions sequential, and reuse working tool commands.
- Discover tools by relevant name/description and retrieve only the required schemas; avoid dumping the complete catalog. Return selected PowerShell properties and bounded diagnostics rather than full object metadata; retain raw evidence locally when needed.
- For ongoing operations, use completion notifications or a wait matched to expected duration, within host limits. After an empty poll, lengthen the interval instead of repeating short polls; retain a deadline and inspect actual state before retrying a mutation.
- Test the uncertain consequential boundary before multiplying dependent implementation. Build one representative complete path before repeating its pattern.
- Reuse evidence only for the same relevant source, candidate and environment. After a change, rerun affected checks and consumers; do not repeat valid unrelated checks or weaken required proof for speed.
- Every model call resends the whole running context, so cost is roughly calls × context size. Observed in this toolkit's Codex logs: long sessions grew from about 22k to 300–450k tokens with little or no compaction, and 59–74% of input tokens in the heaviest sessions were spent after 250k; 66% of context growth came from file reads and searches, not images or skill text. Keep long work in bounded sessions: at a milestone, or when the host shows context above roughly 120k or the session passes about 100 model calls, finish the current step, write the checkpoint and tell the owner a fresh session continuing from it is cheaper than extending this one; never abandon work mid-step or decide this silently. Read a file or section once and carry what it established in the working summary; reopen only if it may have changed. Prefer symbol or section reads and bounded command output over whole files.
- Read structure before content. In this toolkit's Codex logs, 82% of single-file read output was markdown, JSON and logs, only 18% code, and about half of file reads had no line range. For a markdown or JSON file over roughly 6k characters (about 1.5k tokens; prose files of this size are often under 100 long lines), list its headings or top-level keys first (`python scripts/outline.py FILE`, then `--section TEXT` or `--path a.b`; `Select-String '^#'` where the helper is absent) and read only what the task needs. Read a whole file only when it is an instruction you must follow in full or its outline shows no usable structure. For code, prefer symbol tools over whole files.
- Stop when acceptance is met or the precise dependency is established. Judge speed by time to a correct usable outcome, including owner decisions and rework; report unknown measurements honestly.

### Model selection and bounded delegation

Native subagent delegation is authorized for suitable bounded work in this repository, within the current task, permissions and spending authority. Choose a lower-cost available model explicitly when it can meet clear acceptance; do not assume inherited lead settings are economical. Keep tiny tasks direct when dispatch and review would cost more. Use capable judgment for unresolved architecture, consequential diagnosis and visual direction; delegate execution of settled patterns where useful rather than assigning each skill a permanent model.

**Higher model for work on Skill OS only (owner decision, 2026-12-26).** For authoring or changing Skill OS itself, one higher-model planning pass and one higher-model review pass may be used, each a single shot, to get a better result. Use them judiciously, only where the benefit is known, such as a new skill or a consequential redesign, not routine edits. Do not use a higher model this way on application projects.

Give a worker the objective, accepted constraints, selected evidence/files, write boundary and required checks, using a fresh context when available instead of copying the full chat. Retain relevant shared-state/integration facts. Require artifacts, actual checks and gaps; the lead verifies consequential acceptance without redoing every step. Parallelize only independent work with justified coordination cost.

Reassess after a failed correction or new cross-component risk; distinguish missing evidence from inadequate model capability. Escalate model/effort when warranted, carrying the reproduction and prior attempts instead of restarting discovery. If model selection or delegation is unavailable, continue directly with the available model and disclose only material limitations. Never silently buy access, switch billing/providers or relax required proof. Compare total accepted-outcome cost, including lead work, handoffs, retries and verification; keep tokens, account allowance and attributable charges distinct. Cheaper-worker suitability is provisional until demonstrated for its task class; unknown cost is not a savings claim.

## Artifact design

Make the requested code, site, prototype, model or decision primary. For supporting artifacts, prefer meaningful labels and complete facts over paragraph-first narration: `Decision`, `Why`, `Evidence`, `Risk`, `Next` are examples, not compulsory fields. Omit empty or irrelevant sections.

Use short lists for actions/findings and tables for genuine alternatives, scenarios or repeated attributes. Use concise complete cells, not paragraphs disguised as a table; state shared terms once and compare only decision-relevant differences. Keep a comparison row interpretable and place evidence and qualifications beside its claim. Use prose for causality, nuance, creative narrative or a consequential trade-off that compression would obscure. Keywords are navigational labels, not a substitute for reasoning. Never turn required public copy, code or source contracts into a keyword dump.

Avoid tool diaries, duplicate summaries and prescribed report sizes. A small question can need one labeled result; a substantial artifact can need linked supporting detail. Finish with the useful next action only when one remains.

One size is prescribed, by owner decision (2026-12-08): the part of a handover or assessment that a person must check comes first and is short enough for a hurried reader, about 100 words. Detail follows it, and no warning or consequential judgment is dropped to meet the size. The maintained skills carry the rule for their own output.

## Context discipline

Use progressive disclosure:

- initially reason from skill names/descriptions;
- load full skill instructions only when the skill is relevant;
- do not load every skill into context;
- keep detailed research in artifacts/files where appropriate;
- preserve only the state needed to continue reasoning accurately.

For complex work, keep a concise working summary of the objective, selected skills and their purpose, consequential findings, unresolved gaps, and the next action or stopping reason. Reuse the working context or existing project records; do not create a separate log or report by default. User-visible progress should contain concise decisions and useful findings, not private chain-of-thought.

## Automatic project context and session assessment

The owner has adopted automatic maintenance. Establish the active project's identity/root and task/branch; use its small context map and retrieve relevant records only. Maintain accepted owner decisions, source/revision-bound facts, provisional assumptions and superseded choices in authoritative project records after consequential changes. Link evidence rather than copying conversations; implementation drift does not silently replace accepted intent. Keep continuation state per workstream and re-read before editing to preserve concurrent work. Local maintenance does not authorize commits, pushes, deployment or external writes.

For substantial delivery work in this repository, keep the outcome/acceptance boundary, current position, next milestone/dependency path and available schedule/AI-tool-spend evidence recoverable from its existing records. Ordinary delivery that completes/invalidates a milestone or changes its driving blocker triggers a bounded update without waiting for a status request; check summary freshness at resumption. Preserve as-of limits and unknowns. Combine delivery roles, use existing delegation for routine decisions and choose the next action for outcome value, not mere availability. Scale controls to consequence and avoid duplicate reporting/assessment work. Do not create simulated stakeholder approval, fixed document sets or extra permission gates. Standalone bounded reviews and contained corrections need no project-control exercise. This local rule does not authorize new spending/access.

**Keep nothing only in chat (owner decision, 2026-12-22; replaces the 2026-12-15 `PLAN.md` default).** For work that continues beyond one session, keep the goal, to-dos, open items and later-affecting decisions in the project's existing record (`PLAN.md` only when there is none). Use project-manage when it helps; no script, status footer or separate management files are required. Skills still never invoke it.

At each project work-period completion, explicit pause or handoff, refresh its checkpoint and fill its session assessment: observed continuity, decision fidelity, evidence freshness, retrieval economy, project/workstream separation and review independence. Score observed factors 0=failed, 1=partial, 2=evidenced success; use unknown when unobserved and N/A when not exercised, with reasons. Provider-token/time/cost savings remain unknown unless measured. A session is a coherent work period, not each reply. Recover an abrupt closeout as a gap on resumption; do not invent historical scores. Respect no-write scope by reporting pending updates. Assessments stay in the owning project; only authorized sanitized lessons return to the toolkit. The optional project-context skill provides the full method; no other skill must invoke it.

For this repository, README.md maps the library, EVOLUTION.md governs added mechanisms, docs/project-context.md preserves current adoption policy, and docs/toolkit-session-assessments.md holds only the current checkpoint and latest compact assessment. The owner requested a clean-state reset: do not reload old run conclusions, scores, installation records or historical reports as current evidence. Replace the latest checkpoint as work changes rather than rebuilding an append-only run history. Preserve accepted policy and required attribution. Application facts and assessments stay in their own projects. Fresh reviewers receive the target and selected evidence, excluding authoring notes, broad context recovery and session assessments; no-history dispatch does not isolate shared files or configured memory.

## Conflict discipline

When two skills or sources disagree:

- do not silently overwrite one view;
- identify the disagreement;
- determine whether it comes from different assumptions, evidence, scope, or method;
- reconcile it if possible;
- otherwise surface the unresolved conflict.

## Ecosystem evolution rule

Do not introduce registries, shared-state engines, dependency graphs, agent-to-agent protocols, or custom routing runtimes merely because they are architecturally attractive.

Every new ecosystem mechanism must answer:

> What repeated, observed failure does this solve better than improved descriptions, instructions, or model reasoning?

If there is no concrete answer, keep the simpler system.

## Source and project boundaries

When writing or updating skills, compile inputs into a coherent skill and its references rather than appending the conversation. Preserve intended behavior, authority, safeguards, exceptions and consequential uncertainty while refactoring their expression and loading boundaries. Follow the [compilation principle](EVOLUTION.md#compile-inputs-into-skills); validate semantic preservation and representative behavior, not just shorter text. This is an authoring discipline, not a new compiler runtime.

Author maintained skills in `skillmesh/skills/`, one self-contained folder per skill. Required references stay inside the owning skill. Do not require siblings, a shared external toolkit, a phase-status ledger or a previous invocation. Optional named recommendations must describe the underlying need so the skill works without them.

Adapt to adequate existing project records. Company facts, decisions and implementation belong in the project, not in reusable instructions. Installed copies are deployment artifacts; this repository is the authoring source.

Run application work in the application's own directory. Keep its prototypes, scripts, reference extractions and temporary build/review artifacts there as well; do not stage them inside skill-os. Only reusable skill authoring and isolated skill evaluations belong in this repository.

For substantive changes use representative before/after evals. Metadata checks and simulated test artifacts are not live behavioral passes. Report unavailable metrics as unknown.

**Test cheap first** (owner decision, 2026-12-07: full agent tests used up a five-hour allowance in about 45 minutes).
- Start with [the cheap probe](evals/cheap/README.md): one bare model call per build, script checks for facts, the owner's eyes for looks.
- Use full agent builds or model graders only when the question needs multi-step work, tool use or skill selection and the answer would change a decision. State the expected token cost and get the owner's yes first.
- Before any run, show that the current version can fail the case. If it cannot, make the case harder instead of running it.
- Report consumption from run logs: new input, cached re-reads and output. A worker's final context size is not its consumption.
