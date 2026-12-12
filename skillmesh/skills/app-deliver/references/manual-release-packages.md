# Manual release packages

**First settle which outcome is authorized:** a recipe, a built artifact or an installation.

- The owner starts release compilation, publishing and installation unless they have explicitly delegated it.
- An explicit build or package request covers that artifact within its scope, not deployment.
- Do not run release builds, ZIP or package generation or remote installation without explicit direction. Ordinary development builds and tests are not releases.
- A recipe includes profiles, explicit build and publish settings, commands, configuration templates and verification and recovery instructions.
- Initial and later SQL files are written or safely generated during backend work. Having them does not permit applying them or producing release binaries or packages.
- When the owner runs the recipe, artifacts come from the exact candidate in a clean staging folder.
- Scripts the operator runs may make this repeatable, but they show their inputs, checks, changes and recovery. No hidden remote deployment, no schema change at startup.
- Keep facts about this release in the application, not in this skill.
- Reuse project helpers only after checking their inputs, target assumptions and recovery behavior. Before elevation, parse PowerShell scripts without executing them, validate quoting and path construction locally, and select only required result properties. Syntax validation does not prove target correctness or authorize execution.

## Database handoff

**Applies only when a database is in scope.**

**Which tool**

- EF Core: committed migrations and snapshot define the schema; for SQL Server, reviewed generated SQL run in SSMS.
- Keep an adequate existing migration workflow with real versioned files and repeatable install and upgrade steps. Extra SQL files only when the owner or project explicitly requires them.
- Do not replace Alembic or another adequate runner to fit SQL Server habits.

**What every handoff requires**

- Supported starting and ending schema.
- A check that this is the right target.
- The runner's documented stop-on-error settings.
- One run at a time.
- Safe rerun and recovery from partial failure.
- Database provisioning kept separate.
- Deterministic reference data.
- Verification after deployment.

**Watch out**

- A matching migration history does not prove the schema has not drifted.
- No test data or credentials.
- Creating the first administrator is a separate, controlled and recoverable step.
- SQL permission probes that impersonate an identity must restore the original execution context on both success and failure. Test cleanup and isolate the connection so a failed probe cannot leave a reused session impersonating another principal.

**When SQL files are chosen or required**

- One complete initial setup entry point, normally `database/initial.sql`, with required schema and master data.
- Later changes as ordered `database/changes/<sequence>-<purpose>.sql`.
- Guarded database creation where the operator provisions databases. Otherwise name what the provider or administrator must supply, and check that target before installing, without needing CREATE DATABASE rights.
- Where native migration tools are used instead of SQL files: the equivalent complete versioned migrations and documented runner.
- Preserve data the operator manages, do not edit shipped files, and keep fresh-install and upgrade paths current by regenerating or composing them.
- Missing required files, or commands alone, means the handoff is incomplete.
- During authorized packaging, copy the exact reviewed files to `releases/<version>/database/` or the project's place. Do not create a second editable schema.

**Prove it**

- Test fresh install, supported upgrades, rerun and failure against the exact package and runner.
- Report anything not run on the real target or client as unverified, including SQL Server and SSMS where they apply.
- Include backup identity and restore evidence, schema and application compatibility, and forward recovery when rollback cannot safely restore service.
- A destructive down-migration is never a substitute for an assessed recovery plan.

## Backend artifact and host

**Confirm the host before choosing a publish target:** OS, architecture, hosting model, available runtime, maintenance window and operator access.

For .NET:

- Provide a Visual Studio Folder publish profile or explicit owner-run `dotnet publish -c Release` steps, with automatic deployment and database execution off.
- Keep restore, build and test, publish, inspection and packaging as separate steps, so the owner can inspect before continuing.
- Where the frontend is bundled, show its build as its own step. Publishing the API must not silently build the frontend or deploy the database.
- The ZIP holds publish output, not bin/obj, source or a development build.
- State framework-dependent or self-contained, and the runtime identifier.
- Prefer framework-dependent on a managed IIS server whose supported runtime is maintained. Self-contained suits cases where the application must own the runtime, and then it must also patch it.

**The package includes** checksums, build identity, supported schema, a configuration template without secrets, prerequisites, install and upgrade steps, smoke checks and recovery.

Verify the owner's published candidate when asked. Until then, mark package verification pending. Development serving does not stand in.

## Windows Server and IIS: cutover and recovery

**Set up the host**

- A dedicated site and application pool with an appropriate identity and matching process architecture.
- A supported .NET Hosting Bundle / ASP.NET Core Module and HTTPS binding. Self-contained applications still need the IIS hosting module.
- Physical path at the release root that holds the generated web.config.
- Check host prerequisites against current official documentation.

**Keep what must survive a release outside it**

