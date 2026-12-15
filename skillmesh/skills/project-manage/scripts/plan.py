"""Read a project's PLAN.md and report what is done, what is left and what must not be forgotten, from evidence.

    python plan.py check  [PLAN.md]           validate the plan; exit 1 on any error
    python plan.py status [PLAN.md] [--save]  print the slice footer; --save records it as the last report
    python plan.py resume [PLAN.md]           print the re-entry brief for a fresh agent or a return after weeks

Read-only unless --save. Standard library only. Needs git for proof and unplanned-work checks.

PLAN.md sections (headings, tables use "|"; older plans with "## Items" instead of "## Backlog" still work):
  ## Charter   "Key: value" lines: Outcome, Success metric, Constraints, Slice goal, Slice number.
  ## Backlog   all work, one ordered table. Columns, any order, any case:
               id | type | title | acceptance | state | proof | covers | depends | waiting | accepted | parent | change | note
  ## RAIDD     what must be remembered, decided or watched:  id | kind | entry | owner | opened | status | resolution | links
  ## Slices    one line per closed slice:                    n | goal | advanced | result | lesson | date

Backlog type: "item" (default; a deliverable with an acceptance condition) or "opp" (a hypothesis about a need).
Item states: Left, Active, Built, Blocked, Done. Done means the acceptance condition has current evidence.
Built means code exists and its checks pass but acceptance is not shown yet (for example it ran only against a mock).
Blocked means it cannot move until someone else acts.
Opportunity states: Open, Testing, Validated, Rejected, Parked.
proof: "label@commit", several separated by ";". A label naming a mock, fixture, stub or fake cannot support Done.
covers: file globs the item's code lives in, separated by ";", "," or spaces.
depends: backlog ids, comma separated. accepted: "yes" only when the owner has accepted it.
parent: the opportunity an item serves. change: "changes #n; displaces: <what>" for a change request.
waiting: a RAIDD id (such as R3) or free text saying who or what the line waits on; any open line can have one.
RAIDD kind: R risk, A assumption, I issue, D dependency, X decision. status: open or closed; closed needs a resolution.
opened: YYYY-MM-DD or MM-DD.

An item counts as done and current only when its state is Done, it has acceptance text, at least one proof commit
exists, and no file the item covers changed after that commit. Otherwise Done is reported as STALE, or rejected.
"""
import fnmatch, json, re, subprocess, sys
from datetime import date, datetime
from pathlib import Path

ITEM_STATES = ("Left", "Active", "Built", "Blocked", "Done")
OPP_STATES = ("Open", "Testing", "Validated", "Rejected", "Parked")
KINDS = {"R": "risks", "A": "assumptions", "I": "issues", "D": "dependencies", "X": "decisions"}
SINGULAR = {"R": "risk", "A": "assumption", "I": "issue", "D": "dependency", "X": "decision"}
SNAP = re.compile(r"<!--\s*plan-snapshot\s*(\{.*?\})\s*-->", re.S)
ID_REF = re.compile(r"^[A-Za-z]+\d+$")


def git(root, *args):
    done = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
    return done.returncode, done.stdout.strip()


def split_cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def sections(text):
    """Map lower-cased '## heading' to its lines."""
    out, cur = {}, None
    for l in text.splitlines():
        m = re.match(r"##\s+(.+?)\s*$", l)
        if m:
            cur = m.group(1).lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(l)
    return out


def table(lines):
    rows = [split_cells(l) for l in lines if l.strip().startswith("|")]
    if len(rows) < 2:
        return [], []
    header = [h.lower() for h in rows[0]]
    return header, [{h: (c[i] if i < len(c) else "") for i, h in enumerate(header)} for c in rows[2:]]


def parse(path):
    text = Path(path).read_text(encoding="utf-8")
    title = next((l[2:].strip() for l in text.splitlines() if l.startswith("# ")), Path(path).stem)
    secs = sections(text)
    body = secs.get("backlog", secs.get("items"))
    if body is None:
        raise SystemExit("PLAN.md has no '## Backlog' (or '## Items') heading.")
    header, items = table(body)
    if not items:
        raise SystemExit("The Backlog table has no rows.")
    header = ["item" if h == "title" else h for h in header]
    for it in items:
        if "title" in it:
            it["item"] = it.pop("title")
        it["type"] = (it.get("type") or "item").strip().lower() or "item"
    _, raidd = table(secs.get("raidd", []))
    _, slices = table(secs.get("slices", []))
    charter = {}
    for l in secs.get("charter", []):
        m = re.match(r"\s*[-*]?\s*([A-Za-z][A-Za-z ]*?)\s*:\s*(.+)$", l)
        if m:
            charter[m.group(1).lower()] = m.group(2).strip()
    snap = SNAP.search(text)
    return {"title": title, "header": header, "items": items, "raidd": raidd, "slices": slices,
            "charter": charter, "snap": json.loads(snap.group(1)) if snap else None, "text": text}


