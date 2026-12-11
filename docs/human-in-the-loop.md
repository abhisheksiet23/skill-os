# Human in the loop: direction and rollout

**Goal (owner, 2026-12-08):** keep the human responsible for AI work, and make that easy to do. It may become what sets Skill OS apart.

## The promise
**AI work you can check, even in a hurry.** Not yet measured; do not claim it as proven.

1. **See where it stands** from the first lines.
2. **Challenge the AI's reading** through a concrete case and a question.
3. **Know what is not proven** before relying on it.
4. **Reach the evidence** in one step.
5. **Decide yourself:** silence is never approval.

## How to go further (proposals, not accepted)
| Idea | Why it matters | Cheapest first step |
| --- | --- | --- |
| Planted-mistake test | Measures whether a hurried person catches a wrong rule. Gives the promise proof | Owner reads two handovers for 30 seconds |
| Say who supplied each rule: you said, I assumed, proven | The assumptions are what need challenge | Try in one handover |
| Keep unanswered checks open | A question nobody answered is not accepted | Use existing decision records |
| Record what the human accepted | Responsibility needs a trace | Use existing decision records |

Add a mechanism only after a repeated, observed failure ([EVOLUTION.md](../EVOLUTION.md)).

## Commit and fallback
**Do not commit until the rewrite is finished** (owner, 2026-12-08). The owner may go back if output quality drops.

- Fallback is the last commit, `3ad46a4`.
- One skill: `git restore --source=3ad46a4 -- skillmesh/skills/<name>`. This also removes its earlier handover wording from 2026-12-08.

## Rewrite rollout
**One skill at a time, with its references.** Recompile whole files; no patches.

Per skill:
1. Rewrite: each section opens with its rule in bold, then short plain lines.
2. A fresh bare model lists anything lost, weakened or added. Restore, and check again.
3. Library validation and unit tests.
4. Output quality: the same task answered by the committed skill and the rewrite, every time. The owner judges any drop.
5. Show the owner the changes in meaning, not the whole diff.

| Skill | State |
| --- | --- |
| app-deliver | Rewritten with references, 2026-12-08; one output comparison showed no clear drop |
| app-backend, app-frontend, app-qa | Done 2026-12-08: handover rewritten, references reformatted with words unchanged; frontend and QA output compared once, no clear drop |
| business, business-challenge, business-model, business-pricing, business-validate, market-research, venture-investigate | Done 2026-12-08: reflowed with words unchanged; the six share a reply that leads with the answer. One pricing output compared. The 2026-12-04 option B restructure (retire venture-investigate, shorten five) is a separate pending decision |
| app-design | Rewritten with references, 2026-12-08; output reads better; a lost priority statement was restored and seen once |
| app-analyze | Rewritten 2026-12-08; use-case-specification.md rewritten 2026-12-11 after the owner's trial. Open: handover and brief opening repeat each other when shown together; a privacy warning stayed out of the handover once; both fixed and seen once |
| project-manage | Rewritten 2026-12-08; paragraphs split with words unchanged, new handover. Open: the assumed-meaning question landed at the end in one run |
| website-brief, website-build, website-create, website-deliver, website-discover, website-operate, website-review | Done 2026-12-08: reflowed with words unchanged, handovers rewritten. One discovery output compared: the key question moved to the top; it dropped the reason for leading with breakdowns and the question about why customers switched |
| app-prototype, naming-architect, project-context, code-navigation | Done 2026-12-08: reflowed with words unchanged, handovers rewritten. One naming output compared, no clear drop. All 25 done; not committed |

**Observed on the first one:** the first rewrite shifted the meaning of about 20 details, including permission rules that lost the word "explicit". The fresh-model check is not optional.

**app-design:** about 90k tokens, mostly repeat output runs. A single output run can mislead: a security gap in one run did not repeat, a missing priority ranking did.

**Splitting dense paragraphs by script** keeps every word and needs no loss check. Read the diff: it broke one heading that validation did not catch.

**Cost:** app-deliver (22k characters) used about 39k tokens of checks, plus the writing, which was not measured. The library is about 590k characters.

## Editorial review, 2026-12-08

- A fresh model proofread each skill: 106 findings, 104 applied. Mostly lines that lost their meaning when paragraphs were split; one had garbled who starts artifact generation. About 262k tokens.
- The fixes were not proofread again, and outputs were not compared again.
