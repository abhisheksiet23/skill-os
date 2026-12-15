---
name: app-backend
description: Implement backend business rules, APIs, persistence, migrations, integration and SQL scripts, including read-only reconciliation queries, as the simplest correct code, with proof that it works. Use for server-side changes, SQL or contract integration in existing or new software; no frontend-first sequence is required.
---

# App Backend

Deliver the simplest backend code that is correct, with honest proof of what it does: enforced business rules, explicit API/data guarantees, compatible persistence and executed evidence where the work calls for them.

- Work in the application's repository from adequate requirements and designs, regardless of who produced them.
- Backend work does not require a prototype, frontend or prior skill invocation.

## Write the simplest correct code

Start with the most direct solution that meets the actual requirement: plain statements, the existing project's patterns, and as few moving parts as the task needs.

- Each added file, script part, layer, abstraction, option, table, tool or safety mechanism needs a present reason: a stated requirement, a failure this code can actually cause or meet, or an established project convention. "It might be needed later" and "a larger system would have it" are not reasons.
- Take safeguards from what the code does. Code that only reads needs no write recovery; a local fix needs no release package.
- Never simplify away required authorization, data integrity, transaction, idempotency or failure guarantees.
- Keep one source of truth for each fact. Compute values that can be derived, such as totals, counts and statuses, instead of storing and updating them separately.
- Separate a case only when the requirement treats it differently. Naming a state in the requirements does not mean it needs its own stored field, type or branch.
- Reuse alone does not justify a new abstraction; keep one only if it reduces what a reader must know to follow the workflow. Guard against failures the code can meet, not unsupported hypothetical input.
- Simple means needing less reasoning to understand and safely change, not shortest. Line count, formatting and passing tests are signals, not proof. Do not compress logic to save lines or files.
- When two correct solutions differ, take the one with less to read, run and maintain. If extra complexity is needed, say why in one line.

## Match the deliverable to the request

Decide what kind of work was asked for before choosing structure or references. Rules for one kind do not carry over to another.

| Request | Default deliverable |
| --- | --- |
| Read-only SQL: reconciliation, reporting, diagnosis, investigation | A script someone can open and run directly. See below. |
| One-off data correction, outside a versioned release | One script for that correction. See below. |
| Schema or master-data change released with the application | The project's migration or release artifacts, using [manual database releases](references/manual-database-releases.md). |
| Application behavior: endpoint, service, job, integration | Code in the existing structure, with checks for the affected behavior. |

If the request could be more than one kind and the answer changes what you would deliver, ask. Otherwise take the smaller reading and say so.

### Read-only SQL

- Default to one file with one plain query per check. Put a short comment above each query: what it compares and what a returned row means.
- Use the database's ordinary SQL so the script runs in the user's usual query tool.
  - Add variables, temporary tables, stored procedures, dynamic SQL, runner directives or multiple files only when the result needs them, the data volume requires them, or the user asks.
  - A value the user will change, such as a date range, can be declared once at the top.
- Do not add release material: no manifest, checksums, deployment preflight, rerun or recovery steps, or operator package.
- Keep it read-only. Temporary working tables, where needed, must not change application data.
- Take table, column and key names from the actual schema, models or migrations. Mark any name or business rule you could not confirm.
- Simple queries must still give right answers.
  - For a reconciliation, establish the two sides, the matching key and the agreed tolerance.
  - Report records missing on either side as well as differing values.
  - Prevent joins from multiplying rows before totals, and handle nulls, duplicate keys, exact money types, date boundaries and time zones where they affect the result.
- Against large or live data, bound the work and avoid needless load.

### One-off data correction

This changes real data, so keep the few guards that protect it, in the same script:

- a query showing the rows that will change and how many are expected;
- the change inside a transaction that does not commit when the affected count or values are wrong;
- a query verifying the result, and how to restore the previous values.

State whether running it twice is safe. If the correction has to ship to several environments or become part of an install or upgrade, treat it as a released change.

## Establish the working boundary

Inspect the affected implementation or schema, project instructions and accepted decisions. Scale this to the request.

- Prefer the current use-case specification or adequate equivalent for selected flows, shared rules, access/data scope, state changes, exceptions and done-checks; use the technical design for mechanisms.
  - Consult analysis findings only for rationale, evidence conflicts or unresolved decisions.