def listify(value, sep):
    return [v.strip() for v in value.split(sep) if v.strip() and v.strip() not in ("-", "none")]


def globs(value):
    return [g for g in re.split(r"[;,\s]+", value.strip()) if g and g not in ("-", "none")]


def age_days(opened):
    s = opened.strip()
    today = date.today()
    for fmt in ("%Y-%m-%d", "%m-%d"):
        try:
            d = datetime.strptime(s, fmt).date()
        except ValueError:
            continue
        if fmt == "%m-%d":
            d = d.replace(year=today.year)
            if d > today:
                d = d.replace(year=today.year - 1)
        return (today - d).days
    return None


def structure(items, raidd, header):
    """Checks that need no git: columns, types, states, links. Returns (errors, warnings)."""
    errors, warnings = [], []
    for col in ("id", "item", "state", "proof", "covers"):
        if col not in header:
            errors.append(f"Backlog table lacks the '{col}' column.")
    if errors:
        return errors, warnings
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids):
        errors.append("Duplicate backlog ids.")
    by = {i["id"]: i for i in items}
    opps = [i for i in items if i["type"] == "opp"]
    rids = [r.get("id", "") for r in raidd]
    if len(set(rids)) != len(rids):
        errors.append("Duplicate RAIDD ids.")
    for it in items:
        n = it["id"]
        if it["type"] not in ("item", "opp"):
            errors.append(f"#{n}: type '{it['type']}' must be item or opp.")
            continue
        states = OPP_STATES if it["type"] == "opp" else ITEM_STATES
        if it["state"].strip().capitalize() not in states:
            errors.append(f"#{n}: state '{it['state']}' is not one of {', '.join(states)}.")
        for d in listify(it.get("depends", ""), ","):
            if d not in ids:
                errors.append(f"#{n}: depends on unknown item #{d}.")
        parent = it.get("parent", "").strip()
        if parent and parent not in ("-", "none"):
            if parent not in by:
                errors.append(f"#{n}: parent #{parent} does not exist.")
            elif by[parent]["type"] != "opp":
                errors.append(f"#{n}: parent #{parent} is not an opportunity.")
        elif it["type"] == "item" and opps and not it.get("note", "").strip():
            warnings.append(f"#{n}: item has no parent opportunity and no note saying why.")
        change = it.get("change", "").strip()
        if change and change not in ("-", "none"):
            m = re.search(r"changes\s+#?(\w+)", change, re.I)
            if not m or m.group(1) not in by:
                errors.append(f"#{n}: change must say 'changes #n' with an existing backlog id.")
            if not re.search(r"displaces\s*:\s*\S", change, re.I):
                errors.append(f"#{n}: change must say 'displaces: <what>'.")
        w = it.get("waiting", "").strip()
        if ID_REF.match(w):
            r = next((x for x in raidd if x.get("id") == w), None)
            if r is None:
                errors.append(f"#{n}: waiting on {w}, which is not in RAIDD.")
            elif r.get("status", "").strip().lower() == "closed" and it["state"].strip().capitalize() != "Done":
                warnings.append(f"#{n}: waits on {w}, which is closed; clear the waiting cell.")
    for r in raidd:
        k, st, rid = r.get("kind", "").strip().upper(), r.get("status", "").strip().lower(), r.get("id", "")
        if k not in KINDS:
            errors.append(f"{rid}: kind '{r.get('kind', '')}' must be one of {', '.join(KINDS)}.")
        if st not in ("open", "closed"):
            errors.append(f"{rid}: status must be open or closed.")
        if st == "closed" and not r.get("resolution", "").strip():
            errors.append(f"{rid}: closed needs a resolution.")
        if st == "open" and age_days(r.get("opened", "")) is None:
            warnings.append(f"{rid}: opened date '{r.get('opened', '')}' is unreadable, so its age is unknown.")
        for l in listify(r.get("links", ""), ","):
            if l not in by:
                warnings.append(f"{rid}: links to unknown backlog id #{l}.")
    testing = [i["id"] for i in opps if i["state"].strip().capitalize() == "Testing"]
    if len(testing) > 1:
        warnings.append(f"{len(testing)} opportunities are Testing (#{', #'.join(testing)}); the limit is one.")
    active = [i["id"] for i in items if i["type"] == "item" and i["state"].strip().capitalize() == "Active"]
    if len(active) > 2:
        warnings.append(f"{len(active)} items are Active; the limit is one or two.")
    return errors, warnings


