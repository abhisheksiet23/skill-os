# Maintain and execute the human-facing API contract

Treat the repository-owned Postman collection as both a readable API reference and an executable check of consumer-visible behavior.

- Requests without meaningful assertions provide exploration, not a test suite.
- Establish it with the first API increment.
- On existing projects extend the agreed collection and retain useful automated tests rather than creating another competing suite.
- Preserve explicit user/project tool choices; explain a material exception to the default rather than silently omitting coverage.

## Reuse an adequate existing API suite

Postman remains the default for a new HTTP API without an adequate existing suite, and an explicit owner/project collection requirement stays binding even when other tests pass. Maintain an existing agreed collection rather than migrating platforms for a contained change.

An existing project-native suite can be the verification asset when no separate collection requirement applies and it already supplies discoverable request/response contracts and examples, meaningful assertions through the real HTTP boundary, and repeatable setup/execution against an authorized target.

- Its documented commands and results must expose failures and skips; test data, identity, cleanup and external effects remain scoped.
- Contract documentation may live beside the tests in adequate existing project records.
- Unit-only tests, mocks, status-only probes or an old green report do not establish this adequacy.

Inspect the affected coverage and distinct consumers before deciding.

- Document the selected runner, why the existing asset meets the contract and execution needs, and any gap or reserved deliverable in the project's existing record.
- Extend it for the changed behavior rather than creating a competing suite.
- If a gap remains, supply the missing contract/assertions or use the Postman default; do not waive an explicit requirement or choose a substitute solely because Postman tooling is unavailable.
- Missing targets or credentials leave real execution pending.
- This exception changes the asset choice, not the guarantees in the remaining sections: apply equivalent contract upkeep, assertions, controlled setup, candidate-bound evidence and failure reporting to the selected suite.
- Collection-specific format/folder guidance applies when Postman is selected or required.

For new collections, use an obvious `postman/` folder at the application root, with collection files and sanitized environment templates; do not hide them under a generic `api/` or `artifacts/` folder. Preserve an established location unless a move is requested or needed; when moving it, update runner paths and documentation together rather than leaving duplicate collections.

## Keep the contract current

When an endpoint is added, changed or removed, update its method/path, parameters, request body, auth, documented examples, expected responses and post-response assertions in the same change.

- Cover affected consumers and workflow folders, not just the isolated happy-path request.
- Remove obsolete expectations deliberately; do not weaken assertions to hide a regression.
- Internal refactors or compilation with an unchanged HTTP contract need relevant regression execution, not cosmetic collection edits or wholesale regeneration.
- Generated OpenAPI imports may scaffold requests but do not supply meaningful authorization/workflow assertions; avoid two independently edited copies of the same contract facts.

Keep readable request/folder names organized by capability and useful user workflows.

- Supply sanitized descriptions, non-secret environment templates, runner/version requirements, setup/data prerequisites, exact execution commands and expected results.
- Existing project structure is preferable to a new documentation tree.
- Never commit credentials, live tokens, cookie jars, private records, populated local environments or sensitive response reports.
- Run-time identifiers/tokens belong in scoped variables, not saved examples or global shared state.

## Assertions and repeatability

Assert the status codes that matter and response shape/types plus business results.

- Include validation rejection, missing/insufficient authorization, record/tenant isolation and applicable version/idempotency behavior.
- A 200 assertion alone cannot establish correct access or persisted business state.
- For a write, read through the real API when needed to verify its outcome.
- Keep detailed business permutations in unit tests and database transactions/concurrency in integration tests rather than mirroring every internal test in Postman.

Use controlled synthetic data and explicit role accounts, capture generated IDs/version values, and obtain credentials/tokens through the application's actual supported authentication setup.

- Assert setup success before dependent writes.
- Do not assume CLI support for interactive OAuth login; provide the supported token acquisition/session/CSRF procedure.
- Make folder prerequisites and ordering clear so a selected run does not accidentally depend on state from an earlier run.

Make repeated runs deliberate: isolate records using run identifiers, use bounded retry only where the contract permits it, and clean up only data created by that run through supported test facilities.

- Do not invent DELETE endpoints, relax authorization or change retention rules just to clean up tests.
- Where deletion is intentionally unavailable, use a disposable database/tenant or an agreed reset/retention process.
- Stop dependent actions after setup/auth failure and report partial cleanup; do not disguise skipped requests as passes.

## Select a compatible local runner

Prefer a supported Postman CLI local-file workflow for new suites, with an explicitly compatible collection format and pinned/tested runner.

- Keep established Newman setups when compatible; Newman does not support Postman's newer v3 collection format.
- Check current official documentation and the actual available version instead of migrating formats automatically.
- Do not assume desktop Postman, Postman CLI and Newman have identical capabilities, particularly for OAuth and multipart/local-file uploads.
- Verify file-fixture handling; use an appropriate local runner or desktop procedure where necessary, and never upload private files or results to a cloud service as an implicit workaround.

## Execute only against the authorized target

Run affected folders during authorized development verification against a known local/test target and run the agreed regression set before handoff when the environment is available.

- Development test execution is not permission to compile/publish a release, apply migrations, contact people or mutate production.
- Keep production smoke checks separately defined and owner-controlled; merely supplying a production URL does not authorize running the full write suite.
- Scope cleanup and external side effects to the approved environment.
- If tooling, accounts or an API are missing, update the artifacts, provide the command/prerequisite and mark execution pending; do not fabricate a pass or silently substitute a mock.

## Report candidate-bound results

Prefer local files/results without cloud login or synchronization unless requested.

- Supply a readable terminal summary plus a structured local report supported by the selected runner, with a nonzero exit on request/assertion failures.
- Check that options do not suppress failures, and report planned versus actually executed requests, assertions and skips.
- Store sanitized evidence under existing project conventions with candidate, runner version, target, folders and timestamp; do not promote an old report to proof of later code.

For context efficiency, read the compact summary and inspect failed requests/assertions first.

- Reuse valid evidence for an unchanged candidate/environment, rerunning affected checks when code, configuration, data or the target changes.
- Do not repeatedly load entire collections or successful response bodies into chat, write fresh ad hoc request scripts for already-covered checks, or claim token savings without measuring them.
- Unexpected failures need bounded diagnosis and correction, not repeated full runs with no new evidence.

Primary references: [Postman CLI local collection execution](https://learning.postman.com/docs/postman-cli/postman-cli-run-collection) and [Newman/Postman CLI compatibility](https://learning.postman.com/latest-v-12/docs/reference/newman-cli/migrate-to-postman-cli). These describe tool capabilities, not proof that a project's collection has run.
