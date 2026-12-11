# Query and error contracts

Use this when the change adds or alters something a consumer calls to read a list, search, filter or page through records, or any boundary whose failures a consumer must handle.

- It applies to HTTP endpoints and to functions a caller treats as a service boundary.

Each item gives the rule, why it matters, and the check that catches the fault. A reference is a starting point: keep the choice that fits the data and the consumer, and record a deliberate departure.

## One failure contract

All failures leave through one shape, whatever their cause. A consumer should handle failure with one code path.

- **Shape:** a stable machine `code`, a human `message`, optional per-field `details` (field, problem) and whether a retry can help.
  - Codes are an enumerated set the consumer can switch on; messages may change without breaking anyone.
- **Classes:** invalid input, not permitted, not found, conflict with current state, temporarily unavailable (retryable), unexpected. A caller must be able to tell "fix your request" from "try again" from "report this".
- **Report together:** return every input problem in one response, not the first one found.
- **Map at the boundary:** driver and framework exceptions never reach the consumer.
  - A database lock timeout or busy error becomes the retryable class.
  - An unexpected failure becomes a generic internal code with a correlation id, and the detail goes to the log, not the response.
- **Do not leak:** a forbidden request reveals nothing about whether the record exists or what it contains.
- **Check:** one test per class asserts the full shape.
  - One test sends several bad fields at once.
  - One test forces a lock or driver failure and asserts the mapped, retryable response.
  - A function documented as "never raises" gets a test with hostile input.

## Validate inputs as data, not as hope

- **Exact types:** reject a value that merely behaves like the right type.
  - `1` is not a manager flag, a `datetime` is not a calendar date, a string is not a number.
  - Decide each field's accepted type and reject the rest with a field-level problem, never a raw `TypeError`.
- **Bounds:** cap page size and page number, string length and list size. A huge integer must produce a validation error, not an overflow or a slow query.
- **Allow-lists:** sort and filter field names come from a fixed set mapped to columns in code. Values are always bound parameters. Never build SQL from caller text, including sort direction.
- **Unknown input:** an unknown filter or sort name is an error. Silently ignoring it returns unfiltered data the caller believes is filtered.
- **Check:** one hostile value per field (wrong type, empty, oversized, injection-shaped, `10**30`) asserting a field-level error.

## Pagination follows how the data changes

Choose by behavior, and say which and why.

| Situation | Use | Reason |
| --- | --- | --- |
| Rows are added or changed while people page, or the set is large | Keyset (cursor) | Offset shifts when rows arrive, so a row repeats or vanishes between pages |
| Small, rarely changing set where jumping to page N matters | Offset, with the limitation documented | Simple, and the drift risk is small |
| Export or full scan | Keyset with a fixed upper bound | Offset cost grows with depth |

- **Total order:** every sort ends with a unique tiebreaker, normally the primary key, so equal values never swap places between pages. Apply it in the query, not after fetching.
- **Cursor:** opaque to the consumer, carrying the last row's sort values and key. Reject a tampered or mismatched cursor (changed sort or filter) with a validation error.
- **Edges:** a page past the end returns an empty page, not an error. Say what the total means and what it costs, or omit it. A total must apply the same filters and scoping as the rows.
- **Check:** a test that inserts a row between page 1 and page 2 and asserts nothing repeats or is skipped.
  - A test with many equal sort keys across a page boundary.
  - A mutation check: remove the tiebreaker and see a test fail.

## Filters mean one stated thing

- **Date ranges:** state inclusivity, whether a calendar date or an instant, and the zone.
  - For records that span dates, state whether a range matches records that overlap it or only those inside it.
  - Test both edges and a record that touches an edge.
- **Combination:** separate filters combine with AND unless documented otherwise. An empty result is a normal answer, not an error.
- **Scoping in the query:** visibility rules (own records versus all) are part of the query, so counts, pages and sorts all respect them. Filtering after the fetch leaks through totals and breaks pages.
- **Identity from authority:** who the caller is and what they may see comes from the established identity and permission source, not a flag the caller can pass.
  - Where the brief defines no such source, mark the caller-supplied value as a stand-in and name the missing decision.
- **Check:** a non-privileged caller's list, count and every page contain none of another user's records. Edge dates in and out.

## Make the boundary operable

- **Busy and timeouts:** configure the lock or busy timeout deliberately and surface expiry as the retryable class. Record the chosen value and why.
- **Rerunnable setup:** seed and setup steps can run twice without failing or duplicating data, or refuse with a clear message.
- **Schema version:** record the schema version where the application can check it, so a mismatch is reported at start instead of failing mid-request. Reference the project's migration approach if one exists.
- **Diagnosable:** log the code, correlation id and the inputs' shape, not private payloads.
- **Contract can change:** add fields without breaking existing consumers, and name how a breaking change would be introduced.
- **Check:** run setup twice. Start against a wrong schema version. Hold a lock and make a request.

## Signs the contract is weak

| Seen in the work | Likely cause |
| --- | --- |
| A bare exception class with string codes, or driver errors in responses | No failure contract; boundary mapping missing |
| Page 2 repeats a row after an insert | Offset paging with no tiebreaker, or offset where keyset was needed |
| Passing `True`, `1` and `"yes"` all work | Truthiness used for validation |
| "Never raises" in the notes, with no hostile-input test | Claim unproven |
| Tests pass after removing the tiebreaker or the scoping clause | Tests mirror the code instead of the risk |

Prove the risky behavior, not only the happy path, and say in the handoff which of these checks ran and which did not.
