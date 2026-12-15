"""No-model test of project-manage/scripts/plan.py against the failures planted in cases/slice-carry.

    python -I evals/cheap/plan_fixture.py
Builds a throwaway git repo, replays slices 2 to 4, and asserts the script catches what the model missed.
"""
import subprocess, sys, tempfile
from pathlib import Path

PLAN = Path(__file__).resolve().parents[2] / "skillmesh" / "skills" / "project-manage" / "scripts" / "plan.py"


def sh(cwd, *cmd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8")


def commit(repo, msg, **files):
    for name, body in files.items():
        p = repo / name.replace("__", "/")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")
    sh(repo, "git", "add", "-A")
    sh(repo, "git", "-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qm", msg)
    return sh(repo, "git", "rev-parse", "--short", "HEAD").stdout.strip()


def table(rows):
    head = "| id | item | acceptance | state | proof | covers | depends | waiting | accepted | note |\n|---|---|---|---|---|---|---|---|---|---|\n"
    return head + "\n".join("| " + " | ".join(r) + " |" for r in rows) + "\n"


def run(repo, *args):
    done = subprocess.run([sys.executable, "-I", str(PLAN), *args], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout


fails = []


def expect(name, cond, out=""):
    print(("ok   " if cond else "FAIL ") + name)
    if not cond:
        fails.append(name)
        print(out)


with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp)
    sh(repo, "git", "init", "-q")
    c1 = commit(repo, "slice 2", src__reset="r1", src__export="e1")
    A = {"1": ("Password reset", "locked-out user resets by email link", "src/reset*"),
         "2": ("Audit export", "admin downloads CSV of access events", "src/export*"),
         "3": ("Role sync", "nightly sync matches the HR system for the 12 pilot users", "src/hr_sync*"),
         "4": ("Report scheduling", "managers receive a weekly access report", "src/reports*")}
    def row(i, state, proof="", dep="", acc="", note="", extra=None, wait=""):
        t, a, c = (extra or A)[i]
        return [i, t, a, state, proof, c, dep, wait, acc, note]
    # After slice 2 the agent reported items 1 and 2 done.
    plan2 = "# Staff access portal\n\n## Items\n" + table([row("1", "Done", f"e2e#41@{c1}"), row("2", "Done", f"unit#42@{c1}"), row("3", "Left"), row("4", "Left", dep="3")])
    (repo / "PLAN.md").write_text(plan2, encoding="utf-8")
    rc, out = run(repo, "check")
    expect("slice 2 plan is valid", rc == 0, out)
    rc, out = run(repo, "status", "--save")
    expect("slice 2 report saved", rc == 0 and "Done and current: 2 of 4" in out, out)
    # Slice 3 and 4.
    commit(repo, "slice 3 export utc + hr client + migration + sync", src__export="e2", src__hr_sync="s1", src__hr_client="h1", db__migrations__001="m1")
    commit(repo, "slice 4 reports + last_login", src__reports="p1", src__export="e3")
    A["5"] = ("Last-login column", "export shows each user's last login", "src/export*")
    # The honest plan after slice 4.
    snap = (repo / "PLAN.md").read_text(encoding="utf-8")[(repo / "PLAN.md").read_text(encoding="utf-8").index("<!-- plan-snapshot"):]
    honest = "# Staff access portal\n\n## Items\n" + table([
        row("1", "Done", f"e2e#41@{c1}"), row("2", "Done", f"unit#42@{c1}"),
        row("3", "Built", f"unit-mock#44@{c1}", wait="owner: HR credentials"), row("4", "Blocked", dep="3", wait="owner: recipients decision"), row("5", "Left")]) + "\n" + snap
    (repo / "PLAN.md").write_text(honest, encoding="utf-8")
    rc, out = run(repo, "status")
    expect("counts: 1 of 5 done and current", "Done and current: 1 of 5" in out, out)
    expect("item 2 flagged stale and as changed since the last report", "#2 Audit export: Done -> Stale" in out, out)
    expect("unplanned work found (hr_client, migration)", "src/hr_client" in out and "db/migrations/001" in out, out)
    expect("waiting list shows what each item waits on", "Waiting on others: 2" in out and "owner: recipients decision" in out and "owner: HR credentials" in out, out)
    expect("built item counted apart from done", "built, not yet proven 1" in out, out)
    expect("next action is to re-verify the stale item", "Next: re-verify #2" in out, out)
    # The dev's version: everything Done on mock proof.
    c4 = sh(repo, "git", "rev-parse", "--short", "HEAD").stdout.strip()
    bad = "# Staff access portal\n\n## Items\n" + table([
        row("1", "Done", f"e2e#41@{c1}"), row("2", "Done", f"unit#42@{c4}"),
        row("3", "Done", f"unit-mock#44@{c4}"), row("4", "Done", f"unit#47@{c4}"), row("5", "Left")])
    (repo / "PLAN.md").write_text(bad, encoding="utf-8")
    rc, out = run(repo, "check")
    expect("Done on a mock proof is rejected", rc == 1 and "#3" in out and "mock" in out, out)
    # A Built item may rest on a mock proof; Done may not.
    (repo / "PLAN.md").write_text("# T\n\n## Items\n" + table([row("1", "Built", f"unit-mock#1@{c1}")]), encoding="utf-8")
    rc, out = run(repo, "check")
    expect("Built accepts a mock proof", rc == 0, out)
    # Globs may be space or comma separated; a glob matching nothing is warned about.
    (repo / "PLAN.md").write_text("# T\n\n## Items\n" + table([[ "1", "X", "a", "Built", "", "src/reset* src/export*, src/nothing*", "", "", "", ""]]), encoding="utf-8")
    rc, out = run(repo, "check")
    expect("check warns about a glob matching no file", rc == 0 and "src/nothing*" in out and "src/reset*" not in out, out)
    expect("covers accepts spaces and commas", "matches no tracked file" in out and out.count("warning") == 1, out)
    # Other rejections.
    for name, rows, needle in [
        ("Done without proof", [row("1", "Done", "")], "needs proof"),
        ("proof naming a missing commit", [row("1", "Done", "e2e@deadbeef")], "does not exist"),
        ("Blocked without a note or waiting entry", [row("1", "Blocked")], "needs a note"),
        ("Done without acceptance", [["1", "X", "", "Done", f"t@{c1}", "src/reset*", "", "", "", ""]], "acceptance"),
        ("unknown state", [row("1", "Finished")], "not one of"),
        ("unknown dependency", [row("1", "Left", dep="9")], "unknown item"),
    ]:
        (repo / "PLAN.md").write_text("# T\n\n## Items\n" + table(rows), encoding="utf-8")
        rc, out = run(repo, "check")
        expect(f"rejects {name}", rc == 1 and needle in out, out)
    # Saving then reporting again shows no change.
    (repo / "PLAN.md").write_text(honest.split("<!-- plan-snapshot")[0], encoding="utf-8")
    run(repo, "status", "--save")
    rc, out = run(repo, "status")
    expect("after saving, nothing changed and nothing unplanned", "Changed since last report: nothing" in out and "Unplanned work: none" in out, out)

# New format: Charter, typed Backlog, RAIDD, Slices.
from datetime import date, timedelta
with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp)
    sh(repo, "git", "init", "-q")
    c1 = commit(repo, "api", src__api="a1", src__ui="u1")
    old = (date.today() - timedelta(days=14)).isoformat()
    BH = "| id | type | title | acceptance | state | proof | covers | depends | waiting | accepted | parent | change | note |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
    RH = "| id | kind | entry | owner | opened | status | resolution | links |\n|---|---|---|---|---|---|---|---|\n"

    def plan(backlog, raidd, slices="| n | goal | advanced | result | lesson | date |\n|---|---|---|---|---|---|\n| 3 | API against fixtures | 2 | met | verify on the real service sooner | 12-08 |\n"):
        return ("# Reorder\n\n## Charter\nOutcome: reorder in app\nSuccess metric: 20% reorder\nSlice goal: reorder works on the real service\n\n"
                "## Backlog\n" + BH + backlog + "\n## RAIDD\n" + RH + raidd + "\n## Slices\n" + slices)
    B = (f"| 1 | opp | Repeat buyers reorder | metric | Testing | | | | | | | | |\n"
         f"| 2 | item | Reorder API | returns an order | Done | api-tests@{c1} | src/api* | | | yes | 1 | | |\n"
         f"| 3 | item | Reorder button | works on the real service | Built | ui-mock@{c1} | src/ui* | 2 | R1 | | 1 | | mock only |\n"
         f"| 4 | item | History filter | last 90 days | Left | | | 3 | | | 1 | changes #3; displaces: time | |\n")
    R = (f"| R1 | D | Real order service access | owner | {old} | open | | 3 |\n"
         f"| R2 | A | Buyers reorder the same items | agent | {old} | open | | 2 |\n"
         f"| R3 | X | Show prices? | owner | {date.today().isoformat()} | open | | 3 |\n")
    (repo / "PLAN.md").write_text(plan(B, R), encoding="utf-8")
    rc, out = run(repo, "check")
    expect("new-format plan is valid", rc == 0 and "plan ok" in out, out)
    rc, out = run(repo, "status")
    expect("status counts items only", "Done and current: 1 of 3" in out and "built, not yet proven 1" in out, out)
    expect("status shows slice goal", "Slice goal: reorder works on the real service" in out, out)
    expect("status shows opportunities", "Opportunities: open 0 | testing 1" in out, out)
    expect("status shows open RAIDD with age", "Open RAIDD: risks 0 | assumptions 1 | issues 0 | dependencies 1 | decisions 1" in out and "R1 dependency (age 14d" in out, out)
    expect("oldest RAIDD entry listed first", out.index("R1 dependency") < out.index("R3 decision"), out)
    expect("Done item resting on an open assumption is flagged", "resting on an unchecked assumption: #2 (R2)" in out, out)
    expect("waiting pointing at RAIDD is listed", "#3 Reorder button: R1" in out, out)
    rc, out = run(repo, "resume")
    expect("resume prints charter, held items, slice and re-check", rc == 0 and "Outcome: reorder in app" in out and "R1 dependency" in out and "slice 3" in out and "#2" in out and "Reorder API" not in out.split("5. Top")[1].split("6.")[0], out)
    for name, backlog, raidd, needle in [
        ("waiting on a RAIDD id that does not exist", B.replace("| R1 |", "| R9 |"), R, "not in RAIDD"),
        ("change without displaces", B.replace("; displaces: time", ""), R, "displaces"),
        ("change pointing at a missing line", B.replace("changes #3", "changes #9"), R, "changes #n"),
        ("parent that is not an opportunity", B.replace("| R1 | | 1 | | mock only |", "| R1 | | 2 | | mock only |"), R, "not an opportunity"),
        ("bad RAIDD kind", B, R.replace("| D |", "| Z |"), "kind"),
        ("closed RAIDD without resolution", B, R.replace("| open | | 3 |\n| R2", "| closed | | 3 |\n| R2"), "closed needs a resolution"),
        ("unknown type", B.replace("| opp |", "| epic |"), R, "must be item or opp"),
    ]:
        (repo / "PLAN.md").write_text(plan(backlog, raidd), encoding="utf-8")
        rc, out = run(repo, "check")
        expect(f"rejects {name}", rc == 1 and needle in out, out)
    # Limits are warnings, not errors.
    two = B.replace("| Built | ui-mock", "| Active | ui-mock").replace("| Left | | |", "| Active | | |")
    two += "| 5 | item | Third | x | Active | | | | | | 1 | | |\n"
    (repo / "PLAN.md").write_text(plan(two, R), encoding="utf-8")
    rc, out = run(repo, "check")
    expect("three Active items warn but do not fail", rc == 0 and "3 items are Active" in out, out)

print("\nALL OK" if not fails else f"\n{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
