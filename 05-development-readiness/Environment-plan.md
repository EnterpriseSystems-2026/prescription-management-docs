# Development environment plan

[KAN-86 · API foundation and test results](KAN-86-API-Foundation.md)

**Development database** · [KAN-87 local MySQL and Workbench](KAN-87-Local-MySQL.md) · [Deferred Azure hosting](KAN-87-Azure-Review.md) · [KAN-89 EF Core migration results](KAN-89-EF-MySQL.md)

[KAN-85 · Independent development tools](KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](Foundation-audit.md)

[KAN-38 handover](README.md) · [Architecture](../03-system-design/architecture/README.md) · [Deployment](../03-system-design/deployment/README.md) · [API contract](../03-system-design/contracts/README.md)

**Purpose.** A second member should be able to reproduce the same customer, stock and report examples from clean checkouts. This is a preparation plan. No runtime, package, account, secret or hosted service is created by it.

## Decisions before setup

The project lead confirms the current cohort permits Next.js, ASP.NET Core on .NET 10, EF Core 10 Code First, MySQL 8.4 and the proposed Azure target. The older brief references PHP/HTML, MySQL 9.2 and Abyss localhost. A local .NET rehearsal alone cannot establish compliance. Use the [team decisions](../03-system-design/Decisions.md) for the provisional frontend choice where older component notes still say it is open.

Keep the five repositories as sibling checkouts under EnterpriseSystems-2026. Record an immutable revision for each. The documentation repository owns the design. Future runnable commands belong in each component README once demonstrated on a clean machine.

| Checkout | Owner and intended tooling | Evidence before sharing the setup |
|---|---|---|
| prescription-management-api | Backend lead · .NET 10 SDK, ASP.NET Core, Identity, EF Core 10, MySql.EntityFrameworkCore, xUnit | Pin a compatible SDK, EF tools and provider set. Verify restore, a disposable migration and a transaction against MySQL 8.4. |
| prescription-management-web | Frontend lead · Next.js, TypeScript, Node.js and one package manager | Select a supported Node LTS and compatible Next.js release together. Record the runtime, lockfile, clean install and production build result. |
| prescription-management-db | Backend lead · MySQL 8.4 InnoDB, local MySQL Community Server | Record engine patch, time zone, collation and fixture version. The API owns the only migration chain. |
| prescription-management-e2e | Frontend lead with independent reviewer · Playwright Test, TypeScript, Chromium initially | Pin runner and browser versions. Give each worker a separate data target and session. |
| prescription-management-docs | Project lead · Git, Markdown, draw.io and OpenAPI 3.1 viewer | Record the design revision and contract version. Review against the same revision as the other four checkouts. |

## Proposed environment boundaries

| Target | Data and identity | Use and exit check |
|---|---|---|
| Local API | Local pms_dev, restricted account | Loopback TCP 3306 and verified CA. Keep test resets separate. |
| Integration and browser tests | Fresh isolated local test database per run or worker, independent credentials and a controlled test clock | Exercise migrations, role denials and transactions. Run competing requests against the same isolated final unit only for that test. |
| Assessed demonstration | Separate Azure demo database and approved apps | Record actual target, exact release, restore point, access scope and smoke result. Never point a test reset at this target. |

The API Development profile serves https://localhost:7100. Port 3000 is proposed for the browser-facing web app. The future database connection will use verified TLS to 127.0.0.1 on port 3306. Resolve conflicts in local settings, update all consumers and record deviations. Use trusted development certificates. The browser uses the web origin and /api/v1. Next.js forwards permitted operations to the API. Only the API connects to MySQL for normal requests.

## Configuration inventory

These are proposed settings, without values. The implementation team should agree exact names before publishing setup examples.

| Setting | Supplied to | Responsibility |
|---|---|---|
| Web origin, API base address and environment name | Next.js server and API as needed | Frontend checks routing and cookie origin. Keep internal settings out of browser bundles. |
| Runtime database connection and migration connection | API runtime and controlled migration step respectively | Backend keeps credentials separate. The runtime must not own deployment privileges. |
| Session protection keys, cookie settings and allowed origins | API | Backend verifies rotation, sign-out, antiforgery, revocation and restart behaviour against KAN-36. |
| Staff enrolment secrets | Local bootstrap or protected test setup only | Generate separately per environment. No shared password in fixture files, commits, wiki, Jira or screenshots. |
| Fixture profile, business clock, worker ID and browser base address | Isolated test setup | QA verifies target identity before any reset. No public reset endpoint or deployed clock override. |

Use local user-secret storage or excluded local configuration during development and protected environment settings for hosted work. Commit only blank setting names and reproducible non-secret defaults when implementation is authorised. Inspect logs, traces and screenshots before attaching them to Jira.

## Rehearsal order after authorisation

1. **Record the baseline.** Confirm the approved platform and a clean working tree. Capture OS, tool versions, branch revisions, contract and fixture version. Confirm HTTPS trust and available ports.
2. **Prepare storage.** Check the approved local host, environment and disposable database identifier. Stop on any mismatch. Apply reviewed API-owned migrations using the migration identity. Verify the schema revision before loading one [fixture profile](Synthetic-test-data.md). Never reset a shared target.
3. **Start the API.** For KAN-86 verify GET /health/ready without a database. For the later integrated rehearsal, check provider connectivity, store-local clock and audit availability. Verify an anonymous protected read is rejected. Select a test grant and verify allowed and denied scopes. If startup fails, inspect configuration and schema compatibility without exposing connection strings.
4. **Start the web app.** Confirm same-origin routing, staff sign-in, active context version, customer match and sign-out. A failed match must remove the previous profile. If session renewal fails, check origin, HTTPS trust and token refresh before changing policy.
5. **Rehearse QA.** Compare A and B, then run the confirmation and report examples in independent profiles. A second member follows the component instructions without borrowing developer-specific settings. Record every missing prerequisite.
6. **Close the rehearsal.** Revoke test sessions, stop local services and remove only disposable resources owned by that run. Reconcile residual costs and keep sanitised evidence.

## Azure contingency

KAN-93 checks student credit, region, quota, networking and cleanup costs before any provisioning. If Azure is unavailable, continue local development and defer hosted checks. For a failed deployment, hold writes and follow the [recovery checklist](../03-system-design/contracts/Database-conventions.md#migration-and-recovery-checklist).

**Setup record to complete later** — reviewer, date, operating system, five revisions, exact versions, schema and fixture revision, target, startup order, actual outcomes, interventions and links. A plan or local result cannot establish a hosted pass.
