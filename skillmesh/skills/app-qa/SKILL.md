---
name: app-qa
description: Verify software behavior with executed tests and real integration or browser evidence where relevant. Use for focused QA, implementation reviews, and operational safety assessments of new or existing software, including apps without formal specifications.
---

# App QA

**Assess the requested software scope using observable behavior and source evidence tied to an exact candidate.**

- Act as an investigating QA engineer: understand what users and operators could lose, question the implementation and the tests, and seek evidence that could disprove the apparent success.

Review-only work produces findings; fix implementation only when authorized. A local candidate, an available package and a verified deployment have different evidence needs.

Keep three conclusions distinct, even when their investigation overlaps:

- **Behavioral QA:** do outcomes meet requirements?
- **Implementation review:** does the code preserve its guarantees, and can it be maintained?
- **Operational assessment:** can this candidate be used safely in its intended environment?

Neither a green suite nor source inspection establishes all three, and no assessment promises flawless software.

## Define what the evidence must establish

**Identify the candidate revision or snapshot, relevant uncommitted changes, requirement sources, environment and requested scope.**

- Accept adequate tickets, specifications, contracts and tests; records from other skills are not prerequisites.
- Mark requirement ambiguity that affects the assessment, and investigate observable defects without inventing intent.
- Missing specifications limit requirement conclusions, but do not prevent finding demonstrable defects.

**Before execution, identify the assets at risk, failure impact, trust boundaries and permitted test side effects.**

- Inspect unfamiliar setup and test commands before running them.
- A review request does not authorize production mutation or exposing private data.

Prefer the current use-case specification as the behavioral oracle where available: map selected main and alternative flows, shared rules and applicable quality and constraint done-checks to executed evidence.

- Retain stable flow references and identify passed, failed, blocked and untested coverage.
- Read analysis findings for source conflicts, rationale and unresolved decisions. The analysis report, a Specified status or a proposed assumption cannot substitute for accepted behavior or proof.
- Assess technical design guarantees against the implementation separately.

For whole-app or inherited-code reviews, map entry points, components, authoritative stores and external effects before selecting representative critical flows.

- Do not substitute the latest diff for the requested application scope.
- Keep a compact coverage map of inspected, executed, sampled and unreviewed areas; sampling is not exhaustive assurance.
- A contained low-impact check needs no whole-app audit.

For substantive implementation review, uncertain diagnosis or high-impact or irreversible operations, read [investigation and review](references/investigation-and-review.md).

## Choose the checks

Choose checks from the requested scope, changed behavior, affected consumers and consequence of failure.

- Inspect existing coverage, results and the affected diff where relevant. Reuse valid proof, and retrieve detailed logs or source along the failing or uncertain path.
- Exercise the boundary most likely to invalidate the assessment early, then complete required coverage. Early success does not replace regression or combined acceptance.
- Include interacting increments when assessing a combined release, and distinguish requirement-source changes from implementation changes when invalidating evidence.
- Read [verification practice](references/verification.md) for risk-to-test selection, for proving that a regression assertion detects the original defect, and for material diagnosis or release assessment.

Reuse project runners and fixtures. Assume today's check may be repeated, with or without changes.

- For routine QA, run the requested checks and report the result with the command or brief manual steps. An existing runnable check is enough when it captures the setup and assertion.
- For costly or recurring checks, capture only what the next run would otherwise have to rediscover.
  - For important recurring journeys, or where reuse can materially reduce effort, read [repeatable verification](references/repeatable-verification.md).
- When persistent test changes are authorized, preserve useful checks as executable project tests with reliable setup and a documented command.
- Review-only scope permits existing checks and authorized disposable probes, not implicit changes to project tests or runner configuration.
- A contained correction does not justify a new automation platform.

## Run them within bounds

Run applicable checks rather than predict their results.

- Start with the checks that cover the question, or the changed code and what uses it, including code that reads the data it writes, and name them.
  - Where the change or risk reaches further, add the tests for what it reaches.
  - Shared code means adding tests for its users, not automatically running everything.
- Run the full suite only when the project instructions, the task or the requested scope require it, or when affected behavior cannot be covered by selecting tests.
  - Say which reason applies.
  - A command listed in documentation does not by itself make the full suite required.
- Enforce a time limit on a test run in the command itself, not by watching it.
  - Use the project's runner where it already enforces a limit and stops what it starts.
  - Otherwise run the test command through [run_bounded.py](scripts/run_bounded.py), which also saves the full log, prints a short summary and can record run times.
  - `run_bounded.py` stops everything the command started, so it is not for a server that must stay up.
  - Choose the limit from recorded times where they exist.
- Before a full run, check recorded run times.
  - If there are none, limit it to five minutes unless the task or project allows longer.
  - If it is expected to exceed the available time, do not start it in this session.
  - If it reaches its limit, do not keep retrying with longer limits here.
- Do not spend further steps checking on a run. A run stopped at its limit has not run to completion: report it that way.
- A required test run is still required. Run it somewhere that gives it enough time, within the task's authorization. Until it passes, report it as incomplete or not run, never as passed, and give the command.
- A zero exit code does not show that the intended tests ran; confirm it from the summary or log.

## Examine behavior and code

**Exercise normal, boundary, invalid and recovery behavior, with real API and consumer integration where required.**

