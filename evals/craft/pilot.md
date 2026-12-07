# Pilot: where is the current skill set weakest?

Purpose: find which craft dimensions are weakest at the current baseline, so the first craft references fix observed gaps and not guesses. This is a survey of one variant, not a comparison. It measures nothing about improvement.

Scope: tasks U1, U2, B1, B2, 2 runs each = 8 runs. Primary skills: `app-prototype` for U, `app-backend` for B. Results are a rough map until about 8 graded runs per area.

## Setup (done by `pilot_setup.py`)

```powershell
python evals/craft/pilot_setup.py
```

Creates `.eval-runs/craft-pilot/` (git-ignored): a frozen copy of `skillmesh/skills` with `SNAPSHOT.txt` (commit, dirty flag), one packet per run in `packets/`, empty output folders in `run/current/`, and a `grading/<run>/grade.json` template per run. Rerunning it replaces the skill snapshot and packets; it does not delete outputs already in `run/`.

## Run performers

One fresh context per packet, given only that packet. Same model for all 8. Record the model and settings. The packet names the skill, the brief copy and the output folder; it does not contain the rubric or key.

## Grade

1. For each run, a fresh grader gets only [rubric.md](rubric.md), the task text and the run folder. UI output is opened in a browser and inspected at a narrow and a wide width. Backend tests are run, not just read.
2. The grader fills `grading/<run>/grade.json` scores (1–5, null if N/A) and a one-line `notes`.
3. The evaluator (you or me, not the grader) reads [craft-key.md](craft-key.md) and lists the traps hit in `traps_hit`, using the key's wording.
4. Survey:

```powershell
python evals/craft/blind.py survey .eval-runs/craft-pilot/grading
```

Lowest means first, and the most repeated traps.

## Decide

- A dimension averaging 3 or below, or a trap hit in both runs of a task, is a candidate gap.
- For each candidate, read the performer's `NOTES.md` and output to see whether the skill said nothing, said it unclearly, or the model ignored it. Only the first two justify a new or changed reference.
- Write references only for confirmed gaps. Then run the full pairwise protocol in [README.md](README.md) for the change.

## Limits

- Grader and performer share a model family; spot-check at least two runs yourself.
- Performers receive one skill each; real work may combine skills.
- B tasks have no HTTP layer, so the Hoppscotch rule is not exercised.
- Task text is published in this repo; do not treat pilot results as held-out.

## Result of the first run (2026-12-06, skills at 604ca4f, 8 runs, one model, rough map only)

Weakest dimensions: Operability 3.0 and Visual identity 3.0 (every run), Contract quality 3.5, Domain model 3.5. B1 (race-safe booking) was strong (Correctness under stress 5, 5); B2 list query was weaker (2, 3).

Confirmed gaps: both B2 runs used offset paging and repeated a row after an insert; B2-r1 raised `OverflowError` on a huge page number (reproduced) despite claiming it never raises; B1 errors were bare exceptions with string codes and a lock timeout surfaced raw. All four UI runs landed on a default look (teal-on-cream cards, or a blue-accent plain table); only 1 of 4 sets of notes mentions the visual-system reference. Floating toasts or controls overlapped content at 390 px in 3 of 4.

Not confirmed: a U1-r2 "20 Nov" date discrepancy (the page arithmetic is correct; likely grader input). Two graders could not fully test keyboard paths. Grader and performer share a model family; two claims were spot-checked and held. No time or token totals were recorded.

Response: [query and error contracts](../../skillmesh/skills/app-backend/references/query-and-error-contracts.md) and a visual direction reference (since merged into [visual system](../../skillmesh/skills/app-prototype/references/visual-system.md)), drafted and not yet tested. Next: run B2, U1 and U2 on baseline and candidate, two runs each, and grade blind with `blind.py`.
