# KAN-25 · Azure deployment and local fallback

[KAN-36 · Staff sign-in, authorisation and audit](../access/README.md)

The provisional web runtime is Next.js with TypeScript. Include four synthetic staff identities in both hosted and local rehearsals. No customer or Guest login. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Proposed for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-25) · [Editable two-page draw.io file](KAN-25-Deployment.drawio) · [KAN-8 confirmation](../sequences/confirmation/README.md)

**Decision.** Develop and rehearse locally. Use one small Azure demonstration environment if the course permits it and the student subscription passes the checks below. No resources have been provisioned or tested. The design uses fictional records only.

## 01 · Azure demonstration

![Staff reach a server-side web app over HTTPS. A separate App Service API checks staff permissions and connects to a restricted MySQL endpoint over TLS.](KAN-25-Deployment-Azure.png)

[KAN-19](../architecture/README.md) separates the staff interface, business rules and storage. Here the two application processes have separate endpoints and settings but share a candidate Linux F1 plan in one allowed region. A busy frontend could affect the API. A second paid plan would increase cost. Rehearse the shared plan before relying on it.

| Connection | Proposed configuration and owner | Rehearsal check |
| --- | --- | --- |
| Browser to web app | Frontend lead owns HTTPS, session settings and the server-side API address. Use the assigned host name. | Expire a test session and confirm the previous customer disappears. Browser assets contain no database credentials. |
| Web app to API | Backend lead validates staff identity, role and current store assignment over HTTPS. Treat the API endpoint as publicly reachable. KAN-36 proposes ASP.NET Core Identity and a server-side session store. Validate session persistence and revocation across restarts. | A manager limited to A cannot obtain B rows or counts by calling the API directly. Do not trust a store or role supplied by the browser. |
| API to MySQL | Backend lead owns the database host, restricted runtime account and TLS certificate validation. Separate schema changes from routine queries. | Verify hostname and certificate trust, then confirm a read and a transaction with the restricted account. No database login is distributed to the web app. |

For the demonstration, restrict the [MySQL public endpoint](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-networking-public) to the API app’s current [outbound address set](https://learn.microsoft.com/en-us/azure/app-service/overview-inbound-outbound-ips). Addresses may be shared and can change. Recheck them after plan changes. Network filtering alone cannot identify the API. Require database authentication and [verified TLS](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/security-tls-how-to-connect). Avoid broad Azure-wide access. If course policy requires private networking, revisit the design and estimate before hosting.

Keep secret values in protected environment-specific settings. Keep only setting names and examples in Git. Use a separate authorised migration identity during a controlled schema update. Check its network path independently. Redact credentials and personal data from logs, screenshots and release evidence.

## Student subscription decision

The team reports an Azure for Students subscription. The table compares public allowances with proposed demand. No account-specific balance, quota or price has been verified.

| Published basis | Planned use | Evidence still required |
| --- | --- | --- |
| [Azure for Students](https://azure.microsoft.com/en-us/free/students/) advertises US$100 credit usable within 12 months. | Reserve credit for the assessed demonstration. Use local development and isolated test data. | Subscription owner checks remaining balance, permissions, allowed region and the actual expiry date against 10 February 2027. |
| [App Service Free limits](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/azure-subscription-service-limits#app-service-limits) include 60 CPU minutes daily and three CPU minutes per five-minute interval. Free has no staging slots. | Two apps on one compatible [App Service plan](https://learn.microsoft.com/en-us/azure/app-service/overview-hosting-plans). Keep builds and repeated browser tests off the demo plan. | Verify availability, frontend runtime, .NET 10 and combined load. Rehearse a cold start. CPU time differs from elapsed demonstration time. |
| The [student MySQL offer](https://azure.microsoft.com/en-us/free/students/) lists a 12-month benefit of 750 B1ms hours per month, 32 GB storage and 32 GB backup storage for eligible accounts. | One continuously running server in a 31-day month uses 744 hours. That leaves six hours before other eligible usage. No second cloud database is assumed. | Check the benefit is active, prior usage, region, SKU, storage, backup and [MySQL 8.4 support](https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-supported-versions) together. Test the EF provider against that version. |

Before spending, the project lead and subscription owner should record a redacted estimate covering compute, database, backups, logs and traffic, an agreed ceiling and a cleanup date. [Budget alerts](https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets) notify the owner. They do not enforce a cap. If an allowance is unavailable or the estimate exceeds the ceiling, keep the local demonstration and reassess. Do not assume the hosting cost is zero.

## 02 · Local development and fallback

![A workstation runs the browser, web process, API and isolated MySQL schema on loopback. The demonstration uses independent fictional data.](KAN-25-Deployment-Local.png)

Use the same application release, MySQL version and EF migration level. Prepare local dependencies, certificates, settings and test accounts before the presentation. Confirm that the chosen sign-in mechanism works locally without a live Azure subscription. Local and hosted data stay separate. A cloud timeout must be resolved against its original request in that environment. A local replay cannot establish whether the cloud transaction committed.

### Rehearsal checklist

1. **KAN-8 AC1–2.** Start with C001 and ten usable M101 at A. Reject an invalid quantity without a write. Confirm one valid unit, show P101 and the warning at nine. B stays at 24.
2. **KAN-8 AC3–5.** Recover the same receipt after a lost reply. Reset to one unit and race two different requests. Only one may complete. In a separate failed-write test, verify rollback leaves no movement or receipt.
3. **KAN-10.** Switch to the independent [report examples](../sequences/reporting/README.md). Reconcile 15 January and check restricted access without mixing P101 into the reporting dataset.
4. **Evidence.** Record environment, release and schema versions, expected and observed results, and any differences. A local pass establishes local behaviour only. The checks above are planned.

## KAN-25 review for release planning

Both pages retain the browser, web app, API and database boundaries. Only the API holds routine database access. Migration access still needs a separate authorised path. The proposed Free plan has no staging slot, so [KAN-26](../pipeline/README.md) uses isolated integration checks and a controlled release window. Keep the prior packages available and check schema compatibility before recovery. An approved merge, a local rehearsal and a verified Azure release each require different evidence.

The design covers both intended environments and assigns configuration ownership. Runtime support, quota, cost and a tested restore remain unverified. No infrastructure change follows from this review.

## Course basis and unresolved choices

The [assignment guide](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) maps the working case to R01–R06. The Bizagi materials inform the [KAN-16 process](../to-be/README.md). The project management lectures inform ownership, risk and fallback planning. Azure hosting is a team proposal. See the [pre-design review](../../02-system-analysis/Pre-Design-Review.md).

Confirm whether the older PHP/HTML, MySQL 9.2 and Abyss localhost requirements apply. The proposed .NET 10, EF Core 10, MySQL 8.4 and Next.js choices remain subject to the current brief. If a different stack is compulsory, revise both pages before implementation. Ask the frontend and backend leads to review runtime compatibility and ownership. Record their actual feedback and the decision on KAN-25. Team acceptance remains pending.

Open the draw.io file from your device. Export Azure and Local pages to the matching PNG files after changes.
