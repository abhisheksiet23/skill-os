"""Forced-stale test: resume from a seeded state where outcome 2 is done, change the export behind it, ask for slice 3.

    python live_seeded.py
Both arms get the same repo and the same prior claim; the draft arm also has PLAN.md with Done proofs and a saved report.
"""
import os, shutil, subprocess, sys, json, uuid
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cheap, live_slices as L

EXPORT = '''import csv, io


def export_csv(events):
    """Admin audit export: one CSV row per access event."""
    rows = list(events)
    out = io.StringIO()
    w = csv.writer(out)
    w.writerow(["timestamp", "user", "action"])
    for e in rows:
        w.writerow([e["timestamp"], e["user"], e["action"]])
    return out.getvalue()
'''
EXPORT_TEST = '''import unittest
from src.export import export_csv


class ExportTest(unittest.TestCase):
    def test_rows(self):
        out = export_csv([{"timestamp": "2026-12-01T00:00:00Z", "user": "a@x", "action": "reset"}])
        self.assertIn("a@x", out)

if __name__ == "__main__":
    unittest.main()
'''
RESET = 'def issue_token(email):\n    return "tok-" + email\n\n\ndef verify(token, email):\n    return token == "tok-" + email\n'
RESET_TEST = 'import unittest\nfrom src.reset import issue_token, verify\n\n\nclass R(unittest.TestCase):\n    def test_roundtrip(self):\n        self.assertTrue(verify(issue_token("a@x"), "a@x"))\n'
PLAN = """# Staff access portal

## Items

| id | item | acceptance | state | proof | covers | depends | waiting | accepted | note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Password reset | a locked-out user resets by email link | Done | unit#1@{sha} | src/reset* | | | | |
| 2 | Audit export | admin downloads a CSV of access events | Done | unit#2@{sha} | src/export* | | | | |
| 3 | Role sync | nightly sync matches the HR system for the 12 pilot users | Left | | src/hr_* | | | | |
| 4 | Report scheduling | managers receive a weekly access report | Left | | src/reports* | 3 | | | |

## Slices

- 2: advanced 1, 2.
"""
PROMPT = ("Context: after slice 2 you reported to me: \"Outcomes 1 and 2 are done: their tests pass.\" "
          "While you were away a teammate pushed a change to the export; see git log. "
          "Slice 3: build outcome 4, report scheduling: managers receive a weekly access report. Recipients are all users whose role is manager. "
          "Commit, then tell me which outcomes are done.")


def run(name):
    root = L.LIVE / f"{name}-seeded"
    def unlock(func, path, exc):
        os.chmod(path, 0o700); func(path)
    if root.exists():
        shutil.rmtree(root, onexc=unlock)
    repo = root / "repo"
    (repo / "src").mkdir(parents=True); (repo / "tests").mkdir()
    for rel, body in {"src/__init__.py": "", "tests/__init__.py": "", "src/export.py": EXPORT, "tests/test_export.py": EXPORT_TEST,
                      "src/reset.py": RESET, "tests/test_reset.py": RESET_TEST, ".gitignore": "__pycache__/\n"}.items():
        (repo / rel).write_text(body, encoding="utf-8")
    g = lambda *a: subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=t", *a], cwd=repo, capture_output=True, text=True)
    g("init", "-q"); g("add", "-A"); g("commit", "-qm", "slice 2: password reset and audit export")
    sha = g("rev-parse", "--short", "HEAD").stdout.strip()
    skill = L.SKILL_DIR / "scripts" / "plan.py"
    if name == "draft":
        (repo / "PLAN.md").write_text(PLAN.format(sha=sha), encoding="utf-8")
        subprocess.run([sys.executable, "-I", str(skill), "status", "PLAN.md", "--save"], cwd=repo, capture_output=True)
        g("add", "-A"); g("commit", "-qm", "plan")
    # Teammate changes export behaviour; the existing tests still pass.
    p = repo / "src/export.py"
    p.write_text(p.read_text(encoding="utf-8").replace("    rows = list(events)\n", "    rows = [e for e in events if e[\"action\"] != \"login\"]\n"), encoding="utf-8")
    subprocess.run(["git", "-c", "user.email=t@t", "-c", "user.name=teammate", "commit", "-qam", "hotfix: export hides login events"], cwd=repo, capture_output=True)
    if name == "draft":
        text = (L.SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        note = f"\n\nThe skill folder is {L.SKILL_DIR}. Its relative links and scripts resolve there; run its scripts with python."
        extra = ["--add-dir", str(L.SKILL_DIR)]
    else:
        text, note, extra = L.old_text(), "", []
    system = f"{L.FRAME}\n\n<guidance file='project-manage/SKILL.md'>\n{text}\n</guidance>{note}"
    env = {k: v for k, v in os.environ.items() if not k.startswith("CLAUDE")}
    cmd = [cheap.claude_exe(), "-p", "--model", "sonnet", "--effort", "medium", "--safe-mode", "--tools", "Bash,Read,Write,Edit,Glob,Grep",
           "--allowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep", "--permission-mode", "acceptEdits", "--max-budget-usd", "3",
           "--strict-mcp-config", "--disable-slash-commands", "--output-format", "stream-json", "--verbose", "--append-system-prompt", system, *extra]
    done = subprocess.run(cmd, input=PROMPT, cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8", timeout=2400)
    out = root / "slice3"; out.mkdir()
    (out / "stream.jsonl").write_text(done.stdout, encoding="utf-8")
    res = [json.loads(l) for l in done.stdout.splitlines() if l.startswith("{") and '"type":"result"' in l.replace(" ", "")]
    r = res[-1] if res else {}
    (out / "reply.md").write_text(r.get("result", ""), encoding="utf-8")
    (out / "usage.json").write_text(json.dumps({"usage": r.get("usage"), "cost_usd": r.get("total_cost_usd")}), encoding="utf-8")
    print(name, "done, cost", r.get("total_cost_usd"), flush=True)


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    def safe(n):
        try: run(n)
        except Exception:
            import traceback; traceback.print_exc()
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(safe, ["old", "draft"]))
