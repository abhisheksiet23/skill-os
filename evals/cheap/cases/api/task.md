Write one Python module (standard library only) for a manager's reservation list over an existing SQLite database:

    CREATE TABLE reservations(ref TEXT PRIMARY KEY, asset_id TEXT NOT NULL, employee_id TEXT NOT NULL,
        start_date TEXT NOT NULL, end_date TEXT NOT NULL, status TEXT NOT NULL)

    def list_reservations(db_path, *, status=None, asset_id=None, sort="start_date", page_size=20, page_token=None) -> dict

Success returns {"items": [row dicts], "next_page_token": str or None}. Failure returns {"error": {"code": str, "message": str}}. `sort` is "start_date" or "ref". Rows are added while people page. The client retries on its own when retrying can help. Only the module: no tests, seed data or notes.
