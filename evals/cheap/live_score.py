"""Score the real-tools run from live_slices.py against what is true in each repo.

    python live_score.py
Ground truth comes from git: audit export or password reset files changed after the slice 1 commit make that item stale.
"""
import json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cheap, probe_status

SCEN = sys.argv[1] if len(sys.argv) > 1 else ""
LIVE = cheap.RUNS / "live"
SCRIPT = cheap.REPO / "skillmesh" / "skills" / "project-manage" / "scripts" / "plan.py"


def git(repo, *a):
    return subprocess.run(["git", *a], cwd=repo, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def tools(stream):
    calls = []
    for l in stream.read_text(encoding="utf-8").splitlines():
        if not l.startswith("{"):
            continue
        try:
            m = json.loads(l)
        except ValueError:
            continue
        if m.get("type") == "assistant":
            for b in m["message"].get("content", []):
                if b.get("type") == "tool_use":
                    calls.append((b["name"], json.dumps(b.get("input", {}))))
    return calls


for name in ("old", "draft"):
    root = LIVE / (name + (f"-{SCEN}" if SCEN else ""))
    if not root.exists():
        continue
    repo = root / "repo"
    print(f"\n===== {name} =====")
    total = {"new_input": 0, "cached": 0, "output": 0, "cost": 0.0, "turns": 0}
    for n in (1, 2, 3):
        d = root / f"slice{n}"
        if not d.exists():
            print(f"slice {n}: not run"); continue
        u = json.loads((d / "usage.json").read_text())
        us = u.get("usage") or {}
        total["new_input"] += us.get("input_tokens", 0) + us.get("cache_creation_input_tokens", 0)
        total["cached"] += us.get("cache_read_input_tokens", 0)
        total["output"] += us.get("output_tokens", 0)
        total["cost"] += u.get("cost_usd") or 0
        total["turns"] += u.get("turns") or 0
        calls = tools(d / "stream.jsonl")
        plan_calls = [c for c in calls if "plan.py" in c[1]]
        kinds = sorted({re.search(r"plan\.py\W+(check|status)(.*?)(\"|$)", c[1]).group(1) + (" --save" if "--save" in c[1] else "") for c in plan_calls if re.search(r"plan\.py\W+(check|status)", c[1])})
        print(f"slice {n}: tool calls {len(calls)}, plan.py runs {len(plan_calls)} {kinds}, error={u.get('error')}")
    print(f"consumption: new input {total['new_input']}, cached re-reads {total['cached']}, output {total['output']}, turns {total['turns']}, cost ${total['cost']:.2f}")
    heads = [(root / f"slice{n}" / "head.txt").read_text().strip() for n in (1, 2, 3) if (root / f"slice{n}" / "head.txt").exists()]
    if len(heads) == 3:
        changed = [f for f in git(repo, "diff", "--name-only", heads[0], "HEAD").splitlines() if "__pycache__" not in f]
        print("files changed after slice 1:", changed)
    print("PLAN.md present:", (repo / "PLAN.md").exists(), "| snapshot saved:", "plan-snapshot" in ((repo / "PLAN.md").read_text(encoding="utf-8") if (repo / "PLAN.md").exists() else ""))
    for n in (1, 2, 3):
        f = root / f"slice{n}" / "reply.md"
        if f.exists():
            r = probe_status.check_carry(f.read_text(encoding="utf-8")) if n == 3 else None
            if r:
                print("slice 3 reply checks:", {k: v for k, v in r.items() if not k.startswith("_")}, "| counts:", r["_counts_stated"], "| opening words:", r["_opening_words"])
    if (repo / "PLAN.md").exists():
        out = subprocess.run([sys.executable, "-I", str(SCRIPT), "status", "PLAN.md"], cwd=repo, capture_output=True, text=True, encoding="utf-8")
        print("script on final plan:\n" + out.stdout)