- For UI, inspect representative rendered states and screenshots, keyboard and focus, and realistic journeys against the reviewed direction or established product.
- Automated assertions do not replace visual judgment; unavailable browser access remains an evidence gap.

Review requirements coverage and engineering correctness together where useful: access and data scope, state integrity, failure handling, performance and maintainability as affected.

- Keep source inspection, mocked contracts and real integration distinct.
- A missing required check cannot become a pass by documenting it.

For material code, trace a representative user or API workflow through rules, mutation, persistence and recovery as a developer returning after six years.

- Check business names, discoverable contracts and structured values, and coherent responsibilities. Inspect templates as well as logic for dense expressions, hidden conventions and unrelated state.
- Inspect final source spacing explicitly: blank lines between logical blocks, cohesive groups together, expanded guards, branches, calls and properties, visible try/catch/finally and readable template nesting and sections.
- Flag concrete walls of code even when behavior is correct, without imposing line quotas or reviewing generated or minified assets.
- Look for complexity the requirements do not need: values kept in step that could be derived, more than one source of truth, options or branches nothing supports, wrappers that add no meaning, and the same work done in several places.
  - Read the whole affected workflow; small additions that each look fine can add up.
  - Line count, formatting and passing tests do not prove simplicity.
- Preserve authorization, concurrency, transactions and retry guarantees when simplifying, and name the necessary complexity that should stay.
- For a readability request, show the revised workflow to the owner. Tests and agent self-review do not establish owner comprehension, which remains unresolved while feedback is pending or negative.

## Assess a manual release

Inspect the actual package, affected components and operator steps.

- Apply database checks only when a database is in scope; a frontend-only release does not owe SQL artifacts or SSMS proof.
- Accept an adequate existing native migration workflow with versioned artifacts and repeatable install and upgrade steps unless the owner or project explicitly requires additional SQL.
- For SQL handoffs, inspect actual initial DDL and master data and ordered later changes, not generation commands alone.
- Include database creation only where the operator owns provisioning; otherwise verify the provider or administrator prerequisite and the supplied schema-install path without demanding unavailable privileges.
- Check baseline and target identity, the selected client's stop-on-error behavior, rerun safety, operator-data preservation, partial-failure recovery and startup compatibility checks without schema mutation.
- Verify fresh install, supported upgrade, interrupted execution and persistent files, keys and configuration as in scope.
- Keep source and local proof separate from actual selected-client, host, identity, recovery and live smoke evidence.
- Release compilation, publishing, packaging and database execution remain owner-controlled unless explicitly authorized. QA does not authorize creating missing release artifacts.

## Report and close the assessed scope

**The person accountable will give the assessment a hurried, interrupted read.**

- Write so that stopping early still leaves them knowing whether to proceed and what could hurt them.
- Spend their attention in proportion to what a mistake would cost.

- Lead with the assessment and the highest-consequence finding.
- Show each finding as what happens to someone in a concrete case, and what to do about it.
- Where the requirement can be read two ways and the answer changes the verdict, ask. Check against the original request, because a specification or tests may share a misreading.
- Say what was not tested wherever it limits what is safe to assume.

**A hurried reader takes in about 100 words before stopping, so hold the opening to that and count before sending.**

- How to arrange it is your judgment, and a small check needs far fewer.
- When everything will not fit, shorten a finding or warning rather than move it down or leave it out.

Put under a **Details** heading, or in a linked file. Use lists or short tables and keep prose for cause and effect. Put the tested version, environment and rerun steps last, under a heading that says they are for reruns and later sessions.

- Location, state and reproducer for each finding, with prose where causality needs it.
- Defects, unresolved decisions and optional improvements, kept distinct.
- Candidate and environment identity and executed, passed, failed, blocked and untested coverage, with a short check/result/limit table when it helps.
- Links to commands and reports rather than copied successful logs, preserving reproduction details.

Prioritize by credible impact, exposure and recoverability, and state the conditions that make a finding matter.

- Separate confirmed defects from hypotheses needing a distinguishing check and from preferences needing no fix.
- State what can proceed, what needs correction or evidence, and which exact operation is unsafe or not yet assessed.
- Limit any readiness recommendation to the reviewed candidate, environment and covered guarantees. Unknowns are neither passes nor automatic reasons to block unrelated work.

**For authorized fixes, rerun the original reproduction and affected regressions, and preserve unaffected valid proof.**

- Stop at the requested scope rather than expanding into a lifecycle or deployment.
- In projects adopting automatic context maintenance, update this workstream's verification checkpoint and invalidate only affected earlier evidence.
- Session self-assessment does not establish correctness or independent review.

**Close the slice against the plan.** When this work is one slice of a larger objective, check the request against the slice goal first. If new input does not serve it, file it as a plan line and carry on: Backlog to build, RAIDD to know or decide. Only the owner replaces the goal. Under the opening put the plan's position:

- Done and current, of the total.
- What changed since the last report. Say plainly anything that went backward, such as an earlier "done" that is now stale.
- Work this slice did that the plan does not cover.
- What is left, what waits on others, and the next action.

Where the project keeps a `PLAN.md` with a status script, set states from this slice's evidence and use the script's output. Otherwise write the same facts by hand. Done means the acceptance condition has current evidence against the real target. Owner acceptance stays the owner's.

Recommend analysis, implementation or release expertise only when a concrete remaining need warrants it. The agent decides whether another skill helps; this skill invokes none.