def evaluate(root, items, header, raidd=None):
    """Returns (errors, derived) where derived maps id -> dict(state, why)."""
    errors, _ = structure(items, raidd or [], header)
    derived = {}
    if errors:
        return errors, derived
    have_git = root is not None
    for it in items:
        n, state = it["id"], it["state"].strip().capitalize()
        if it["type"] == "opp":
            derived[n] = {"state": state, "why": it.get("note", "")}
            continue
        if state == "Blocked" and not (it.get("note", "").strip() or it.get("waiting", "").strip()):
            errors.append(f"#{n}: Blocked needs a note or a waiting entry saying what it waits on.")
        if state == "Done":
            if not it.get("acceptance", "").strip():
                errors.append(f"#{n}: Done needs an acceptance condition to be done against.")
            proofs = listify(it["proof"], ";")
            if not proofs:
                errors.append(f"#{n}: Done needs proof as label@commit.")
                continue
            if not have_git:
                derived[n] = {"state": "Done", "why": "git unavailable: proof not checked"}
                continue
            current, reasons = False, []
            for p in proofs:
                m = re.match(r"^(.+)@([0-9a-fA-F]{4,40})$", p)
                if not m:
                    errors.append(f"#{n}: proof '{p}' must look like label@commit.")
                    continue
                label, sha = m.groups()
                if re.search(r"mock|fixture|stub|fake", label, re.I):
                    errors.append(f"#{n}: proof '{p}' runs against a mock, fixture or stub, so it cannot make the item Done. Use Built until the real acceptance check runs.")
                    continue
                rc, _ = git(root, "cat-file", "-e", f"{sha}^{{commit}}")
                if rc != 0:
                    errors.append(f"#{n}: proof '{p}' names a commit that does not exist.")
                    continue
                covers = globs(it["covers"])
                if not covers:
                    errors.append(f"#{n}: Done needs 'covers' globs so staleness can be checked.")
                    break
                _, names = git(root, "diff", "--name-only", sha, "HEAD")
                changed = [f for f in names.splitlines() if any(fnmatch.fnmatch(f, g) for g in covers)]
                if changed:
                    reasons.append(f"{', '.join(changed[:3])} changed after {label}@{sha[:7]}")
                else:
                    current = True
            if current:
                derived[n] = {"state": "Done", "why": ""}
            elif reasons:
                derived[n] = {"state": "Stale", "why": "; ".join(reasons)}
            continue
        derived[n] = {"state": state, "why": it.get("waiting", "") or it.get("note", "")}
    return errors, derived


def only_items(items):
    return [i for i in items if i["type"] == "item"]


def next_action(items, derived):
    items = only_items(items)
    byid = {i["id"]: i for i in items}
    current = {n for n, d in derived.items() if d["state"] == "Done"}
    for n, d in derived.items():
        if d["state"] == "Stale" and n in byid:
            return f"re-verify #{n} {byid[n]['item']}"
    verbs = {"Active": "continue", "Built": "prove against the real target", "Left": "start"}
    for want in ("Active", "Built", "Left"):
        for it in items:
            n = it["id"]
            if derived.get(n, {}).get("state") == want and not it.get("waiting", "").strip() and all(d in current for d in listify(it.get("depends", ""), ",")):
                return f"{verbs[want]} #{n} {it['item']}"
    return "none: every open item is blocked or waiting on another"


def unplanned(root, items, snapshot):
    if root is None or not snapshot or not snapshot.get("head"):
        return None
    rc, names = git(root, "diff", "--name-only", snapshot["head"], "HEAD")
    if rc != 0:
        return None
    known = [g for it in items for g in globs(it.get("covers", ""))]
    return [f for f in names.splitlines() if f and f != "PLAN.md" and not any(fnmatch.fnmatch(f, g) for g in known)]


