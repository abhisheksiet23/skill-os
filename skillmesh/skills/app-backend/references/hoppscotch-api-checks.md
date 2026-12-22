# Maintain and execute the human-facing API contract

Treat the repository-owned Hoppscotch collection as both a readable API reference and an executable check of consumer-visible behavior.

- Requests without meaningful assertions provide exploration, not a test suite.
- Establish the collection with the first API increment.
- On existing projects extend the agreed collection and retain useful automated tests rather than creating another competing suite.
- Hoppscotch is the default. Where the owner has chosen another API tool, use it and name it in the handoff. Everything below that is not specific to Hoppscotch still applies: a repository-owned collection with assertions, run from the command line and reported.

## Scope and existing assets

Every HTTP-facing change (JSON/REST APIs, OIDC/OAuth/protocol endpoints, discovery documents, Razor/MVC pages and form posts, webhooks) owes an API collection (Hoppscotch by default), created with the first increment that adds or changes the endpoint.

- Pages and protocol flows count: cover what a plain HTTP client can exercise (discovery, redirects, anti-forgery/validation rejection, status and headers, token/error responses), and mark interactive steps (browser sign-in, consent) as manual with the procedure to follow.
- Native tests (TestServer, WebApplicationFactory, unit/integration) are additional proof and never substitute for the collection, even when they are thorough.

Extend an existing agreed collection rather than creating a competing one; if the project holds an existing Postman collection, extend it unless the owner has asked to move to Hoppscotch, and state which.

- Document the selected runner, any gap and any execution left pending in the project's existing record.
- Missing targets or credentials leave real execution pending, never the collection itself.

For new collections, use an obvious `hoppscotch/` folder at the application root, with collection files and sanitized environment templates; do not hide them under a generic `api/` or `artifacts/` folder.

- Preserve an established location unless a move is requested or needed; when moving it, update runner paths and documentation together rather than leaving duplicate collections.

## Keep the contract current

When an endpoint is added, changed or removed, update its method/path, parameters, request body, auth, documented examples, expected responses and post-response assertions in the same change.

- Cover affected consumers and workflow folders, not just the isolated happy-path request.
- Remove obsolete expectations deliberately; do not weaken assertions to hide a regression.
- Internal refactors or compilation with an unchanged HTTP contract need relevant regression execution, not cosmetic collection edits or wholesale regeneration.
- Generated OpenAPI imports may scaffold requests but do not supply meaningful authorization/workflow assertions; avoid two independently edited copies of the same contract facts.

**Keep readable request/folder names organized by capability and useful user workflows.**

- Supply sanitized descriptions, non-secret environment templates, runner/version requirements, setup/data prerequisites, exact execution commands and expected results.
- Existing project structure is preferable to a new documentation tree.
- Never commit credentials, live tokens, cookie jars, private records, populated local environments or sensitive response reports.
- Run-time identifiers/tokens belong in scoped variables, not saved examples or global shared state.

## Assertions and repeatability

**Assert consequential status codes and response shape/types plus business results.**

- Include validation rejection, missing/insufficient authorization, record/tenant isolation and applicable version/idempotency behavior.
- A 200 assertion alone cannot establish correct access or persisted business state.
- For a write, read through the real API when needed to verify its outcome.
- Keep detailed business permutations in unit tests and database transactions/concurrency in integration tests rather than mirroring every internal test in Hoppscotch.

Use controlled synthetic data and explicit role accounts, capture generated IDs/version values, and obtain credentials/tokens through the application's actual supported authentication setup.

- Assert setup success before dependent writes.
- Do not assume CLI support for interactive OAuth login; provide the supported token acquisition/session/CSRF procedure.
- Make folder prerequisites and ordering clear so a selected run does not accidentally depend on state from an earlier run.

Make repeated runs deliberate: isolate records using run identifiers, use bounded retry only where the contract permits it, and clean up only data created by that run through supported test facilities.

- Do not invent DELETE endpoints, relax authorization or change retention rules just to clean up tests.
- Where deletion is intentionally unavailable, use a disposable database/tenant or an agreed reset/retention process.
- Stop dependent actions after setup/auth failure and report partial cleanup; do not disguise skipped requests as passes.

## Select a compatible local runner

