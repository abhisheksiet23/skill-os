# Automatic project context — adaptable project instruction snippet

**Use this snippet only when adopting or repairing project-owned context maintenance.**

- Merge it into existing instructions, replace every example path with an actual authoritative source and confirm that the intended agent loads it.
- Preserve existing authority and delegation.
- The resulting instruction must work without an installed skill; the example folder layout is optional.

```markdown
## Project context

Maintain project context automatically within authorized local work. At start/resumption, establish the project root and task/branch, read this map and relevant sections only:
- Purpose, scope and current constraints: README.md
- Accepted requirements and decisions: docs/decisions.md
- Current task checkpoints: docs/workstreams/ (use only this task's record)
- Session assessments: docs/session-assessments.md (closeout/resumption only)

Treat explicit owner decisions as accepted, verified facts as source/revision-bound, and assumptions or recommendations as provisional. Preserve replaced decisions as superseded with reasons. Update authoritative records after important changes; link evidence instead of copying conversations. Do not replace accepted intent merely because implementation differs.

After important changes and before completion, pause or handoff, refresh this workstream's boundary, candidate, actual checks, unknowns and next action.

- Re-read before editing and reconcile conflicting changes to the same fact; rereading alone does not guarantee concurrency safety.
- Preserve unrelated workstreams and mark affected evidence stale when code or environment changes.
- Local upkeep does not authorize commits, pushes, deployment or external writes.
- For explicit read-only work, report the pending update instead of editing records.

At every project session closeout, append a concise assessment in the mapped record: date/session/workstream, outcome and evidence, next action; score observed continuity, decision fidelity, evidence freshness, retrieval economy, project/workstream separation and review independence as 0=failed, 1=partial, 2=evidenced success.

- Use unknown when unobserved and N/A when not exercised, with reasons.
- Continuity in a maintenance-only closeout stays unknown until a separate resumption/recipient recovers the maintained state.
- Token/time/cost savings stay unknown unless measured.
- A normal work-period closeout is a session, not each reply; record missed closeouts on resumption without fabricating scores.
- Keep detailed evidence in project records.
- If available, the project-context skill supplies the full rubric.

Fresh reviewers receive only the target and selected evidence/constraints, without authoring history, speculative notes or session assessments. Use a no-history reviewer when available; ordinary rereads are not independent. A fresh conversation still shares filesystem/project instructions unless separately restricted. Skip broad context recovery during an explicitly bounded independent review.

**Spend tokens deliberately.** Every step re-reads the whole conversation.
- At a completed milestone, check context before starting another workstream. In a long session, save a cold-start handoff and recommend a fresh session before expanding the conversation; roughly 120k context or 100 model calls are backstops, not targets. Finish the current step and let the owner decide.
- Carry the correct workspace/root, branch/candidate, accepted decisions and authorization, evidence links and exact next files/action in the handoff. Start application work in its own workspace; keep approval controls.
- Read headings or the relevant section before a whole file; discover only relevant tools/schemas and return selected properties rather than full metadata.
- Batch independent checks. For running operations prefer completion signals or bounded waits matched to duration; lengthen intervals after empty polls rather than repeatedly polling. Keep deadlines and inspect state before retrying changes.
- Delegate only when the work saved clearly exceeds the helper's startup cost, and have workers report once.
```

Project control is the default for any project beyond a contained correction (owner decision, 2026-12-15); add its real sources to the map and adapt this instruction within existing authorization:

```markdown
Keep one `PLAN.md` (charter and slice goal, ordered backlog, RAIDD, slices) as the project position, and after every slice run its check and status and show the footer. Keep the current outcome/acceptance boundary, project position, next milestone/dependency path and available schedule/AI-tool-spend forecasts consistent with authoritative evidence.

- During ordinary delivery, completing/invalidating a milestone or changing its driving blocker triggers a bounded update without waiting for a status request.
- At resumption check summary claims against current evidence; show the as-of cutoff and unknowns.
- Reuse adequate records and avoid full report rewrites or duplicate assessments.
- Keep required self-assessments in the mapped assessment record, or in the existing work report if no location is mapped, not in the owner-facing current view.
- Make routine choices within delegation and bring the owner only unavailable judgment or decisions outside that authority.
- Scale controls to consequence; no fixed document set, per-tool report, simulated role hierarchy or automatic new approval step is required.
- Context continuity preserves this state; estimates and acceptance remain grounded in their actual sources.

```

If cost-aware model selection is adopted, merge this within the project's actual delegation and spending authority. It does not authorize workers where existing instructions prohibit them, or configure a model/provider:

```markdown
For bounded tasks with clear acceptance, prefer an explicitly selected lower-cost available model when native delegation is authorized and useful.

- Keep tiny work direct; retain capable judgment for high-impact uncertainty and visual direction.
- Give workers selected context, accepted constraints, write scope and required checks; inspect important results without repeating all their work.
- Reassess failed corrections and carry failure evidence into escalation.
- When controls are unavailable, continue directly within authority.
- Preserve required verification and billing/provider permissions.
- Count supervision, retries and integration in cost; account-wide allowance changes or shorter output do not prove per-task savings.
- Do not impose permanent skill-to-model mappings or mandatory delegation.

```
