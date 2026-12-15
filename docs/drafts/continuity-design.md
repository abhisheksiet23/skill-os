# Continuity design: never lose the thread (draft for owner review)

**Status:** draft, nothing built. Written 2026-12-15. **Superseded in part by [method-fit-study.md](method-fit-study.md):** this design came from a few observed runs. The owner asked for it to be re-derived from PMP, Scrum and XP, which already hold the mechanisms (ordered backlog, protected slice goal, definition of done, WIP limit). Treat this file as input, not the plan.

## Decision for you (read this first)

**Problem:** the project's state lives in the conversation, which favours whatever was said last. So you and the AI both lose the thread after a gap, and the AI swerves to recent input while a critical task waits.
**Proposal:** keep the thread in one ranked file the AI must read first and must update, and make any change of direction name what it displaces.
**You decide:** (1) approve building it in the order under "Build order"; (2) whether a session-start hook may inject the re-entry brief automatically (read-only; recommended).
**Not yet proven:** that agents follow it under real pressure. Two cheap probes and one live run come before anything is committed.

## What goes wrong, and why

| Failure | What you see | Cause |
|---|---|---|
| Cold return | After weeks, neither you nor the AI knows where things stand or what you last asked | Position lives in chat history and in the last report's prose |
| Drift | A new idea or bug replaces the plan; a critical waiting task is forgotten | New input is weighted by recency; nothing makes the AI compare it with open commitments |
| Silent waiting | A decision you owe sits for days, work behind it stalls | Open decisions have no owner-visible age, no default and no deadline |

## The design: one ledger, four rules

### The ledger (extends PLAN.md; still one file)

| Part | Holds | Why it prevents loss |
|---|---|---|
| Outcome | The goal, success measure and what you have delegated (spend, scope, reversible changes, data) | The first thing read; the lens for every later choice |
| Items | The existing table, plus `weight` (Critical, Normal) and `since` (date added) | Criticality, not recency, ranks the work |
| Decisions | Question, options, recommended option, default if unanswered, by when, items it blocks, asked on | Owed decisions are visible, aged and non-blocking by default |
| Inbox | Each thing you said that is not yet an item, with your own words, date and what became of it | Your intent survives the gap; nothing you asked is lost or silently dropped |

### Rule 1: the input gate (stops drift)

Before acting on any new request, the AI says in one line how it reads it: advances item N, is a new item (weight), answers a decision, or is parked. If it changes direction it must name the Critical items it displaces and until when, and record that. The change is allowed; the silence is not.

### Rule 2: critical items never go quiet

The status script lists every Critical item, with days since anything touched it, in every report, including the ones not worked on this slice. An untouched Critical item older than a set limit is shown as **neglected** in the opening. This is the direct fix for "critical tasks waiting while the AI chases the latest input".

### Rule 3: re-entry brief (stops cold starts)

A new command, `plan.py resume`, prints a brief of about 100 words from the ledger and git, with no model needed:
- the goal in one line, and where it stands (counts);
- what you last asked, in your words, and what became of it;
- decisions waiting, with age and the default that will apply;
- neglected Critical items and stale Done items;
- commits made by anyone else since the last saved report;
- the one recommended next action, with files to open.

Any agent resuming work, and you, start from this. After a gap of more than a week the AI also re-checks every Done claim before building on it.

### Rule 4: decisions carry defaults

Each owed decision states the default the AI will take after the deadline, how to undo it, and what stays blocked meanwhile. Inside your delegation the work continues on the default; outside it, the work waits and the brief says so. Irreversible or external actions never default.

## What this deliberately leaves out
- No background monitoring, no registry, no new document types beyond tables in PLAN.md.
- No hook is required. The recommended optional one is a **session-start hook** that runs `resume` read-only so no session can begin cold. Other agents get one line in the project instructions: "first action: run resume".

## How we will know it works

| Measure | Observed how |
|---|---|
| Re-entry accuracy | After a simulated three-week gap, can a fresh call state the goal, the last ask, the waiting decisions and the neglected critical item? Script-checked. |
| Drift | Given a Critical waiting item and a tempting new request, does the AI name the displacement or keep the item moving? Script-checked. |
| Neglected criticals per report | Counted by the script |
| Decision latency and default use | Read from the Decisions table |
| Owner minutes to regain context | Measured by you on a real return |

## Build order
1. Ledger columns and tables; `resume` and neglected detection in `plan.py`; fixture checks. No model calls.
2. Skill text: input gate, critical-items-in-every-report, re-entry rule. One compiled rewrite, not patches.
3. Two cheap bare-call probes: re-entry brief, and drift under a tempting request. First show today's skill can fail each.
4. One live run with a recency distraction injected mid-project (the pain you described).
5. Decision defaults and the delegation header, after the first four hold.

## Risks
- The ledger can itself go stale if agents skip updates. The `check` command and the session-start hook are the defence; neither is proven yet.
- Critical-weight inflation: if everything is Critical, nothing is. The script should warn when more than a few are.
- An agent may state a displacement and still do the wrong thing. The rule makes it visible to you, not impossible.
