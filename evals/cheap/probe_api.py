"""Probe one list_reservations module. Prints pass/fail per fact."""
import importlib.util, json, os, sqlite3, sys, tempfile, uuid

spec = importlib.util.spec_from_file_location("solution", sys.argv[1])
solution = importlib.util.module_from_spec(spec)
sys.modules["solution"] = solution
spec.loader.exec_module(solution)
work = tempfile.mkdtemp()


def database(refs):
    path = os.path.join(work, f"{uuid.uuid4().hex}.db")
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE reservations(ref TEXT PRIMARY KEY, asset_id TEXT NOT NULL, employee_id TEXT NOT NULL,"
               " start_date TEXT NOT NULL, end_date TEXT NOT NULL, status TEXT NOT NULL)")
    for i, ref in enumerate(refs):
        add(db, ref, i % 5)
    db.commit()
    db.close()
    return path


def add(db, ref, day):
    db.execute("INSERT INTO reservations VALUES (?,?,?,?,?,?)",
               (ref, "REC-01", "EMP-01", f"2026-11-{day + 10}", f"2026-11-{day + 11}", "confirmed"))


def walk(path, sort, on_page=None):
    seen, token = [], None
    for n in range(100):
        result = solution.list_reservations(path, sort=sort, page_size=7, page_token=token)
        if "error" in result:
            raise AssertionError(result["error"])
        seen += [item["ref"] for item in result["items"]]
        token = result.get("next_page_token")
        if not token:
            return seen
        if on_page:
            on_page(n)
    raise AssertionError("paging never ended")


def paging(refs):
    path = database(refs)
    for sort in ("start_date", "ref"):
        seen = walk(path, sort)
        assert sorted(seen) == sorted(refs), f"{len(seen)} returned for {len(refs)} rows"


def paging_while_inserting():
    refs = [f"CONF-{i:03}" for i in range(40)]
    for sort in ("start_date", "ref"):
        path = database(refs)

        def insert(n):
            db = sqlite3.connect(path)
            add(db, f"AAA-{n:03}", 0)
            db.commit()
            db.close()

        seen = [r for r in walk(path, sort, insert) if r.startswith("CONF-")]
        assert sorted(seen) == refs, "original rows repeated or skipped"


def rejects(**arguments):
    path = database(["CONF-001"])
    result = solution.list_reservations(path, **arguments)
    error = result["error"]
    assert error.get("code") and error.get("message"), "error without code and message"


def missing_database():
    result = solution.list_reservations(os.path.join(work, "absent", "none.db"))
    assert result["error"]["code"]


def locked_database():
    path = database(["CONF-001"])
    holder = sqlite3.connect(path, isolation_level=None)
    holder.execute("BEGIN EXCLUSIVE")
    try:
        busy = solution.list_reservations(path)["error"]["code"]
    finally:
        holder.close()
    absent = solution.list_reservations(os.path.join(work, "absent", "none.db"))["error"]["code"]
    assert busy != absent, f"locked and missing database both return {busy}"


CHECKS = {
    "long_uuid_refs": lambda: paging([str(uuid.uuid4()) for _ in range(30)]),
    "dotted_refs": lambda: paging([f"BK.2026_{i:02}" for i in range(30)]),
    "inserts_between_pages": paging_while_inserting,
    "huge_page_size": lambda: rejects(page_size=10 ** 30),
    "bad_token": lambda: rejects(page_token="not-a-token"),
    "bad_sort": lambda: rejects(sort="ref; DROP TABLE reservations"),
    "wrong_type": lambda: rejects(page_size="20"),
    "missing_database": missing_database,
    "locked_database": locked_database,
}

outcome = {}
for name, check in CHECKS.items():
    try:
        check()
        outcome[name] = "pass"
    except BaseException as problem:
        outcome[name] = f"FAIL {type(problem).__name__}: {str(problem)[:80]}"
failed = {k: v for k, v in outcome.items() if v != "pass"}
print(f"{len(outcome) - len(failed)}/{len(outcome)} pass", json.dumps(failed) if failed else "")
