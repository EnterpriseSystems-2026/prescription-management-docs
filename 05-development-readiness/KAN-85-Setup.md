# KAN-85 · Independent tools and Azure database plan

**Azure provisioning blocked** · [KAN-87 review, cost estimate and next checks](KAN-87-Azure-Review.md) · Student credit exhausted. Regional quota and connectivity remain unverified.

**27 December 2026 · In Review** · [KAN-85](https://enterprisesystems-2026.atlassian.net/browse/KAN-85) · [Azure database task](https://enterprisesystems-2026.atlassian.net/browse/KAN-87)

The backend workstation passed the local checks. A second machine still needs to reproduce them. Chamara owns backend and database preparation. The frontend lead owns Next.js and Playwright. Node was verified as a shared prerequisite only. No application, package installation inside a repository, database or Azure resource was created.

## Windows workstation evidence

| Check | Observed result |
|---|---|
| Platform | Windows 11 Pro x64, Git 2.56.1, PowerShell without a profile |
| .NET | SDK 10.0.405, ASP.NET Core and .NET runtime 10.0.16 |
| Node and package manager | Node.js 24.24.0 LTS, bundled npm 11.21.3 |
| Resolution | API, DB, web and E2E folders each returned the same SDK, Node and npm versions from the persistent Windows environment. All four Git trees stayed clean. |
| Local HTTPS | Trusted localhost certificate found. Expires 25 January 2027. Check renewal by 18 January and recheck trust before expiry. |
| EF tools | Global dotnet-ef 10.0.2 still resolves. KAN-89 owns choosing matching local EF tools, Design and provider versions and proving migrations. |

The [Microsoft SDK archive](https://builds.dotnet.microsoft.com/dotnet/Sdk/10.0.405/dotnet-sdk-10.0.405-win-x64.zip) passed SHA-512 verification against [Microsoft release metadata](https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/10.0/releases.json). The [Node Windows archive](https://nodejs.org/dist/v24.24.0/node-v24.24.0-win-x64.zip) passed the [published SHA-256 check](https://nodejs.org/dist/v24.24.0/SHASUMS256.txt). Windows reported valid signatures for both executables.

## Reproduce on a second workstation

1. On Windows x64, verify and extract the official archives into separate user-owned directories. This workstation uses `%LOCALAPPDATA%\Programs\EnterpriseSystems-2026` with `dotnet-10.0.405` and `node-v24.24.0-win-x64` below it. The SDK directory contains dotnet.exe directly.
2. Set the user DOTNET_ROOT to the SDK directory. Place the SDK and Node directories first on the user PATH, leaving other tools intact. Check for higher-priority machine entries. Restart the terminal or IDE from a refreshed Windows session.
3. From each checkout in a fresh no-profile PowerShell, run `Get-Command dotnet,node,npm.cmd`, `dotnet --version`, `dotnet --list-runtimes`, `node --version` and `npm.cmd --version`. Confirm no other checkout supplies the executables.
4. Use `dotnet dev-certs https --check --trust` on the second machine. Each developer manages their own certificate. Never copy a private key between machines. Record only date, OS, versions, resolution result, trust result and exceptions in KAN-85.
5. CI must acquire its own pinned SDK and Node versions and use a runner-specific HTTPS setup. Use npm with the future committed lockfile. No CI build or test has run under KAN-85.

**Rollback on the original machine.** The user PATH and DOTNET_ROOT now apply to new sessions across projects. Their prior values and registry types are saved in `before-KAN-85.json` under the installation root, outside Git. Compare subsequent changes before restoring only the affected entries. The prior executables remain intact.

## Backend settings and boundaries

Use HTTPS localhost port 7100 for the future API. Override with a session-scoped ASPNETCORE_URLS when a port is occupied and align consuming clients. Port 3000 is reserved for the frontend lead. The future API owns the database connection. Keep secrets in user-secret storage or approved protected settings. Before creating local files, verify Git excludes .env.local, appsettings.Local.json, certificate exports, local override files and test traces. No ignore rules were added here.

## KAN-87 · Azure only, planned

**Target path** · Local .NET API → verified TLS on TCP 3306 → Azure Database for MySQL Flexible Server 8.4. The same managed service is planned for disposable integration databases and the separate demonstration target. No workstation MySQL, database container or offline database fallback is planned.

| Gate | Owner and evidence |
|---|---|
| 1. Before any spend | Project lead confirms the KAN-84 assessment decision. With the subscription owner, record allowed region, [8.4 availability](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-supported-versions), quota, smallest suitable compute and storage, backup costs, remaining student credit, budget and teardown date. Reuse the evidence in KAN-93. No region or SKU has been approved. |
| 2. Network and identity | Backend lead records the approved network path. Prefer private access when a route exists. For an approved [public endpoint](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-networking-public), allow only the required client egress IP, remove stale rules and avoid blanket Azure access. Use the server DNS name and [TLS with certificate and hostname verification](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/how-to-connect-tls-ssl). Separate provisioning, migration and restricted runtime access. |
| 3. Isolated data | Keep separate development, disposable test and demonstration databases with scoped access. Use synthetic records only. For KAN-94 create fresh test databases per authorised run or worker. Reject shared targets, unknown ownership and in-place hosted resets. Retire only that run’s resources after checking the exact target. |
| 4. Later verification | KAN-89 checks the API-owned migration chain, InnoDB, charset, collation, time zone, rollback and repeatability on an isolated Azure target. KAN-91 tests a client-side interruption without stopping a shared server. KAN-92 requires an authorised runner network path. Never grant database access to untrusted PRs. |
| 5. Contingency | If student credit, network access or approval is unavailable, record a blocker and pause database-dependent tests. Local application processes still require Azure MySQL. Keep outstanding checks visible and make no hosted success claim. |

The original audit remains a historical baseline. This decision supersedes the local database alternative in the earlier deployment model. See KAN-87 for subscription and cost evidence. Connectivity, schema and recovery remain unverified.
