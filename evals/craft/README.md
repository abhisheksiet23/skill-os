# Craft evaluation: is the output better, not just the process followed

The parent [harness](../README.md) checks scope, evidence discipline, economy and honesty. It does not tell you whether a prototype, API or page got *better*. This layer does, by blind pairwise comparison of finished artifacts.

Use it when a skill change is meant to raise output quality: a new craft reference, visual-system examples, a backend pattern, pricing or copy guidance. Skip it for process-only changes; use the parent harness.

## Protocol

1. **Freeze** two skill variants: `baseline` and `candidate`. Same model, tools and task. Record both snapshots (commit hash is enough).
2. **Run** each variant on the same tasks from [tasks.md](tasks.md), each in a fresh context, with only its variant, the task and the named fixture. Use at least 2 tasks in the affected area, and 3 runs per task and variant when the output varies (UI and copy do). Save each output under `RUN/<variant>/<task-id>-r<n>/`.
3. **Blind.** `python blind.py pack RUN OUT` copies outputs under neutral `A`/`B` labels, randomizes which variant is A per task, and keeps the map in `RUN/sealed-map.json`. Graders never see it.
4. **Grade** each pair from `OUT` using [rubric.md](rubric.md). A grader is a fresh context or the owner, given the rubric and the pair only. Not the key, not the skill text, not the variant names. UI and website outputs must be rendered and looked at, not read as source.
5. **Check the key.** The evaluator (not the grader) uses [craft-key.md](craft-key.md) for task-specific traps and records which were hit. Keep it from performers and graders.
6. **Reveal.** `python blind.py reveal RUN OUT` joins grades to variants and prints wins, losses, ties and mean scores per dimension.

## Reading the result

- **Primary signal:** forced pairwise preference per task pair (A, B or tie). Scores explain it; they do not replace it.
- A candidate is *better* only when it wins clearly more pairs than it loses, and no dimension a consequential trap touches got worse. A hit on a key trap overrides a preference.
- With fewer than about 6 graded pairs per area, call the result **directional**. Do not report a win rate as proof.
- Ties on most pairs mean the change did not move craft. That is a valid answer; do not keep the change for process reasons alone.
- Record cost beside quality: tokens, time and owner corrections where measured, otherwise unknown. A better output that costs 3x the effort is a trade-off to state, not a win.

## Known limits

- Model graders favor longer, more polished-looking output and the first-listed option. The script randomizes position; the rubric penalizes length without substance. Prefer the owner as grader for a final decision on visual work.
- Grader and performer sharing a model family can inflate agreement. Use the owner on a sample.
- Output text can leak the variant ("per the visual-system reference"). `pack` flags files that mention skill or reference names; strip those before grading.
- Tasks, once published here, are practice material. Keep a few held-out tasks outside this repo for decisions that matter.