- Keep useful flow/rule references in implementation and proof without copying the specification.
- Locate and reuse the current API/data contracts, relevant handlers and existing checks before adding code or test scaffolding; deepen retrieval along the affected execution path.
- Resolve routine code choices locally; surface missing important behavior or architecture before building dependent work. Continue independent work while a genuine decision is pending.

For uncertain existing-system or external contracts, test the boundary most likely to fail with representative identity/configuration before multiplying dependent code.

- An adjacent successful operation or passing mock is insufficient.
- Preserve exact stored-to-domain mappings when they matter, and bound the affected work if the check is unavailable.

**Use predictable folders and preserve adequate existing layouts.**

- A single backend project's project file and source normally belong directly in `backend/`; add subprojects for actual component boundaries, not scaffolding defaults.
- A justified move includes project/solution references, scripts and documentation.

## Implement a complete path

For application behavior, trace endpoint or message entry through authorization, validation, business decisions, state mutation, persistence/external effects and response.

- Place enforcement at authoritative boundaries.
- Make transaction, concurrency, retry, idempotency and partial-failure behavior deliberate wherever the outcome depends on them; separate transport from storage only when it protects a real contract.

**Write for a developer returning after six years.**

- Read [readable implementation](references/readable-implementation.md) when authoring or reviewing source or SQL, including small changes.
- Apply it to the affected code without expanding into an unrelated refactor.

Load specialist detail only when the change involves it:

- **Accounts or permissions:** [identity and permissions](references/identity-and-authorization.md).
  - Settle the access structure before dependent implementation.
  - Preserve adequate existing or central policy and stable IDs; new instructions do not authorize migrating deployed access.
- **Application writes, business invariants, external effects, stored-data evolution or old/new coexistence:** [data and integration](references/data-and-integration.md).
  - Inspect representative existing data and query growth.
- **Schema or master-data change released with the application:** [manual database releases](references/manual-database-releases.md). Not for read-only SQL or a one-off correction.
- **HTTP surface changes:** any endpoint a client or browser calls over HTTP counts: JSON/REST APIs, OIDC/OAuth/protocol endpoints, discovery documents, Razor/MVC pages and form posts, webhooks.
  - Use [API checks and runner selection](references/hoppscotch-api-checks.md).
  - The deliverable is a repository-owned Hoppscotch collection with assertions, normally in `hoppscotch/`, created in the first increment that adds or changes such an endpoint.
  - Native tests (TestServer, WebApplicationFactory, unit/integration) are additional and never replace it.
  - Extend an existing collection.
  - Internal-only refactors with an unchanged HTTP contract need regression runs, not cosmetic collection edits.
  - Non-HTTP systems use appropriate native checks.

**Use supported secret input or references.**

- Raw secrets must not enter recorded arguments, URLs, scripts, logs or evidence; output redaction cannot undo input exposure.
- Missing secure input blocks the authenticated check, not independent work.
- Make failures diagnosable without leaking private payloads.

**SQL authoring and safe local generation belong to implementation.**

- Release compilation, publishing, package production and database execution remain owner-controlled unless explicitly authorized.
- If SQL generation needs unavailable tooling or an unauthorized build, supply the authorable portions and exact blocker and mark the script incomplete.

## Prove the behavior

Match proof to the work. Prove coherent increments before expanding unverified work.

- **SQL scripts:** check names and logic against the actual schema.
  - Where an authorized database or safe sample data is available, run the script and check that known matches and mismatches come out as expected.
  - Otherwise say it has not been run.
  - A script request does not call for a new test project or API collection.
- **Application behavior:** test business invariants and API/data boundaries with meaningful unit/integration checks.
  - Run affected checks in the selected API suite against the authorized development/test API, plus the agreed regression set, before handoff.
  - For any HTTP surface change, handoff names the collection path and what was added or updated.
  - If none exists, it has no assertions, or it was never run with the Hoppscotch CLI against the local/test target (or its pending execution is not reported with the exact blocker), the work is not complete.
  - An API suite does not prove every concurrency, transaction or external-system guarantee, and proof from another runner never replaces the collection deliverable.
- **Consumers:** when a consumer is in scope, exercise the real agreed boundary; separately passing frontend mocks and backend tests do not prove agreement. API-only work does not require frontend changes.
- **Defects:** establish the reproduction, isolate the cause, correct it and rerun the original case and affected regressions.