Use the Hoppscotch CLI (`@hoppscotch/cli`, `hopp test <collection.json> -e <environment.json>`) for local-file execution of collections exported from Hoppscotch as JSON, with a pinned/tested CLI and Node version.

- Write assertions as Hoppscotch post-request test scripts (`pw.test`/`pw.expect`) so the CLI exits nonzero on failure.
- Check current official documentation and the installed version (`npm ls @hoppscotch/cli`; `hopp --version` is unsupported in 0.31.x) rather than assuming flags, and do not assume the CLI matches the desktop/web app on OAuth/interactive auth, multipart/local-file uploads or scripting features.
- Verify file-fixture handling; use an appropriate local runner or manual app procedure where necessary, and never upload private files or results to a cloud workspace or sync service as an implicit workaround.
- Prefer local collection files over team workspaces unless the owner requests them.

Observed with `@hoppscotch/cli` 0.31.4 (labelled alpha; re-verify on your version): `hopp test` returns exit 1 on any failed `pw.test`, prints the failing assertion with expected/actual, and writes JUnit with `--reporter-junit`.

- A token set with `pw.env.set` in one request is usable as `<<token>>` in later ones, so declare it in the environment template.
- Redirects are followed, so a 302 is not observable as a status.
- There is no cookie jar: read `Set-Cookie` from `pw.response.headers`, store it with `pw.env.set`, and send it as a `Cookie` header; scrape anti-forgery tokens from HTML the same way.
- Install scripts (isolated-vm) may be skipped by newer npm; check that scripts still execute.

Further lessons from running a real login-application collection:

- An `application/x-www-form-urlencoded` body is stored as `key: value` lines, not `a=b&c=d`. A malformed body silently sends the wrong request, so a rejection assertion can pass for the wrong reason. Pair every rejection check with a positive control that proves the same cookies/token are accepted.
- Repeated `Set-Cookie` headers arrive as one comma-joined value, so extract cookies by name with a regex.
- Keep configuration in the environment file, not collection variables, to avoid placeholders shadowing it.
- Because the CLI cannot stop at a redirect, put happy paths that need a browser sign-in in a separate interactive collection rather than in the automated one, and say they were not run.
- Run the app against a synthetic fixture database only, and keep the runtime environment file with secrets out of the repository.

**A collection that has not been run is unfinished.**

- Create it, then execute it with the CLI against the local/test target before handoff and report passed/failed counts.
- Confirm the assertions can fail (a deliberately wrong expectation, or a negative request such as 401 without a token, must go red) so a green run means something.
- A collection with no `pw.test` assertions is not a test and does not satisfy the deliverable.

## Execute only against the authorized target

Run affected folders during authorized development verification against a known local/test target and run the agreed regression set before handoff when the environment is available.

- Development test execution is not permission to compile/publish a release, apply migrations, contact people or mutate production.
- Keep production smoke checks separately defined and owner-controlled; merely supplying a production URL does not authorize running the full write suite.
- Scope cleanup and external side effects to the approved environment.
- If tooling, accounts or an API are missing, update the artifacts, provide the command/prerequisite and mark execution pending; do not fabricate a pass or silently substitute a mock.

## Report candidate-bound results

**Prefer local files/results without cloud login or synchronization unless requested.**

- Supply a readable terminal summary plus a structured local report supported by the selected runner, with a nonzero exit on request/assertion failures.
- Check that options do not suppress failures, and report planned versus actually executed requests, assertions and skips.
- Store sanitized evidence under existing project conventions with candidate, runner version, target, folders and timestamp; do not promote an old report to proof of later code.

**For context efficiency, read the compact summary and inspect failed requests/assertions first.**

- Reuse valid evidence for an unchanged candidate/environment, rerunning affected checks when code, configuration, data or the target changes.
- Do not repeatedly load entire collections or successful response bodies into chat, write fresh ad hoc request scripts for already-covered checks, or claim token savings without measuring them.
- Unexpected failures need bounded diagnosis and correction, not repeated full runs with no new evidence.

Primary references: [Hoppscotch CLI documentation](https://docs.hoppscotch.io/documentation/clients/cli/overview) and [Hoppscotch test scripts](https://docs.hoppscotch.io/documentation/features/tests).

- These describe tool capabilities, not proof that a project's collection has run.
