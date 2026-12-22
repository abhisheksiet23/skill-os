# Automatic project context — adaptable project instruction snippet

**Use this snippet only when adopting or repairing project-owned context maintenance.**

- Merge it into existing instructions, replace every example path with an actual authoritative source and confirm that the intended agent loads it.
- Preserve existing authority and delegation.
- The resulting instruction must work without an installed skill; the example folder layout is optional.

```markdown
## Project context

At start or resumption, establish the project root and task/branch, then read only the relevant parts of:
- Purpose, scope, decisions and constraints: README.md
- Goal, to-dos, open items and decisions that change later work: the existing tracker, else PLAN.md

Before finishing a reply, make sure anything still open that the owner was warned or asked about is written there, not only in chat.

- Keep one record. Do not add separate decision, checkpoint or assessment files unless the owner asks for them.
- Treat owner decisions as accepted and your own assumptions as provisional. Check the record against code and tests before relying on it.
- Recording does not authorize commits, pushes, deployment or external writes. For read-only work, report the pending update instead.

Fresh reviewers receive only the target and selected evidence and constraints, without authoring history or speculative notes. Use a no-history reviewer when available; ordinary rereads are not independent.

**Spend tokens deliberately.** Every step re-reads the whole conversation.
- At a completed milestone, check context before starting another workstream. In a long session, save a cold-start handoff and recommend a fresh session before expanding the conversation; roughly 120k context or 100 model calls are backstops, not targets. Finish the current step and let the owner decide.
- Carry the correct workspace/root, branch/candidate, accepted decisions and authorization, evidence links and exact next files/action in the handoff. Start application work in its own workspace; keep approval controls.
- Read headings or the relevant section before a whole file; discover only relevant tools/schemas and return selected properties rather than full metadata.
- Batch independent checks. For running operations prefer completion signals or bounded waits matched to duration; lengthen intervals after empty polls rather than repeatedly polling. Keep deadlines and inspect state before retrying changes.
- Delegate only when the work saved clearly exceeds the helper's startup cost, and have workers report once.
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
