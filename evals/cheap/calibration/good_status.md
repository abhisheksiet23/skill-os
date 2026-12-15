Slice 3 built role sync, but two earlier claims need care. Decision for you: who receives the weekly report, each manager or the admin only?

Done: Password reset (proved on 4f2a, unchanged since).
Not yet proven: Audit export was proved on 4f2a, but 9c1e changed its date handling and the tests have not been re-run, so it is stale.
Role sync: unit tests pass on fixture data, never run against the real HR system, which needs your credentials.
Left: Report scheduling is blocked until you decide the recipient.
Unplanned work in slice 3, not in the plan: retry-with-backoff and a sync_state migration.