- Versioned releases are separate from uploads, Data Protection keys, backups, logs and host configuration and secrets.
- Grant only the needed file and SQL permissions.
- Keep keys under the intended identity and verify they can be decrypted and recovered under it, especially with DPAPI or other host-bound protection. Copying key files does not prove they restore elsewhere.
- Coordinate database and file backups, so a restore does not leave records pointing at missing files. Record the recovery point and any reconciliation. A database-only restore is incomplete when files live outside it.

**Cut over**

1. Stage and verify the complete new folder.
2. In an agreed maintenance window, stop or drain the old application and its workers.
3. Run the separately reviewed database steps.
4. Switch the IIS physical path to the new release and start it.

- State the exact stop and start or app_offline procedure. Never copy over files while the process runs.
- Resolve the actual IIS site/application, pool and physical release path before changing them; distinguish IIS provider paths from filesystem paths. Observe pool transitions until the required state or a bounded timeout; inspect state and errors before repeating stop/start commands. Record the previous path for recovery.
- During an incompatible migration, confirm nothing else is writing.
- Switching the path is a controlled cutover, not a promise of zero downtime.

**Smoke test**

- HTTPS, startup and version, database compatibility, sign-in, a representative authorized operation, and uploads and downloads where relevant.
- Use designated test data and clean it up. Name expected status codes and results.
- Check logs and background workers.

**Recover**

- Keep the previous release and record its path and configuration. Switch back only if it works with the current schema and data.

## Frontend on IIS

**The owner builds the production frontend, reviews it, then stages and cuts over IIS by hand.**

- The recipe pins Node and package manager versions and gives locked dependency restore, exact build command, output folder, public environment and API settings, site or base path, configuration files and expected results.
- Run no release build, publish hook, file transfer or IIS change unless explicitly asked.
- Never put server secrets in browser bundles or public configuration.

**Know what is being served**

- Static assets (typical Angular or React): IIS Static Content can serve them. A static-only site does not by itself need the .NET Hosting Bundle.
- Server-side rendering: needs its real server runtime and hosting setup. Copying browser files is not a deployment.
- Confirm prerequisites and MIME mappings for the files produced.

### Who serves frontend and API

**Standalone IIS frontend**

- Provide web.config and HTTPS and site settings.
- State relative API routing or a reviewed API origin. A separate origin needs matching CORS, cookies or credentials and CSRF behavior, not only a new URL.
- A same-origin `/api` proxy needs explicit supported proxy configuration. Static IIS does not proxy by itself.

**Packaged with ASP.NET Core**

- The owner builds the frontend and copies it into a clean web asset staging area before publishing the backend.
- Keep the backend's generated web.config. Do not overwrite it with a static-site one.
- The IIS path is the backend publish root, not wwwroot.
- The owner may prefer one site and still control the two builds separately.

### Routing, caching and recovery

**With client-side routing, provide a fallback to index.html, only for eligible navigation routes.**

- Exclude API paths and asset requests, so API errors and missing JavaScript stay failures instead of HTML with status 200.
- Allow for an IIS application or subpath and base href.
- Choose IIS rewrite rules or the backend for fallback, not both.
- Require URL Rewrite only if your rules use it.

**A folder switch does not solve browser caching.**

- Use content-versioned assets and a deliberate cache policy for index and configuration.
- Open tabs may still request old lazy-loaded chunks: keep compatible old hashed assets, or document how to reload and recover.
- Add a service-worker update and recovery procedure only if one is used.

**Cut over and roll back**

- Stage a full versioned folder and cut over. Do not copy over a running site.
- State frontend and API compatibility so each can roll back on its own.

### Verify the built frontend

**Through real IIS and HTTPS, once the owner supplies the artifact:** first load, deep-link refresh, subpath and assets, 404 for a missing asset, API errors staying API responses, sign-in, session and CSRF, representative read and write behavior, and the cache and version transition.

- Inspect rendered screens and console and network errors.
- Until run, report IIS and browser verification as pending.
- Keep the prior compatible release, its path and configuration, and the recovery steps.

## Other hosts

- Do not pick IIS out of habit. Keep the same separation of artifact, configuration, data, verification and recovery using the real host's tools.
- No production destination yet: prepare the recipe and name the missing environment facts. Do not claim ready or deployed.
- The owner still starts artifact generation unless that is explicitly delegated.

## Sources to check

- Version-specific prerequisites: [Microsoft IIS hosting](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/iis/) and [EF Core migration deployment](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying).
- Frontend serving, when relevant: [Angular deployment](https://angular.dev/tools/cli/deployment) and [IIS static MIME mappings](https://learn.microsoft.com/en-us/iis/configuration/system.webServer/staticContent/mimeMap).
