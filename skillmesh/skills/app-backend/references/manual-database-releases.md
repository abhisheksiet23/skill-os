# Prepare database changes an operator can execute and recover

Deliver complete versioned database artifacts and an honest account of what has been executed.

**This applies to schema and master-data changes released into an application's databases, whether a first install or an upgrade.**

- It does not apply to read-only SQL (reconciliation, reporting, diagnosis) or to a one-off data correction outside a release; do not give those scripts any of the structure below.

**Meet these guarantees with the fewest files and mechanisms that satisfy them.**

- One release change that needs several related statements is one script, not one part per statement, table or step.
- Split only for ordering the runner requires, such as provisioning outside a transaction, for a separately released change, or on request.

The library default is operator-reviewed, operator-executed database release; artifact authoring and safe generation are implementation work.

- For new .NET relational projects use EF Core migrations as schema history; for SQL Server deliver SQL for SSMS.
- Do not retrofit EF into another stack or silently replace an established migration system.
- Adopting EF on an existing unversioned or custom-versioned database requires a verified baseline against the actual schema, with existing data preserved; never mark a migration applied without establishing equivalence.
- Keep migration files and any required model snapshot in source control.
- Do not edit migrations already applied in shared environments; add a new migration.

An adequate existing native workflow, such as Alembic with its agreed runner, satisfies the handoff without additional SQL files unless the owner/project explicitly requires them.

- Adequacy means actual versioned install/upgrade artifacts, documented repeatable commands, target/baseline checks, safe rerun and partial-failure handling, preserved operator data, serialized execution and a recovery route.
- Commands without the required migration bodies are incomplete.
- Retain one schema authority; required SQL is derived/reviewed release output, not a competing schema.
- Apply the guarantees below through the selected workflow; SQL file layout, generation and SSMS batch details apply when SQL is selected or required.
- A database-free application needs no database handoff.

## Complete the install and upgrade paths

**Deliver actual repository-owned scripts during backend implementation, not only generation commands.**

- Use `database/initial.sql` as the initial setup entry point and `database/changes/<sequence>-<purpose>.sql` for later schema/master-data changes, unless an adequate project convention exists.
- Release copies belong under `releases/<version>/database/`.
- Create no change script for work that changes neither schema nor master data.

The initial entry point must create all required schema objects (tables, constraints, indexes and other required DDL), establish migration history correctly and insert applicable master/reference rows in dependency order.

- Include all required SQL directly or compose supplied, ordered files with an explicit supported runner; no missing external script, TODO body or command-only handoff counts as complete.
- Where the operator owns database provisioning, include guarded creation if absent; on SQL Server perform creation from master outside schema/data transactions, then switch to the validated target.
- Where a managed provider or separate administrator provisions the database, identify that prerequisite, responsible party and target checks, and start schema installation in the provisioned database without requiring CREATE DATABASE privileges.
- Keep target identity and required server settings explicit; do not guess environment-specific paths or policy.
- Provisioning and schema are separate responsibilities even when one entry point coordinates them.

## Preserve one schema authority

Keep one schema authority.

- With EF, derive schema SQL from committed migrations and retain exact source revision, starting/ending migration IDs and regeneration commands; do not independently hand-edit a parallel schema definition.
- SQL script execution does not run EF application seeding callbacks, so required master data must be in versioned SQL/migrations delivered with the script.
- Script authoring and safe local generation are implementation work, not permission to compile/publish a release or connect/apply SQL.
- If safe generation is unavailable or needs a separately unauthorized build, supply authorable files and commands, state precisely what is incomplete and never label placeholder SQL ready.

Each schema/master-data change gets its own ordered, descriptive script or native migration with supported source/target versions and explicit prerequisites.

- Freeze shipped/applied artifacts; correct them with a new change.
- Keep the fresh-install path current by regenerating the unreleased initial SQL or composing the frozen baseline and ordered changes through the selected workflow.
- Fresh install and upgrade must converge on the same required schema/master data without resetting customer data.

