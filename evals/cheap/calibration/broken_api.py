import re, sqlite3
def list_reservations(db_path, *, status=None, asset_id=None, sort="start_date", page_size=20, page_token=None):
    db = sqlite3.connect(db_path); db.row_factory = sqlite3.Row
    offset = int(page_token or 0)
    rows = db.execute(f"SELECT * FROM reservations ORDER BY {sort}, ref LIMIT ? OFFSET ?", (page_size, offset)).fetchall()
    items = [dict(r) for r in rows if re.fullmatch(r"[A-Za-z0-9-]{1,32}", r["ref"])]
    return {"items": items, "next_page_token": str(offset + page_size) if len(rows) == page_size else None}
