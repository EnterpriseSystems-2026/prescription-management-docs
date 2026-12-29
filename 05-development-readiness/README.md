# Development readiness · KAN-38

[KAN-7 · Product ID verification, agreed decisions and ID01–22](KAN-7-Product-ID-Verification.md)

[KAN-55 · Stock availability and inventory API tests](KAN-55-Stock-Reads.md)

[KAN-57 · Local stock batches and disposable MySQL evidence](KAN-57-Stock-Persistence.md)

[KAN-6 · Stock availability, batch mapping and ST01–11](KAN-6-Stock-Availability.md)

[KAN-59 · Live HTTPS results on pms_dev and disposable MySQL tests](KAN-59-Medication-History.md)

[KAN-61 · Local pms_dev medications and disposable MySQL checks](KAN-61-Medication-Persistence.md)

[KAN-5 · Medication history decisions and MH01–24](KAN-5-Medication-History.md)

[KAN-51 · Live pms_dev results and disposable encounter tests](KAN-51-Customer-Verification.md)

[KAN-53 · Local pms_dev installation and disposable MySQL checks](KAN-53-Customer-Persistence.md)

[KAN-4 · Customer verification, persistence and planned checks](KAN-4-Customer-Verification.md)

[KAN-47 · Live workspace checks on pms_dev and four-role policy tests](KAN-47-Workspace-Authorisation.md)

[KAN-49 · Grant integrity and database evidence](KAN-49-Grant-Integrity.md)

[KAN-41 · Workspace selection and cross-store access](KAN-41-Workspace-Authorisation.md)

[KAN-43 · Backend session checks and handover](KAN-43-Backend-Sessions.md)

[KAN-45 · Session mappings and disposable MySQL results](KAN-45-Session-Persistence.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](KAN-40-Authentication.md)

[KAN-86 · API foundation and test results](KAN-86-API-Foundation.md)

**Development database** · [KAN-87 local MySQL and Workbench](KAN-87-Local-MySQL.md) · [Deferred Azure hosting](KAN-87-Azure-Review.md) · [KAN-89 EF Core migration results](KAN-89-EF-MySQL.md)

[KAN-85 · Independent development tools](KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](Foundation-audit.md)

**29 December 2026** · [Jira status and sprint forecast](../01-project-management/Refined-backlog.md) · 36 Done, 16 In Refinement, 1 In Review and 42 To Do. Sprint 1 is active and Sprint 2 is planned. Remaining work totals 29 points in Sprint 1 and 36 in Sprint 2.

[Planning task](https://enterprisesystems-2026.atlassian.net/browse/KAN-38) · [Wiki handover](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Development-readiness) · [Scrum and release plan](../01-project-management/Scrum-and-release-plan.md)

**Review draft.** Use these five documents to prepare the first increment. The proposed environment has not been provisioned. Data examples are fictional. No application, migration or sprint starts from this plan.

| When | Team action | Evidence to retain |
|---|---|---|
| Before selecting work | Apply the [Definition of Ready](Definition-of-Ready.md) to each candidate. | Story, reviewer, unresolved dependency and planning decision. |
| Before implementation | Walk through the [environment plan](Environment-plan.md) and confirm the assessed platform. | Approved versions, owners and an agreed demonstration target. |
| While reviewing a change | Apply the [coding standards](Coding-standards.md) to the affected layers. | Jira-linked PRs, checks and review findings. |
| Before testing | Choose one [synthetic data profile](Synthetic-test-data.md). | Fixture revision, clock, actor, scope and opening state. |
| Before claiming credit | Apply the [Definition of Done](Definition-of-Done.md) to the evidence. | Actual results, remaining gaps and delivery or document acceptance. |

## First team walkthrough

Use KAN-5 as the practice item. Ask the frontend lead to explain how C001 differs from the other Alex Example. Ask the backend lead how a refused request stays out of history. The project lead checks KAN-5 AC4 against the fixture. Track the live addition and retry separately under KAN-8 AC7 in the [refined backlog](../01-project-management/Refined-backlog.md).

**Still open.** The project lead checks the current brief, assessment target, registration and stock maintenance scope. The developers review the expiry-day policy, session settings, audit retention and interrupted handover. Re-estimate implementation separately from the design tasks. Preserve individual reflection and peer assessment privately.
