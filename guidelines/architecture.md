# Architecture guidelines

Draft. Status meanings are in the [README](README.md). Most restate choices already accepted in the skills; ARC-DATA-05 and 06 are new. Full method stays in [identity and permissions](../skillmesh/skills/app-backend/references/identity-and-authorization.md) and [access and data standards](../skillmesh/skills/app-design/references/access-and-data-standards.md).

## Identity and permissions

**When:** an application has accounts, roles or restricted actions. Settle this before dependent implementation.

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| ARC-AUTH-01 | Users, Roles, Permissions (stable resource.action codes), UserRoles and RolePermissions, or the framework's equivalents. No scalar role field | Schema review | Accepted |
| ARC-AUTH-02 | No direct user grants, deny rows, hierarchies, wildcards or policy engine without a concrete requirement | Schema and policy review | Accepted |
| ARC-AUTH-03 | Access needs an active user, an explicit grant, resource scope and workflow state; unknown or missing means deny | Missing-grant, cross-scope and disabled-user tests | Accepted |
| ARC-AUTH-04 | One server-side authorization boundary; the UI reads capabilities from it and never derives them from role names | Call the API directly without the grant | Accepted |
| ARC-AUTH-05 | Local passwords use maintained bcrypt; SSO-only applications have no password fallback | Real-library tests, including the 72-byte limit | Accepted |
| ARC-AUTH-06 | External identity maps issuer and subject to a stable local user; email is never the key and external roles grant nothing by themselves | Same subject under another issuer; unknown user | Accepted |

## Relational data

**When:** an application adds or changes a relational schema.

| ID | Guideline | Check | Status |
| --- | --- | --- | --- |
| ARC-DATA-01 | Keep an adequate native migration workflow; otherwise repository-owned initial DDL and master-data SQL plus ordered changes | Clean install and upgrade from the repository | Accepted |
| ARC-DATA-02 | New .NET relational projects use EF migrations as schema authority, applied manually to SQL Server through SSMS | Project and release artifacts | Accepted |
| ARC-DATA-03 | Safe rerun and partial-failure handling | Run twice; interrupt once | Accepted |
| ARC-DATA-04 | Production startup checks compatibility and never changes schema or seeds data; administrator bootstrap is separate | Start against an older schema | Accepted |
| ARC-DATA-05 | Denormalize where useful. Showing the name or title behind an ID must not need a join: store it beside the ID. The ID stays the reference | Read the common lists and details; no join exists only to fetch a name or title | Accepted (owner, 2026-12-22) |
| ARC-DATA-06 | When the source name changes, update the copies in the same transaction, unless the record must keep the name as it was at the time (audit entries, issued documents) | Rename, then check current and historical records | Accepted (owner, 2026-12-22) |
