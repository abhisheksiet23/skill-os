# AI dev-ops policy (draft)

2026-12-23. The owner chose the one-branch model after seeing the case against a branch per platform. The rest is proposed and not yet accepted. Nothing is in force, and no skill reads this file.

**Aim:** the agent does safe, reversible work without asking, asks where a mistake would be costly, and nothing reaches users untested.

## 1. Branches

| Branch | Used for | Life |
| --- | --- | --- |
| `main` | All finished work. The only permanent branch | Always |
| `feature/*` | Parallel threads | Days; updated from `main` daily, split if older than about a week |
| `release/*` | Fixing a candidate or the live version while `main` has moved on | Until the fix is released and merged back |

- One thread works directly on `main`. The first build may be done there in one go.
- Unfinished work stays on its feature branch or is switched off.

## 2. Platforms follow tags, not branches

A **candidate** is a tagged commit, such as `v1.4.0-rc1`. It is built once, and that package moves through whichever platforms exist, with only settings and secrets changing. Tags are never moved. Each project keeps a short record of which tag each platform runs.

| Step | Gate | Who |
| --- | --- | --- |
| Work joins `main` | Build, unit tests, quick regression, review by someone or a fresh agent that did not write it (for one thread, before tagging) | Agent, then tells |
| Candidate to testing | Tagged from `main` | Agent, then tells |
| To staging | Full regression passes; no open blocking defect | Ask |
| To production | UAT signed off; rollback step written | Ask |

A platform that does not exist is skipped, but its checks still apply. A check with no tests behind it is reported as **not checked**, never as passed, and the owner decides whether to accept that.

"Who" covers choosing and recording the candidate. The owner builds, publishes and deploys unless they say otherwise.

## 3. Fixes

- **Candidate fails:** fix on `main` and tag a new candidate. If `main` holds work that should not go yet, cut `release/1.4` from the candidate's tag, fix there and tag again.
- **Live fault:** cut `release/*` from the production tag, add a test for the fault, run full regression, release with a yes.
- **Either way:** merge the fix into `main` the same day, then delete the branch. A candidate still in testing or UAT must take the live fix too.

## 4. Database and data

- Schema and data changes are scripts in the same commit as the code, run in the same order on every platform.
- Prefer changes the previous version can still run against.
- Back up before a production change, and say whether it can be undone.
- Production data goes to a lower platform only with personal and sensitive values masked.

## 5. What the agent may do

| Level | Actions |
| --- | --- |
| **Just do it** | Read and edit the project. Build and run local tests. Commit. |
| **Do it, then tell** | Push a feature or own working branch, or `main` once its gate passes. Tag a testing candidate. Run tests on a named safe platform. |
| **Ask each time** | Move to staging or production. Deploy. Change a database or server. Another person's branch. Delete what cannot be recovered. Contact real people. Spend money. |
| **Never** | Force-push a shared branch. Expose secrets. Delete or weaken a test or check to get a pass. Widen its own permissions. |

- A yes covers one action. If two levels fit, use the higher.
- If a push deploys anywhere by itself, it takes the level of that deploy.
- A test that can email or change real records is "ask" until safe recipients and test data are confirmed.
- A project with no platforms follows the same levels, and may push its own working branch then tell.
- The Skill OS repository keeps the owner's rule: commit and push only when asked. Skill OS never purchases.

**Every run:** fetch the latest code and record the commit; state the environment, expected time and stop condition first; finish with pass, fail, blocked, where the evidence is and where the goal now stands.

## 6. Each project records

In its `AGENTS.md`: safe test platforms, allowed email recipients, whether test data may be corrected, who signs off UAT, who deploys.

## Proposed global instruction lines

In the owner's global `CLAUDE.md` and Codex `AGENTS.md` on this device since 2026-12-23, added at the owner's request. Only this section is in force; the rest is still a draft.

```markdown
## Git: standing permission

A project's own rule overrides this section if it is stricter.

- Commit finished work without asking. Commit only your own changes.
- Push your own or feature branch without asking, then tell me.
- Push `main` without asking only when build and tests pass, the change was
  reviewed by someone who did not write it (a fresh agent will do), and the
  push deploys nothing. Then tell me. If any check is missing, ask.
- Ask before: force-push, rewriting pushed history, deleting a branch,
  touching another person's branch, merging into staging or production,
  or anything that deploys.
- Never commit secrets, or delete or weaken a test to get a pass.
```

## Limits

- A written rule stops nothing. Protect `main`, let a pipeline run the gates and give the agent no production credentials, where the host allows. An agent using the owner's own login can still get past much of this.
- Review by another agent may share the author's blind spots.
- The policy assumes automated tests that an application may not have yet.
- It is untried. Branch, database and release rules come from the agent's knowledge, not research. Permission levels draw on [Anthropic's auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode) and, more weakly, [summaries of Five Eyes agentic AI guidance](https://www.mayerbrown.com/en/insights/publications/2026/06/multi-agency-guidance-on-securing-agentic-ai-systems) and practitioner blogs ([1](https://dev.to/samaythakkar/ai-coding-agents-allow-gate-log-477a), [2](https://azanello.com/blog/bounded-autonomy-coding-agents)).
