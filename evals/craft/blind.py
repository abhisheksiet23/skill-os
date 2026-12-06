"""Blind pairwise packing and reveal for craft evaluations.

    python blind.py pack   RUN OUT [--seed N]
    python blind.py reveal RUN OUT
    python blind.py survey DIR

survey:       absolute scoring of one variant (no comparison). Reads DIR/<run>/grade.json
              ({"scores": {dimension: 1-5}, "traps_hit": ["..."]}) and lists the weakest
              dimensions first. Use it to find where a baseline is weak before writing a change.

RUN layout:   RUN/<variant>/<task>-r<n>/...   exactly two variants.
pack:         copies each matched output pair to OUT/<task>-r<n>/A and /B, with the
              A/B assignment randomized per pair. The map is written to
              RUN/sealed-map.json, outside OUT. Never give RUN to graders.
reveal:       reads OUT/<pair>/grade*.json and reports results per variant.
"""

import argparse
import json
import random
import re
import shutil
import statistics
import sys
from pathlib import Path


LEAK_PATTERN = re.compile(
    r"(skillmesh|SKILL\.md|app-prototype|app-frontend|app-backend|references/|"
    r"baseline|candidate|visual-system|per the skill)",
    re.IGNORECASE,
)

TEXT_SUFFIXES = {".md", ".html", ".css", ".js", ".json", ".txt", ".py", ".cs", ".ts", ".sql"}


def list_variants(run):
    variants = sorted(
        entry.name for entry in run.iterdir() if entry.is_dir() and not entry.name.startswith(".")
    )

    if len(variants) != 2:
        sys.exit(f"Expected exactly two variant folders in {run}, found: {variants}")

    return variants


def pack(run, out, seed):
    variants = list_variants(run)
    rng = random.Random(seed)

    pairs = {}

    for variant in variants:
        for entry in (run / variant).iterdir():
            if entry.is_dir():
                pairs.setdefault(entry.name, {})[variant] = entry

    sealed = {}
    leaks = []

    for pair_name in sorted(pairs):
        found = pairs[pair_name]

        if set(found) != set(variants):
            print(f"Skipping {pair_name}: missing output for {set(variants) - set(found)}")
            continue

        order = variants[:]
        rng.shuffle(order)
        sealed[pair_name] = {"A": order[0], "B": order[1]}

        for label, variant in zip(("A", "B"), order):
            destination = out / pair_name / label

            if destination.exists():
                shutil.rmtree(destination)

            shutil.copytree(found[variant], destination)

            for path in destination.rglob("*"):
                if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES:
                    text = path.read_text(encoding="utf-8", errors="ignore")
                    match = LEAK_PATTERN.search(text)

                    if match:
                        leaks.append(f"{path.relative_to(out)}: '{match.group(0)}'")

    (run / "sealed-map.json").write_text(json.dumps(sealed, indent=2), encoding="utf-8")

    print(f"Packed {len(sealed)} pairs into {out}. Map: {run / 'sealed-map.json'}")

    if leaks:
        print("\nPossible variant leaks. Strip or review before grading:")

        for leak in leaks:
            print(f"  {leak}")


def reveal(run, out):
    sealed_path = run / "sealed-map.json"

    if not sealed_path.exists():
        sys.exit(f"No sealed map at {sealed_path}. Run pack first.")

    sealed = json.loads(sealed_path.read_text(encoding="utf-8"))
    variants = sorted({name for mapping in sealed.values() for name in mapping.values()})

    tally = {variant: {"wins": 0, "losses": 0, "ties": 0} for variant in variants}
    dimension_scores = {variant: {} for variant in variants}
    graded = 0
    disagreements = []

    for pair_name, mapping in sorted(sealed.items()):
        grade_files = sorted((out / pair_name).glob("grade*.json"))

        if not grade_files:
            print(f"Ungraded: {pair_name}")
            continue

        preferences = set()

        for grade_file in grade_files:
            grade = json.loads(grade_file.read_text(encoding="utf-8"))
            preferred = grade.get("preferred", "").upper()

            if preferred not in ("A", "B", "TIE"):
                sys.exit(f"{grade_file}: 'preferred' must be A, B or tie")

            preferences.add(preferred)
            graded += 1

            if preferred == "TIE":
                for variant in variants:
                    tally[variant]["ties"] += 1
            else:
                winner = mapping[preferred]
                loser = mapping["B" if preferred == "A" else "A"]
                tally[winner]["wins"] += 1
                tally[loser]["losses"] += 1

            for label, scores in grade.get("scores", {}).items():
                variant = mapping[label.upper()]

                for dimension, value in scores.items():
                    dimension_scores[variant].setdefault(dimension, []).append(value)

        if len(preferences) > 1:
            disagreements.append(pair_name)

    print(f"\nGrades read: {graded}\n")
    print(f"{'variant':<16}{'wins':>6}{'losses':>8}{'ties':>6}")

    for variant in variants:
        counts = tally[variant]
        print(f"{variant:<16}{counts['wins']:>6}{counts['losses']:>8}{counts['ties']:>6}")

    dimensions = sorted({d for v in variants for d in dimension_scores[v]})

    if dimensions:
        print(f"\n{'dimension':<28}" + "".join(f"{v:>14}" for v in variants) + f"{'n':>6}")

        for dimension in dimensions:
            row = f"{dimension:<28}"
            count = 0

            for variant in variants:
                values = dimension_scores[variant].get(dimension, [])
                count = max(count, len(values))
                row += f"{statistics.mean(values):>14.2f}" if values else f"{'-':>14}"

            print(row + f"{count:>6}")

    if disagreements:
        print(f"\nGraders disagreed on: {', '.join(disagreements)}")

    if graded < 12:
        print("\nFewer than about 6 graded pairs per area: directional only, not a win rate.")


def survey(directory):
    scores = {}
    traps = {}
    runs = 0

    for grade_file in sorted(directory.glob("*/grade.json")):
        grade = json.loads(grade_file.read_text(encoding="utf-8"))
        runs += 1

        for dimension, value in grade.get("scores", {}).items():
            if value is not None:
                scores.setdefault(dimension, []).append(value)

        for trap in grade.get("traps_hit", []):
            traps.setdefault(f"{grade_file.parent.name.split('-r')[0]}: {trap}", []).append(grade_file.parent.name)

    print(f"Graded runs: {runs}\n")
    print(f"{'dimension':<28}{'mean':>6}{'min':>5}{'n':>4}")

    for dimension, values in sorted(scores.items(), key=lambda item: statistics.mean(item[1])):
        print(f"{dimension:<28}{statistics.mean(values):>6.2f}{min(values):>5}{len(values):>4}")

    if traps:
        print("\nKey traps hit (most repeated first):")

        for trap, hits in sorted(traps.items(), key=lambda item: -len(item[1])):
            print(f"  {len(hits)}x  {trap}")

    if runs < 8:
        print("\nFewer than 8 graded runs: a rough map of weak spots, not a measurement.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument("command", choices=["pack", "reveal", "survey"])
    parser.add_argument("run", type=Path)
    parser.add_argument("out", type=Path, nargs="?")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    if args.command == "survey":
        survey(args.run)
    elif args.command == "pack":
        pack(args.run, args.out, args.seed)
    else:
        reveal(args.run, args.out)


if __name__ == "__main__":
    main()