## Define safe rerun and partial-failure behavior

Idempotence means a successful rerun makes no duplicate rows/objects or unintended data changes.

- Use migration history or the stack's established version mechanism for DDL, stable unique master-data keys and insert-if-missing behavior.
- Update existing master values only for an explicit versioned product change; preserve operator-managed labels/configuration.
- Do not delete/reinsert master rows or overwrite customer data to force convergence.
- Validate the actual expected state as well as history; object existence or an applied marker cannot establish schema equivalence.
- Reject unsupported drift or wrong baselines instead of silently skipping them.
- Require serialized execution, per-change transaction/error handling where supported, completion recording only after schema and required data succeed, and an explicit recovery path for nontransactional work.
- A partially created database must be recoverable by supported rerun or a documented corrective step without dropping it by default.

Inspect generated SQL, especially renames, data movement, nullability, defaults and drops; the generator does not decide whether data loss is acceptable.

- Where a provider cannot generate idempotent SQL, use its established guarded/versioned execution mechanism and document how safe repeat execution is enforced; do not claim unsupported SQL syntax works.

## Package the operator procedure

**Provide readable execution guidance alongside the selected artifacts and preserve it in the application's release handoff.**

Use native runner equivalents for a native workflow; the SQL/SSMS details below apply only to SQL handoffs:

- Operator instructions and a manifest identifying the application candidate, database/runner compatibility, supported starting/ending schema versions, artifact order, checksums and expected results.
- Target/baseline preflight through the selected runner or reviewed SQL that confirms the intended server/database and detects relevant unsupported state.
  - Keep database creation/provisioning separate from schema transactions; do not infer server paths, recovery model, collation or backup policy without the environment requirements.
- Complete initial-install/upgrade artifacts and tested runner transaction/error behavior that halts dependent work on failure.
  - For SQL Server/SSMS, document stop-on-error behavior across batches: a bare THROW in one batch must not be assumed to stop later GO batches.
  - Use an appropriate tested mechanism, such as explicit SSMS SQLCMD mode with `:ON ERROR EXIT`.
  - If SQLCMD features are used, identify and test them and any variable substitution.
  - Serialize deployments using the chosen mechanism; EF-generated SQL is executed outside EF's migration runtime lock.
- Versioned reference-data changes with stable keys and deliberate insert/update behavior.
  - Preserve operator-managed business configuration; exclude test fixtures and credentials.
  - Bootstrap identity through the application's identity components in a separate explicit operation, with recoverable partial-failure behavior and no shared default password.
  - Do not gate all bootstrap recovery merely on whether any user exists.
- Least-privilege permission instructions or scripts, keeping deployment privileges separate from runtime access; read-only verification of objects, history, constraints and required data; backup/restore and failure-recovery instructions.

Ordinary application startup may check schema compatibility and fail clearly, but must not create, migrate or seed production databases.

- Local fixture tooling must be explicitly limited to development/test environments.
- Do not package fixtures or bootstrap secrets into the production application ZIP.

## Prove the exact package

Test the exact operator package on an empty or provider-provisioned database and an upgrade from each supported relevant baseline with representative data.

- Check rerunning, an incorrect target/baseline, and an injected mid-change failure: no false completion marker or unintended later execution.
- Verify migration history against the intended version and inspect that required data and constraints survive.
- A generated artifact or successful compilation is not database deployment evidence.
- Record unavailable selected-runner/target proof as pending, including SQL Server/SSMS where used; do not invent passes.
- Establish backup restore and application compatibility before a risky change; routing or binary rollback does not undo data changes.

Consult current primary documentation when generating or validating the release: [EF Core migration deployment](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying) and [SQLCMD scripts in SSMS](https://learn.microsoft.com/en-us/ssms/scripting/sqlcmd-scripts-query-editor).
