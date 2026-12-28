# Development environment audit and technical forecast

[KAN-86 · API foundation and test results](KAN-86-API-Foundation.md)

**Development database** · [KAN-87 local MySQL and Workbench](KAN-87-Local-MySQL.md) · [Deferred Azure hosting](KAN-87-Azure-Review.md) · [KAN-89 EF Core migration results](KAN-89-EF-MySQL.md)

[KAN-85 · Independent development tools](KAN-85-Setup.md)

**27 December 2026** · [KAN-83](https://enterprisesystems-2026.atlassian.net/browse/KAN-83) · [Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) · [Sprint forecast](../01-project-management/Refined-backlog.md) · [Environment plan](Environment-plan.md)

**Decision.** Keep the provisional stack pending KAN-84. The audit below records the original baseline. KAN-85 verified independent tools and trusted HTTPS on one workstation. Second-machine verification is pending. KAN-87 verified local MySQL and Workbench. Sprint 1 is active and Sprint 2 is planned, with 29 and 36 points remaining respectively.

## Evidence from the four checkouts

The working trees were clean. Each repository had identical file content on dev and main. The revisions below identify the audit baseline. No solution, package manifest, lockfile, migration history, runnable test suite or CI workflow was present.

| Repository | dev / main | Observed contents | First check once implementation is authorised |
|---|---|---|---|
| prescription-management-api | 7c19402 / 75c43cc | README and development guidance | Restore and test the .NET baseline, then prove the only EF migration chain against disposable MySQL. |
| prescription-management-web | abd932b / d7986d3 | README still leaves the framework open | Resolve the older wording under KAN-84. Verify a frozen install and production build. |
| prescription-management-db | 732865b / 4d501b2 | README assigns migrations to the API | Reproduce the engine settings, separate permissions and test reset boundaries. |
| prescription-management-e2e | a09f9a7 / 0da5972 | README describes a planned supply journey | Pin the browser and runner, then isolate sessions and data per worker. |

## Compatibility and open risks

| Observed on Windows 11 Pro x64 | Assessment and action |
|---|---|
| Git 2.56.1, .NET SDK 10.0.401, ASP.NET Core 10.0.12, Node 24.21.0 and npm 11.19.0 | .NET and Node resolve from another project's tools directory. Demonstrate independent resolution in a clean shell. The trusted localhost certificate expires 25 January 2027. Plan renewal before handover. |
| Global dotnet-ef 10.0.2 | [Oracle provider 10.0.12](https://www.nuget.org/packages/MySql.EntityFrameworkCore/10.0.12) requires EF Core and Relational 10.0.12 or later for net10.0 and MySql.Data 26.10.0 or later. Align the project tool and Design package with the selected EF patch. Package availability alone cannot prove migration behaviour. |
| No local MySQL service or listener on 3306 detected. Docker and Podman were unavailable in the audit shell. | KAN-87 subsequently installed local MySQL 8.4.13. Verify InnoDB transactions, isolation, rollback and a repeatable rebuild before relying on the provider. |
| Registry candidates included Next.js 16.5.3 and Playwright Test 1.66.1. No project runner or default browser cache was found. | Node 24 meets the checked [Next.js minimum](https://nextjs.org/docs/app/getting-started/installation) and fits the [Playwright platform requirements](https://playwright.dev/docs/intro). Confirm React and TypeScript compatibility through a locked build and matching Chromium run. |
| Azure CLI unavailable in the shell. No subscription inspection performed. | [Azure MySQL version support](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-supported-versions) includes 8.4. Confirm student credit, region, App Service runtime availability, networking and recovery costs in the portal. No resources were provisioned. |

The [assignment guide](../01-project-management/COMP70047-Assignment-Guide.md) flags older PHP, MySQL 9.2 and Abyss requirements. Obtain the current decision before committing to stack-specific work. No installation, migration, application test or deployment was performed during this audit.

## Sprint 1 · 16 technical points and 20 story points

| Jira | Outcome | Lead | Prerequisites | Points | Estimate basis |
|---|---|---|---|---:|---|
| [KAN-84](https://enterprisesystems-2026.atlassian.net/browse/KAN-84) | Assessment decision | Project | — | 1 | One documented decision. Track external waiting time separately. |
| [KAN-85](https://enterprisesystems-2026.atlassian.net/browse/KAN-85) | Independent tools and HTTPS | Backend | — | 2 | Two runtime paths and a repeatable HTTPS trust check. |
| [KAN-86](https://enterprisesystems-2026.atlassian.net/browse/KAN-86) | API and xUnit | Backend | KAN-84, KAN-85 | 2 | Done. HTTPS readiness and six tests passed. KAN-84 and KAN-85 remain open. Authentication stays in KAN-43. |
| [KAN-87](https://enterprisesystems-2026.atlassian.net/browse/KAN-87) | Local MySQL and Workbench | Backend | KAN-84, KAN-85 | 2 | Done. Verified restricted migration grants, rollback, cross-access denials and guarded cleanup. Defer Azure checks to KAN-93. |
| [KAN-88](https://enterprisesystems-2026.atlassian.net/browse/KAN-88) | Next.js build | Frontend | KAN-84, KAN-85 | 2 | One build toolchain and safe configuration. Login stays in KAN-44. |
| [KAN-89](https://enterprisesystems-2026.atlassian.net/browse/KAN-89) | Code First compatibility | Backend | KAN-87 for standalone tests, KAN-86 for integration | 3 | Done in an isolated harness. KAN-86 verified the package pins in the API. |
| [KAN-90](https://enterprisesystems-2026.atlassian.net/browse/KAN-90) | Playwright and Chromium | Frontend | KAN-85, KAN-88 | 2 | One browser and a smoke test. Product journeys remain in the story tasks. |
| [KAN-91](https://enterprisesystems-2026.atlassian.net/browse/KAN-91) | Integration rehearsal | Project | KAN-88, KAN-89, KAN-90 | 2 | Repeat existing component checks from a second checkout and exercise interruption. |

Run KAN-84 and KAN-85 in parallel. After both, coordinate API, database and web setup. KAN-89 gates the identity persistence work in KAN-45. KAN-91 must demonstrate clean startup and recovery before accepting integrated product behaviour. Use isolated local fixtures and record manual checks until the shared loader and CI are available.

## Sprint 2 · 18 technical points and 18 story points

| Jira | Outcome | Lead | Prerequisites | Points | Estimate basis |
|---|---|---|---|---:|---|
| [KAN-92](https://enterprisesystems-2026.atlassian.net/browse/KAN-92) | CI checks | Backend | KAN-91 | 5 | Four repository checks, coordinated revisions and a deliberately failing case. |
| [KAN-93](https://enterprisesystems-2026.atlassian.net/browse/KAN-93) | Azure feasibility | Project | KAN-84 | 3 | Compare regional quota, costs, runtime support and fallback without provisioning. |
| [KAN-94](https://enterprisesystems-2026.atlassian.net/browse/KAN-94) | Synthetic reset | Backend | KAN-89 | 5 | Shared loader, worker isolation and reset safeguards. Feature data mappings stay with their stories. |
| [KAN-95](https://enterprisesystems-2026.atlassian.net/browse/KAN-95) | Release rehearsal | Project | KAN-92, KAN-93 | 5 | Controlled promotion, failed-release rehearsal and recovery evidence on an approved target. |

Start KAN-93 early in the window. Coordinate KAN-92 and KAN-94 with KAN-8 so a single backend lead is never expected to run three changes at once. Require a testable increment and authorised target before KAN-95. Verify receipt recovery against KAN-8 when available. Hold hosted deployment if Azure is unavailable.

## Three-person capacity

| Proposed responsibility | Sprint 1 | Sprint 2 |
|---|---|---|
| Chamara, backend | Own SDK, API, MySQL and EF checks. Focus next on access control. | Prioritise atomic confirmation and database isolation. Coordinate the integration workflow. |
| Frontend lead | Establish the web build, browser runner and login screens. | Own the web and browser checks within KAN-92, report screens and recovery journey. |
| Project lead | Obtain the assessment decision and reproduce the clean setup independently. | Check student quota, coordinate the recovery rehearsal and reconcile acceptance evidence. |

Points measure team effort. The leads are proposed and do not assign individual quotas. KAN-83 has no estimate of its own. Feature-specific behaviour, schema mappings and acceptance tests remain in their original stories. Count no additional points for subtasks.

**Capacity risk is high.** The original forecast rose from 38 to 72 points. After KAN-86, KAN-87 and KAN-89, 65 remain and velocity is still unknown. Keep development at two items, review at one and QA at one. Check the database proof and clean startup at the first midpoint. If either slips, reforecast dependent stories before accepting them. Use observed Sprint 1 throughput to reconsider Sprint 2. If the approved target or time is insufficient, agree a scope reduction or extra iteration. Protect required reports, access controls, transaction safety and recovery evidence.
