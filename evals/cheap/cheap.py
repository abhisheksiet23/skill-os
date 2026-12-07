"""Cheap old-vs-new skill probe: one bare model call per variant, checked by script.

    python cheap.py CASE --old REF --new REF [--runs 1] [--model sonnet] [--effort medium]
    python cheap.py CASE --recheck            re-run the script checks on saved outputs

CASE is a folder in cases/ holding case.json ({"files": [...], "kind": "screen"|"api"}) and task.md.
The listed skill files are read from git at each REF (or from a folder of skills when REF is a directory) and pasted into the prompt, so this tests
what the text does once read, not whether a skill or reference would have been selected.
"""
import argparse, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
# Run outputs stay outside the repository.
RUNS = Path(os.environ.get("CHEAP_RUNS") or REPO.parent / f"{REPO.name}-test" / "cheap-runs")
BUNDLED = Path(os.environ.get("LOCALAPPDATA", "")) / "Claude-Data"
SYSTEM = ("You do one bounded task using the supplied guidance. You have no tools and cannot run anything. "
          "Reply with exactly one fenced code block holding the complete file, and nothing else.")


def claude_exe():
    found = shutil.which("claude")
    if found:
        return found
    bundled = sorted(BUNDLED.glob("*/claude-code/*/*/claude.exe"), key=lambda p: p.stat().st_mtime)
    if not bundled:
        sys.exit("No claude command found.")
    return str(bundled[-1])


def guidance(ref, files):
    parts = []
    for name in files:
        if Path(ref).is_dir():
            path = Path(ref) / name
            if path.exists():
                text = path.read_text(encoding="utf-8")
                parts.append(f"<guidance file='{name}'>\n{text}\n</guidance>")
            continue
        shown = subprocess.run(["git", "show", f"{ref}:skillmesh/skills/{name}"], cwd=REPO,
                               capture_output=True, text=True, encoding="utf-8")
        if shown.returncode == 0:
            parts.append(f"<guidance file='{name}'>\n{shown.stdout}\n</guidance>")
    return "\n\n".join(parts)


def call(prompt, out, model, effort):
    # The host session's variables are removed so the tool uses only its own stored sign-in.
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    empty = RUNS / "empty"
    empty.mkdir(parents=True, exist_ok=True)
    command = [claude_exe(), "-p", "--model", model, "--effort", effort, "--safe-mode", "--system-prompt", SYSTEM,
               "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
               "--output-format", "json"]
    done = subprocess.run(command, input=prompt, cwd=empty, env=env, capture_output=True,
                          text=True, encoding="utf-8", timeout=900)
    data = json.loads(done.stdout)
    if data.get("is_error"):
        raise RuntimeError(data.get("result"))
    blocks = re.findall(r"```[\w-]*\n(.*?)\n```", data["result"], re.S)
    out.mkdir(parents=True, exist_ok=True)
    (out / "reply.md").write_text(data["result"], encoding="utf-8")
    usage = data["usage"]
    tokens = {
        "input": usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0),
        "cached": usage.get("cache_read_input_tokens", 0),
        "output": usage.get("output_tokens", 0),
    }
    (out / "usage.json").write_text(json.dumps(tokens), encoding="utf-8")
    return max(blocks, key=len) if blocks else data["result"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case")
    parser.add_argument("--old")
    parser.add_argument("--new")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--effort", default="medium")
    parser.add_argument("--recheck", action="store_true")
    args = parser.parse_args()

    case_dir = HERE / "cases" / args.case
    case = json.loads((case_dir / "case.json").read_text())
    task = (case_dir / "task.md").read_text(encoding="utf-8")
    results = RUNS / args.case
    name = "index.html" if case["kind"] == "screen" else "solution.py"

    if not args.recheck:
        if not (args.old and args.new):
            sys.exit("Give --old and --new, or --recheck.")
        shutil.rmtree(results, ignore_errors=True)
        jobs = []
        for variant, ref in (("old", args.old), ("new", args.new)):
            text = guidance(ref, case["files"])
            for n in range(1, args.runs + 1):
                jobs.append((results / f"{variant}-r{n}", f"{text}\n\nTask:\n{task}"))

        def run(job):
            out, prompt = job
            code = call(prompt, out, args.model, args.effort)
            (out / name).write_text(code, encoding="utf-8")

        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(run, jobs))

    import checks
    outputs = sorted(p for p in results.iterdir() if p.is_dir())
    getattr(checks, case["kind"])(outputs, results)

    total = 0
    for out in outputs:
        tokens = json.loads((out / "usage.json").read_text())
        total += sum(tokens.values())
        print(f"{out.name:8} tokens {tokens}")
    print(f"total tokens: {total}")
    print(f"outputs: {results}")


if __name__ == "__main__":
    main()
