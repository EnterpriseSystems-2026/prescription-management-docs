# KAN-86 · API foundation review

**28 December 2026 · Done · 2 points** · [Jira](https://enterprisesystems-2026.atlassian.net/browse/KAN-86) · [API instructions at the verified revision](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/8caf36f9aafa2f51c036c4e3195a5fc14662ac78/README.md)

The .NET 10 host can serve a minimal readiness response over local HTTPS without credentials or a running database. This is a technical baseline. It does not establish that a prescription journey can run.

## Review and integration

- [API PR #5](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/5) moved the reviewed feature revision 14d01de to dev as e7cf404. The review found no blocking issue in the foundation scope and no outstanding review threads.
- After verification on dev, [API PR #6](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/6) merged dev into main as 8caf36f. Git confirmed dev is an ancestor of main and both revisions contain identical files.
- The project owner approved this merge with [KAN-84](https://enterprisesystems-2026.atlassian.net/browse/KAN-84) still To Do and [KAN-85](https://enterprisesystems-2026.atlassian.net/browse/KAN-85) still In Review. Lecturer confirmation and independent workstation verification remain outstanding.

## What passed

| Check | Observed outcome |
|---|---|
| SDK and restore | SDK 10.0.405 and net10.0. Clean export with an isolated package cache passed during implementation. Locked restore and local tool restore passed again on the feature and dev revisions. |
| Package boundary | EF Core, Relational, Design and local dotnet-ef 10.0.16, MySql.EntityFrameworkCore 10.0.12 and MySql.Data 26.10.0 match KAN-89. No context, migration or database connection was introduced. |
| Quality checks | Release build with warnings treated as errors passed. Formatting passed. NuGet reported no known vulnerabilities for direct or transitive packages from the configured source at review time. |
| xUnit | Six discovered and six passed on both feature and dev. The in-memory tests cover readiness in two environments, OpenAPI exposure in Development and its absence in Production, unknown paths and unsupported methods. |
| Kestrel on dev | GET /health/ready returned 200, no-store and only {"status":"ready"}. GET /openapi/v1.json returned OpenAPI 3.1.1 listing the readiness path alone. GET /missing returned 404 and POST /health/ready returned 405 with no-store and correlation IDs. Ctrl+C shut down the host and released port 7100. |

## Reproduce from the API repository

Use the SDK pinned in global.json and a trusted local HTTPS development certificate. Run these commands in the API checkout.

```powershell
dotnet dev-certs https --check --trust
dotnet tool restore
dotnet restore --locked-mode
dotnet build -c Release --no-restore -warnaserror
dotnet test -c Release --no-build --list-tests
dotnet test -c Release --no-build
dotnet run --project src/PrescriptionManagement.Api -c Release --no-build --launch-profile Development
```

From another terminal request [readiness](https://localhost:7100/health/ready) and [development OpenAPI](https://localhost:7100/openapi/v1.json). Stop with Ctrl+C. See the linked API README for certificate and port troubleshooting.

## Contract boundary

[KAN-37](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/README.md) reserves /api/v1 for business operations. The readiness route is unversioned and checks the host only. Its routing errors use framework problem details. Staff sessions, domain error codes, business operations, application persistence, browser integration and hosted deployment were outside this review. No production deployment or independent peer sign-off is claimed.
