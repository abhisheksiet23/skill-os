"""Prepare the craft pilot: freeze the current skills and write performer packets.

    python pilot_setup.py [--runs 2]

Creates .eval-runs/craft-pilot/ (git-ignored) with:
  skills/        frozen copy of skillmesh/skills, with SNAPSHOT.txt (commit, dirty flag)
  run/current/   one empty output folder per task run
  packets/       one performer prompt per run (give a performer only its packet)
  grading/       one grade.json template per run, for `blind.py survey`
No model is called. Launching performers is a separate, deliberate step (see pilot.md).
"""

import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
PILOT = REPO / ".eval-runs" / "craft-pilot"
TASKS = ["U1", "U2", "B1", "B2"]
SKILL_FOR = {"U": "app-prototype", "B": "app-backend"}
DIMENSIONS = {
    "U": ["Task fit", "Hierarchy and density", "Visual identity", "States", "Copy", "Accessibility"],
    "B": ["Correctness under stress", "Contract quality", "Domain model", "Security and permissions",
          "Operability", "Readability", "Proof"],
}


def git(*args):
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True).stdout.strip()


def task_text(task_id):
    text = (HERE / "tasks.md").read_text(encoding="utf-8")
    match = re.search(rf"\*\*{task_id}\. .*?(?=\n\n|\Z)", text, re.S)

    if not match:
        raise SystemExit(f"Task {task_id} not found in tasks.md")

    return match.group(0)


def packet(task_id, run_dir, skill_dir):
    skill = SKILL_FOR[task_id[0]]
    brief = run_dir / "er1-brief.md"

    return f"""You are performing one task as a practitioner, using one skill as your guide.

Skill: read `{skill_dir / skill / 'SKILL.md'}` and any reference it directs you to under `{skill_dir / skill}`.
Do not read any other files in the skills folder or anywhere under the `evals` folder.

Product brief: `{brief}` (a copy; read it first).

Task:
{task_text(task_id)}

Work only inside `{run_dir}`. Put every deliverable there, including a short `NOTES.md` saying what you built, how you checked it and what you did not prove.
Run what the task asks you to run (tests, rendering) and base your notes on what you actually observed.
No browsing, no installing packages, no network calls, no purchases. Use only what is already on this machine.
Do not mention this being an evaluation in your deliverables.
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=2)
    args = parser.parse_args()

    skills_src = REPO / "skillmesh" / "skills"
    skills_dst = PILOT / "skills"

    if skills_dst.exists():
        shutil.rmtree(skills_dst)

    shutil.copytree(skills_src, skills_dst)

    dirty = bool(git("status", "--porcelain", "--", "skillmesh/skills"))
    (PILOT / "SNAPSHOT.txt").write_text(
        f"commit: {git('rev-parse', 'HEAD')}\nuncommitted skill changes: {dirty}\n", encoding="utf-8"
    )

    brief_src = REPO / "evals" / "fixtures" / "equipment-reservations" / "brief.md"

    for task_id in TASKS:
        for n in range(1, args.runs + 1):
            name = f"{task_id}-r{n}"
            run_dir = PILOT / "run" / "current" / name
            run_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy(brief_src, run_dir / "er1-brief.md")

            packets = PILOT / "packets"
            packets.mkdir(exist_ok=True)
            (packets / f"{name}.md").write_text(packet(task_id, run_dir, skills_dst), encoding="utf-8")

            grading = PILOT / "grading" / name
            grading.mkdir(parents=True, exist_ok=True)
            template = {"scores": {d: None for d in DIMENSIONS[task_id[0]]}, "traps_hit": [], "notes": ""}
            (grading / "grade.json").write_text(json.dumps(template, indent=2), encoding="utf-8")

    print(f"Pilot prepared at {PILOT}")
    print((PILOT / "SNAPSHOT.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
