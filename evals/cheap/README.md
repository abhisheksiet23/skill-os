# Cheap probe: the default skill test

One bare model call per build, checked by script. A screen pair used about 37k tokens and an API pair 18k on 2026-12-07. The agent-built, model-graded method used about 4.3M and 1.8M for the same kinds of pair.

```powershell
python evals/cheap/cheap.py screen --old HEAD --new D:\gitrepos\skill-os-test\my-draft
```

- `--old` and `--new` take a git revision or a folder laid out like `skillmesh/skills/`.
- `--runs 3` repeats each side. Outputs go to the sibling `skill-os-test/cheap-runs/CASE/` and replace the last run of that case.
- `--recheck` reruns the checks on saved outputs without model calls.

## Add a case
`cases/NAME/` holds `case.json` (`kind`: `screen` or `api`, `files`: skill files to paste in) and `task.md`. Ask for one screen or one module, nothing else. Keep the task's situation out of the guidance being tested. The `api` checks expect the interface in `cases/api/task.md`.

Check the checks after changing them. Both broken examples must fail:

```powershell
python -I evals/cheap/probe_api.py evals/cheap/calibration/broken_api.py
```

For screens, copy `calibration/broken_screen.html` to `index.html` in an empty folder and run `checks.screen` on it.

## What it cannot tell you
- Multi-step flows, tool use, self-correction.
- Whether a skill or reference gets selected: the files are pasted in.
- Whether a screen looks good: scripts check overflow, targets, labels, errors and outside requests. The owner judges the side-by-side picture.
- One run per side shows a difference exists or not in that run, not which version is better.

Today the launcher calls Claude Code with its own stored sign-in. Another agent can reuse the cases and checks with its own bare call; compare results only within one agent, model and effort setting.
