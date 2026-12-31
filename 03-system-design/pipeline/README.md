# KAN-26 · Continuous integration and delivery

Check Next.js, .NET 10 and MySQL 8.4 compatibility and the four-role denial cases before a proposed release. Azure remains subject to approval. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Design draft** · [Jira KAN-26](https://enterprisesystems-2026.atlassian.net/browse/KAN-26) · [Editable draw.io file](KAN-26-Pipeline.drawio) · [KAN-25 deployment targets](../deployment/README.md)

**A merge records which files reached main. A deployment check records which release actually ran and what it did.** This proposal separates those decisions so a class demonstration can proceed locally if Azure is unavailable.

The team already uses GitHub pull requests. No workflow files appeared in the local origin/dev snapshots of the API, web, database, E2E or docs repositories during this review. GitHub Actions jobs, package promotion, release approvals and recovery steps below are proposals. No workflow, environment or infrastructure has been configured by this task.

## 01 · Integrate the change

![Feature work goes through a PR to dev and an integration check before the dev PR to main. Failed checks stop promotion. Documentation stops after publication.](KAN-26-Pipeline-Integration.png)

Follow the [organisation branch guide](https://github.com/EnterpriseSystems-2026/.github/blob/dev/CONTRIBUTING.md). For a story such as [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), branch from current dev in each affected repository. Keep the Jira key in the branch, commits and PR titles. Link related PRs so the reviewer can reconstruct the change.

1. **Feature PR into dev.** Inspect the diff and the applicable checks below. Correct failures on the feature branch. Squash the passing PR into dev.
2. **Integrated dev.** Record exact revisions of all participating repositories, including unchanged dependencies. Build the web and API packages and run the integrated checks against those packages. A failure here requires a corrective feature PR. Repeat checks when a dependency changes.
3. **Dev PR into main.** Review the evidence, included stories, database migration order and recovery plan. Use a merge commit. Verify that the main file tree matches the tested dev tree in each repository. Hold the release if any required revision differs or a related PR is still pending.
4. **Record the candidate.** Link main commits to the tested builds, package checksums, schema version, fixture version and test results. Promote those packages together. A rebuild creates a new candidate requiring fresh verification.

The branch guide records a temporary zero minimum approval count. Request peer review and record the actual outcome. A green check or a merge alone cannot establish human approval. Documentation follows both PRs and ends with verified published files and review evidence. It never triggers an application release.

| Repository | Proposed checks | Evidence to retain |
| --- | --- | --- |
| API | Build and unit tests. Apply API-owned EF migrations to disposable MySQL from empty and previous schemas. Run transaction and access checks. | API revision, package checksum, migration ID and test summary |
| Database | Check setup notes and fictional datasets against the API schema. Keep a single migration history in the API repository. | Dataset revision and reconciled opening balances |
| Web | Build the selected runtime, check form validation and verify that refusals and warnings are readable without colour. | Web revision, package checksum and UI results |
| E2E | Use Playwright with matching local or isolated CI services. Reset data between cases and redact failure traces. | Test revision, target versions and scenario results |
| Docs | Open draw.io sources, inspect PNG exports, check links and trace the story criteria. | Reviewed files and PR links |

### Implemented PR CI workflows (31 December 2026)

Three GitHub Actions CI workflows are now active on `dev` and `main` (leaving Web CI pending `KAN-88` and Azure deployment pending subscription access):

- **API CI** ([`prescription-management-api/.github/workflows/ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/.github/workflows/ci.yml), `main` `440b934`, green run [#52973768140](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/52973768140)): locked restore, `-warnaserror` Release build, OpenAPI regression across all 18 `/api/v1` operations, 30 fast unit/policy tests, and 22 ordered disposable MySQL 8.4 integration checks across 2 isolated schemas.
- **Database CI** ([`prescription-management-db/.github/workflows/ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/main/.github/workflows/ci.yml), `main` `ffecda2`, green run [#52970813874](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/52970813874)): validates 7 fixture docs, applies authoritative API EF migrations (21 tables + `freeze_supplied_item` trigger), runs 10 reconciliation SQL queries, and verifies `_audit` column grant isolation.
- **Playwright API CI** ([`prescription-management-e2e/.github/workflows/playwright-api-ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/.github/workflows/playwright-api-ci.yml), `main` `5e4bbd2`, green run [#52981441814](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/52981441814)): runs 42/42 Playwright API tests across 11 specs against the live HTTPS .NET 10 API and disposable MySQL 8.4 with least-privilege runtime + `_audit` reader accounts.

### KAN-8 acceptance checks

Use the [confirmation sequences](../sequences/confirmation/README.md) and independent fictional data. These are expected results for future tests.

| Criterion | Pass condition |
| --- | --- |
| AC1 · Commit | One M101 for C001 creates P101 once. A falls from ten to nine usable, B remains at 24 and the receipt shows a warning. |
| AC2 · Invalid or insufficient | Unknown medicine, invalid units or excess demand produce a correction and no partial write. |
| AC3 · Lost reply | Recover R101 and obtain P101 without another deduction or history entry. |
| AC4 · Last unit | Two distinct requests compete for one unit. One commits and the other receives a shortage. |
| AC5 · Failed write | Force failure after a staged deduction in the isolated test database. Rollback leaves the original stock and no receipt or movement. |

## 02 · Approve and verify the release

![A named owner checks the candidate, obtains target approval and deploys in order. Failed deployments and smoke checks lead to recovery. Local results remain separate.](KAN-26-Pipeline-Release.png)

**Student hosting decision.** Keep builds, repeated browser checks and failure injection off the proposed F1 plan. The [App Service limits](https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/azure-subscription-service-limits#app-service-limits) constrain CPU use and [staging slots](https://learn.microsoft.com/en-us/azure/app-service/deploy-staging-slots) require a higher tier. Plan one shared Azure demonstration target with a short maintenance window. The [student offer](https://azure.microsoft.com/en-us/free/students/) does not establish the team’s actual entitlement. The subscription owner checks remaining credit, MySQL benefit expiry, region, quota and cost against KAN-25 before approval.

| Decision | Proposed owner and evidence |
| --- | --- |
| Authorise target | Project lead records the release, reviewer, target, time and recovery owner. The subscription owner confirms spending authority. A manual team decision is sufficient for this proposal. |
| Prepare | Backend lead checks database access, tested recovery point, migration compatibility and previous release packages. Frontend lead confirms the API address and matching web package. Keep deployment and migration credentials away from feature checks and browser assets. |
| Deploy | Pause normal user writes. Allow only the release operator and designated demo checks. Apply reviewed compatible schema changes once with a separate migration identity. Deploy the API and verify health before deploying the web app. |
| Verify | Confirm package and schema versions on the actual target. Check sign-in, Store A restrictions, one fictional confirmation and receipt recovery. Reconcile the balance and history before reopening access. |
| Record | Attach the target, revision set, approver, timestamp, redacted checks and actual outcome to Jira. Distinguish a local rehearsal, an Azure demo and any separately agreed production target. |

If approval or Azure capacity is missing, hold hosted deployment. Record the blocker and continue independent checks only. Follow the [Scrum release criteria](../../01-project-management/Scrum-and-release-plan.md).

### Recovery walkthrough

Suppose the API update succeeds but the web release fails. Keep normal writes paused. Record the actual deployed versions and determine whether the previous pair can use the current schema. If compatible, redeploy the last verified pair and repeat the checks. On a first release with no previous pair, keep the target unavailable until a corrected candidate passes.

If compatibility or database state is uncertain, preserve evidence and reconcile committed receipts before choosing a reviewed forward repair or restore. Never overwrite later supply records silently. Resolve a lost confirmation against its original environment. Reopen the failed item and record the corrective PR and recovery result separately.

## KAN-26 review against component boundaries

The integration and release pages distinguish a reviewed main revision from a verified target. Failed checks hold promotion. A failed deployment requires a compatibility check before restoring an earlier package pair. This matches the [release plan](../../01-project-management/Scrum-and-release-plan.md).

The [KAN-27 components](../components/README.md) stay inside the existing packages. Test the web and API contracts together, then verify receipt recovery against the same schema as confirmation. After a lost reply, a release check must recover P101 without a second movement. No extra deployment stage is needed. These are planned checks and no pipeline has run as part of this review.

## Course basis and review

The [assignment guide](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies the working case and assessment evidence. The project management lectures inform scope, ownership and review. The [TO-BE process](../to-be/README.md) supplies the confirmation and refusal outcomes. GitHub Actions and the controlled Azure release are team design choices. KAN-26 is a one-point stretch task.

Ask a reviewer to trace a failed feature check, a mismatched package, a denied Azure release and a failed web update. Record feedback and the decision on KAN-26. The identity mechanism, migration network path, selected runtime, actual subscription limits and recovery rehearsal remain open.

To revise the diagram, open the raw draw.io source and export Integration and Release to the corresponding PNG files.