def open_raidd(raidd):
    rows = [r for r in raidd if r.get("status", "").strip().lower() == "open"]
    return sorted(rows, key=lambda r: -(age_days(r.get("opened", "")) or 0))


def raidd_line(r):
    a = age_days(r.get("opened", ""))
    kind = SINGULAR.get(r["kind"].strip().upper(), r["kind"])
    when = f"age {a}d" if a is not None else "age unknown"
    return f"  {r['id']} {kind} ({when}, {r.get('owner', '?')}): {r.get('entry', '')}"


def suspect_done(raidd, derived):
    """Done items that rest on a still-open assumption."""
    out = []
    for r in open_raidd(raidd):
        if r["kind"].strip().upper() == "A":
            for l in listify(r.get("links", ""), ","):
                if derived.get(l, {}).get("state") == "Done":
                    out.append((l, r["id"]))
    return out


def load(path):
    p = parse(path)
    rc, top = git(Path(path).resolve().parent, "rev-parse", "--show-toplevel")
    root = top if rc == 0 else None
    errors, derived = evaluate(root, p["items"], p["header"], p["raidd"])
    return p, root, errors, derived


def report(path, save):
    p, root, errors, derived = load(path)
    items, raidd, snap = p["items"], p["raidd"], p["snap"]
    if errors:
        print("PLAN HAS ERRORS (fix before reporting):")
        for e in errors:
            print(f"  - {e}")
        return 1
    _, warnings = structure(items, raidd, p["header"])
    work = only_items(items)
    head = git(root, "rev-parse", "--short", "HEAD")[1] if root else "no-git"
    counts = {s: sum(1 for i in work if derived[i["id"]]["state"] == s) for s in ("Done", "Stale", "Built", "Active", "Blocked", "Left")}
    accepted = sum(1 for it in work if it.get("accepted", "").strip().lower() == "yes")
    print(f"Plan: {p['title']}, as of {head}")
    if p["charter"].get("slice goal"):
        print(f"Slice goal: {p['charter']['slice goal']}")
    print(f"Done and current: {counts['Done']} of {len(work)} | built, not yet proven {counts['Built']} | stale {counts['Stale']} | active {counts['Active']} | blocked {counts['Blocked']} | left {counts['Left']} | accepted by owner {accepted}")
    opps = [i for i in items if i["type"] == "opp"]
    if opps:
        c = {s: sum(1 for i in opps if derived[i["id"]]["state"] == s) for s in OPP_STATES}
        print("Opportunities: " + " | ".join(f"{s.lower()} {c[s]}" for s in OPP_STATES))
    waiting = [(it["id"], it["item"], it["waiting"].strip()) for it in work if it.get("waiting", "").strip() and derived[it["id"]]["state"] != "Done"]
    if waiting:
        print(f"Waiting on others: {len(waiting)}")
        for n, name, w in waiting:
            print(f"  #{n} {name}: {w}")
    openr = open_raidd(raidd)
    if raidd:
        by = {k: sum(1 for r in openr if r["kind"].strip().upper() == k) for k in KINDS}
        print("Open RAIDD: " + " | ".join(f"{v} {by[k]}" for k, v in KINDS.items()))
        for r in openr[:5]:
            print(raidd_line(r))
    for n, rid in suspect_done(raidd, derived):
        print(f"Done but resting on an unchecked assumption: #{n} ({rid})")
    old = (snap or {}).get("states", {})
    changed = [(n, old[n], d["state"], d["why"]) for n, d in derived.items() if n in old and old[n] != d["state"]]
    added = [n for n in derived if snap and n not in old]
    by = {i["id"]: i["item"] for i in items}
    if not snap:
        print("Changed since last report: no earlier report saved.")
    elif changed or added:
        print("Changed since last report:")
        for n, a, b, why in changed:
            print(f"  #{n} {by[n]}: {a} -> {b}" + (f" ({why})" if b == "Stale" else ""))
        for n in added:
            print(f"  #{n} {by[n]}: new line")
    else:
        print("Changed since last report: nothing.")
    extra = unplanned(root, items, snap)
    if extra is None:
        print("Unplanned work: not checked (no saved report to compare with).")
    elif extra:
        print("Unplanned work (changed files no item covers): " + ", ".join(extra[:8]) + (" ..." if len(extra) > 8 else ""))
        print("  Add an item for it, or extend an item's 'covers', before reporting.")
    else:
        print("Unplanned work: none.")
    if "slice goal" not in p["charter"] and "charter" in sections(p["text"]):
        warnings.append("Charter has no 'Slice goal' line.")
    for w in warnings[:6]:
        print(f"Note: {w}")
    print(f"Next: {next_action(items, derived)}")
    if save:
        snapshot = "<!-- plan-snapshot " + json.dumps({"head": git(root, 'rev-parse', 'HEAD')[1] if root else "",
                                                       "states": {n: d["state"] for n, d in derived.items()}}) + " -->"
        text = SNAP.sub("", p["text"]).rstrip() + "\n\n" + snapshot + "\n"
        Path(path).write_text(text, encoding="utf-8")
        print("Saved as the last report.")
    return 0