### Running checks

- Start with the tests for the changed code and what uses it, including code that reads the data it writes, and say which they were.
  - This sets the order; the required API checks and agreed regression set above are still due before handoff.
- Broaden execution when shared enforcement, schema, configuration or failures create a concrete coverage gap, by adding the tests that cover it.
  - Shared code means adding tests for its users, not automatically running everything.
  - Reuse candidate/environment-bound proof for unaffected behavior.
- Run the full suite only when the project instructions or the task require it, including as the agreed regression set, or when affected behavior cannot be covered by selecting tests.
  - Say which reason applies.
  - A command listed in documentation does not by itself make the full suite required.
- Enforce a time limit in the test command, using the project's runner or the host's own limit. Send long output to a log and show the summary and failures.
- Before a full run, check recorded run times.
  - If there are none, limit it to five minutes unless the task or project allows longer.
  - If it is expected to exceed the available time, do not start it in this session.
  - If it reaches its limit, do not keep retrying with longer limits here.
- Do not spend further steps checking on a run.
  - At its limit, stop the test run and the processes it started, and report it as not run to completion.
- A time limit meant for tests is not applied to database writes or migrations, where stopping part way can leave data inconsistent.
- A required test run is still required. Run it somewhere that gives it enough time, within the task's authorization. Until it passes, report it as incomplete or not run, never as passed, and give the command.

Report the actual target, candidate and results, or the exact unavailable runner or environment.

## Simplify before handing over

Before handoff, read the whole affected workflow in execution order, not only each change on its own, and simplify it:

- What can be removed because it is unused, derived or duplicated?
- Which distinctions are real requirements, and which exist only because of how it was built?
- Does each abstraction reduce what a reader must know to follow the workflow?
- Can repeated work have one owner without weakening correctness or recovery?

Trace the actual consumers before removing anything, check both the ordinary path and the failure conditions that justify what stays, and rerun the affected checks. Keep cleanup within scope.

## Hand over so it can be challenged

**Someone is accountable for this work and will give it a hurried, interrupted read.**

- Write so that stopping early still leaves them knowing where it stands and where you could be wrong.
- Their attention is the scarce thing: spend it on what only they can judge, in proportion to what a mistake would cost.

- Lead with where things stand, including what is not proven.
- Put your own interpretation up for challenge.
  - Where another reading of their words would change what users, money, data or access get, show what happens in a concrete case and ask.
  - Check against their original words, because your code and tests share your reading.
- Describe change as what is now different for the people affected, not as how you built it.

**A hurried reader takes in about 100 words before stopping, so hold the opening to that and count before sending.**

- How to arrange it is your judgment, and a small change needs far fewer.
- When a warning, or something they have to do, will not fit, shorten it rather than move it down or leave it out.
- Put explanation, evidence and code notes under a **Details** heading for those who want them:
  - what became simpler and which necessary complexity remains;
  - the code path reviewed and what is still hard to follow, kept apart from test results (owner readability is unverified until the owner reviews it);
  - the target and candidate;
  - consumer, migration and integration notes.

**Keep code and runnable SQL/API checks primary.**

- Link detailed evidence instead of repeating contracts or successful response bodies, and keep enough explanation to trace important rules and recovery.
- In projects adopting automatic context maintenance, update authoritative API/data decisions, candidate-bound evidence and this workstream's checkpoint; distinguish proposed from applied migrations.

Recommend analysis, technical design or independent verification only for a concrete unresolved need. The agent chooses expertise; this skill invokes none.

**Close the slice against the plan.** When this work is one slice of a larger objective, check the request against the slice goal first. If new input does not serve it, file it as a plan line and carry on: Backlog to build, RAIDD to know or decide. Only the owner replaces the goal. Under the opening put the plan's position:

- Done and current, of the total.
- What changed since the last report. Say plainly anything that went backward, such as an earlier "done" that is now stale.
- Work this slice did that the plan does not cover.
- What is left, what waits on others, and the next action.

Where the project keeps a `PLAN.md` with a status script, set states from this slice's evidence and use the script's output. Otherwise write the same facts by hand. Done means the acceptance condition has current evidence against the real target. Owner acceptance stays the owner's.