def resume(path):
    p, root, errors, derived = load(path)
    if errors:
        print("PLAN HAS ERRORS (fix before resuming):")
        for e in errors:
            print(f"  - {e}")
        return 1
    items, raidd = p["items"], p["raidd"]
    work = only_items(items)
    print(f"Resume brief: {p['title']}")
    print("1. Charter")
    for k, v in p["charter"].items():
        print(f"   {k.capitalize()}: {v}")
    if not p["charter"]:
        print("   (no Charter section)")
    print("2. Oldest open decisions, dependencies and issues")
    held = [r for r in open_raidd(raidd) if r["kind"].strip().upper() in ("X", "D", "I")]
    for r in held[:5]:
        print(raidd_line(r))
    if not held:
        print("   none")
    print("3. Opportunities being tested, and assumptions still open")
    for i in items:
        if i["type"] == "opp" and derived[i["id"]]["state"] == "Testing":
            print(f"   #{i['id']} {i['item']}")
    for r in open_raidd(raidd):
        if r["kind"].strip().upper() == "A":
            print(raidd_line(r))
    print("4. Last closed slice")
    if p["slices"]:
        s = p["slices"][-1]
        print(f"   slice {s.get('n', '?')}: goal '{s.get('goal', '')}', result '{s.get('result', '')}', lesson '{s.get('lesson', '')}'")
    else:
        print("   none recorded")
    print("5. Top of the backlog (not Done)")
    shown = 0
    for it in work:
        if derived[it["id"]]["state"] != "Done" and shown < 3:
            w = f" [waiting: {it['waiting']}]" if it.get("waiting", "").strip() else ""
            print(f"   #{it['id']} {it['item']}: {derived[it['id']]['state']}{w}")
            shown += 1
    print("6. Re-check before building on it")
    done = [i["id"] for i in work if derived[i["id"]]["state"] == "Done"]
    stale = [i["id"] for i in work if derived[i["id"]]["state"] == "Stale"]
    print(f"   Done claims to re-verify: {', '.join('#' + d for d in done) or 'none'}; already stale: {', '.join('#' + s for s in stale) or 'none'}")
    for n, rid in suspect_done(raidd, derived):
        print(f"   #{n} rests on unchecked assumption {rid}")
    return 0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if not args or args[0] not in ("check", "status", "resume"):
        print(__doc__)
        return 2
    path = args[1] if len(args) > 1 else "PLAN.md"
    if args[0] == "resume":
        return resume(path)
    if args[0] == "check":
        p, root, errors, derived = load(path)
        for e in errors:
            print(f"error: {e}")
        if not errors:
            for w in structure(p["items"], p["raidd"], p["header"])[1]:
                print(f"warning: {w}")
        if root:
            tracked = git(root, "ls-files")[1].splitlines()
            for it in p["items"]:
                if it["type"] != "item" or it.get("state", "").strip().capitalize() == "Left":
                    continue
                for g in globs(it.get("covers", "")):
                    if not any(fnmatch.fnmatch(f, g) for f in tracked):
                        print(f"warning: #{it['id']}: covers '{g}' matches no tracked file")
        print("plan ok" if not errors else f"{len(errors)} error(s)")
        return 1 if errors else 0
    return report(path, "--save" in flags)


if __name__ == "__main__":
    sys.exit(main())
