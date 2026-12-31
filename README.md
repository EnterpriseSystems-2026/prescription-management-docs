# Prescription Management System

[KAN-7 · Product ID verification, agreed decisions and ID01–22](05-development-readiness/KAN-7-Product-ID-Verification.md)

[KAN-55 · Stock availability and inventory API tests](05-development-readiness/KAN-55-Stock-Reads.md)

[KAN-57 · Local stock batches and disposable MySQL evidence](05-development-readiness/KAN-57-Stock-Persistence.md)

[KAN-6 · Stock availability, batch mapping and ST01–11](05-development-readiness/KAN-6-Stock-Availability.md)

[KAN-59 · Live HTTPS results on pms_dev and disposable MySQL tests](05-development-readiness/KAN-59-Medication-History.md)

[KAN-61 · Local pms_dev medications and disposable MySQL checks](05-development-readiness/KAN-61-Medication-Persistence.md)

[KAN-5 · Medication history decisions and MH01–24](05-development-readiness/KAN-5-Medication-History.md)

[KAN-51 · Live pms_dev results and disposable encounter tests](05-development-readiness/KAN-51-Customer-Verification.md)

[KAN-53 · Local pms_dev installation and disposable MySQL checks](05-development-readiness/KAN-53-Customer-Persistence.md)

[KAN-4 · Customer verification, persistence and planned checks](05-development-readiness/KAN-4-Customer-Verification.md)

[KAN-41 · Workspace selection and cross-store access](05-development-readiness/KAN-41-Workspace-Authorisation.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](05-development-readiness/KAN-40-Authentication.md)

[KAN-86 · API foundation and test results](05-development-readiness/KAN-86-API-Foundation.md)

**Development database** · [KAN-87 local MySQL and Workbench](05-development-readiness/KAN-87-Local-MySQL.md) · [Deferred Azure hosting](05-development-readiness/KAN-87-Azure-Review.md) · [KAN-89 EF Core migration results](05-development-readiness/KAN-89-EF-MySQL.md)

[KAN-85 · Independent development tools](05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](05-development-readiness/Foundation-audit.md)

**29 December 2026** · [Jira status and sprint forecast](01-project-management/Refined-backlog.md) · 36 Done, 16 In Refinement, 1 In Review and 42 To Do. Sprint 1 is active and Sprint 2 is planned. Remaining work totals 29 points in Sprint 1 and 36 in Sprint 2.

[Planning Kanban](https://enterprisesystems-2026.atlassian.net/jira/people/712020%3Adc77a21b-ae82-4ee0-8e2f-a293c5ff804b/boards/3) · [Scrum board](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2) · [Sprint backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog)

[Jira board workflow, WIP limits and shared filters](01-project-management/Scrum-and-release-plan.md#jira-workflow)

[Sprint 1 · Delivery subtasks and review evidence](01-project-management/Sprint-1-subtasks.md) · [Sprint 2 · Delivery subtasks and review evidence](01-project-management/Sprint-2-subtasks.md)

[Development readiness handover](05-development-readiness/README.md) · [Ready](05-development-readiness/Definition-of-Ready.md) · [Done](05-development-readiness/Definition-of-Done.md)

[KAN-37 walkthrough](03-system-design/contracts/README.md) · [OpenAPI 3.1](03-system-design/contracts/openapi.yaml) · [Database conventions](03-system-design/contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](03-system-design/access/README.md)

Start with the team decisions and the four-role access model. The stack awaits lecturer confirmation. [Decision record](03-system-design/Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**COMP70047 · Enterprise Systems · MSc group project**

Drugs 4U wants to replace paper prescription records across its stores. The [verified API, database and Playwright evidence](04-testing/Testing-Strategy.md#verified-automated-suites-and-ci-evidence) links the tested revisions and promotion runs. Use the [disposable seed setup](https://github.com/EnterpriseSystems-2026/prescription-management-db#disposable-synthetic-setup) for the two synthetic profiles. A live free-tier demo API is deployed at [https://prescription-management-api.onrender.com](https://prescription-management-api.onrender.com/health/ready) (Render Free Docker + Aiven MySQL 8.4.13 `VerifyCA`). **Next step:** build and deploy `prescription-management-web` (`KAN-88`) on Cloudflare Workers Free (reverse-proxying `/api/v1/*` to Render) and enable browser E2E journeys; second-machine reproduction and Azure verification remain open.

## Reading guide

Start with the [refined backlog](01-project-management/Refined-backlog.md) and [39 acceptance criteria](02-system-analysis/Business-Requirements-and-User-Stories.md). The [design review](03-system-design/Readiness-review.md) records the earlier baseline. Use the [planned verification record](04-testing/Testing-Strategy.md#evidence-record) for results. The design closure covers documentation only.

| Review area | Documents |
| --- | --- |
| 01 · Project management | [Assignment guide and source register](01-project-management/COMP70047-Assignment-Guide.md) · [Scrum workflow, sprint estimates and Gantt chart](01-project-management/Scrum-and-release-plan.md) |
| 02 · System analysis | [Business requirements and user stories](02-system-analysis/Business-Requirements-and-User-Stories.md) · [System analysis and sprint plan](02-system-analysis/System-Analysis-and-Sprint-Plan.md) · [Risks and questions](02-system-analysis/Pre-Design-Review.md) |
| 03 · System design | [Design plan, Jira tasks and review criteria](03-system-design/Design-plan.md) |
| 04 · Testing | [Testing strategy and planned acceptance checks](04-testing/Testing-Strategy.md) |

## Diagram collection

Start with the system boundary, then compare the paper workflow with the proposed process. Each review explains what the team still needs to confirm.

| Model and review | Preview | Editable source |
| --- | --- | --- |
| [KAN-17 · System context](03-system-design/system-context/README.md) | [Context](03-system-design/system-context/KAN-17-System-Context.png) | [draw.io](03-system-design/system-context/KAN-17-System-Context.drawio) |
| [KAN-18 · AS-IS BPMN](03-system-design/as-is/README.md) | [Paper request](03-system-design/as-is/KAN-18-AS-IS.png) | [draw.io](03-system-design/as-is/KAN-18-AS-IS.drawio) |
| [KAN-16 · TO-BE BPMN](03-system-design/to-be/README.md) | [Supply](03-system-design/to-be/KAN-16-TO-BE-Supply.png) · [Reporting](03-system-design/to-be/KAN-16-TO-BE-Reporting.png) | [draw.io, two pages](03-system-design/to-be/KAN-16-TO-BE.drawio) |
| [KAN-19 · High-level architecture](03-system-design/architecture/README.md) | [Architecture](03-system-design/architecture/KAN-19-System-Architecture.png) | [draw.io](03-system-design/architecture/KAN-19-System-Architecture.drawio) |
| [KAN-21 · Logical ERD](03-system-design/erd/README.md) and [data dictionary](03-system-design/erd/Data-dictionary.md) | [People](03-system-design/erd/KAN-21-ERD-People.png) · [Supply](03-system-design/erd/KAN-21-ERD-Supply.png) | [draw.io, two pages](03-system-design/erd/KAN-21-ERD.drawio) |
| [KAN-22 · HCI wireframes](03-system-design/wireframes/README.md) | [Navigation](03-system-design/wireframes/KAN-22-HCI-Navigation.png) · [Exceptions](03-system-design/wireframes/KAN-22-HCI-Exceptions.png) | [draw.io, ten pages](03-system-design/wireframes/KAN-22-HCI.drawio) |
| [KAN-20 · UML use cases and descriptions](03-system-design/use-cases/README.md) | [Staff roles and goals](03-system-design/use-cases/KAN-20-Use-Cases.png) | [draw.io](03-system-design/use-cases/KAN-20-Use-Cases.drawio) |
| [KAN-23 · Prescription lifecycle](03-system-design/lifecycle/README.md) | [Request states](03-system-design/lifecycle/KAN-23-Lifecycle-Request.png) · [Recovery](03-system-design/lifecycle/KAN-23-Lifecycle-Recovery.png) | [draw.io, two pages](03-system-design/lifecycle/KAN-23-Lifecycle.drawio) |
| [KAN-24 · UML domain classes](03-system-design/domain/README.md) | [People and access](03-system-design/domain/KAN-24-Domain-People.png) · [Supply rules](03-system-design/domain/KAN-24-Domain-Supply.png) | [draw.io, two pages](03-system-design/domain/KAN-24-Domain.drawio) |
| [KAN-25 · Deployment](03-system-design/deployment/README.md) | [Azure demo](03-system-design/deployment/KAN-25-Deployment-Azure.png) · [local development database](03-system-design/deployment/KAN-25-Deployment-Local.png) | [draw.io, two pages](03-system-design/deployment/KAN-25-Deployment.drawio) |
| [KAN-26 · CI/CD pipeline](03-system-design/pipeline/README.md) | [Integration](03-system-design/pipeline/KAN-26-Pipeline-Integration.png) · [Release](03-system-design/pipeline/KAN-26-Pipeline-Release.png) | [draw.io, two pages](03-system-design/pipeline/KAN-26-Pipeline.drawio) |
| [KAN-27 · UML components](03-system-design/components/README.md) | [Contracts](03-system-design/components/KAN-27-Components-Contracts.png) · [Persistence](03-system-design/components/KAN-27-Components-Persistence.png) | [draw.io, two pages](03-system-design/components/KAN-27-Components.drawio) |
| [KAN-30 · Data flows](03-system-design/data-flow/README.md) | [Counter](03-system-design/data-flow/KAN-30-Data-Flow-Counter.png) · [Reporting and inventory](03-system-design/data-flow/KAN-30-Data-Flow-Reporting.png) | [draw.io, two pages](03-system-design/data-flow/KAN-30-Data-Flow.drawio) |
| [KAN-31 · Confirmation sequence](03-system-design/sequences/confirmation/README.md) | [Success](03-system-design/sequences/confirmation/KAN-31-Confirmation-Success.png) · [Recovery](03-system-design/sequences/confirmation/KAN-31-Confirmation-Recovery.png) · [Contention](03-system-design/sequences/confirmation/KAN-31-Confirmation-Contention.png) · [Rollback](03-system-design/sequences/confirmation/KAN-31-Confirmation-Rollback.png) | [draw.io, four pages](03-system-design/sequences/confirmation/KAN-31-Confirmation.drawio) |
| [KAN-32 · Stock availability](03-system-design/sequences/availability/README.md) | [Batches](03-system-design/sequences/availability/KAN-32-Availability-Batches.png) · [Stores](03-system-design/sequences/availability/KAN-32-Availability-Stores.png) · [Exceptions](03-system-design/sequences/availability/KAN-32-Availability-Exceptions.png) | [draw.io, three pages](03-system-design/sequences/availability/KAN-32-Availability.drawio) |
| [KAN-33 · ID verification](03-system-design/sequences/verification/README.md) | [Prompt](03-system-design/sequences/verification/KAN-33-Verification-Prompt.png) · [Decision](03-system-design/sequences/verification/KAN-33-Verification-Decision.png) · [Revision](03-system-design/sequences/verification/KAN-33-Verification-Revision.png) | [draw.io, three pages](03-system-design/sequences/verification/KAN-33-Verification.drawio) |
| [KAN-34 · Low-stock warning](03-system-design/sequences/low-stock/README.md) | [Threshold](03-system-design/sequences/low-stock/KAN-34-Low-Stock-Threshold.png) · [Confirmation](03-system-design/sequences/low-stock/KAN-34-Low-Stock-Confirmation.png) · [Refresh](03-system-design/sequences/low-stock/KAN-34-Low-Stock-Refresh.png) | [draw.io, three pages](03-system-design/sequences/low-stock/KAN-34-Low-Stock.drawio) |
| [KAN-35 · Prescription reporting](03-system-design/sequences/reporting/README.md) | [Totals](03-system-design/sequences/reporting/KAN-35-Reporting-Totals.png) · [Filters](03-system-design/sequences/reporting/KAN-35-Reporting-Filters.png) · [Access](03-system-design/sequences/reporting/KAN-35-Reporting-Access.png) | [draw.io, three pages](03-system-design/sequences/reporting/KAN-35-Reporting.drawio) |
| [KAN-28 and KAN-29 · Customer verification and history](03-system-design/sequences/customer/README.md) | [Match](03-system-design/sequences/customer/KAN-28-KAN-29-Customer-Match.png) · [Reject](03-system-design/sequences/customer/KAN-28-KAN-29-Customer-Reject.png) · [History](03-system-design/sequences/customer/KAN-28-KAN-29-Customer-History.png) | [draw.io, three pages](03-system-design/sequences/customer/KAN-28-KAN-29-Customer.drawio) |

Download the raw draw.io file and open it in **File → Open From → Device**. The PNG previews need no editor.

## Project records

[API](https://github.com/EnterpriseSystems-2026/prescription-management-api) · [Frontend](https://github.com/EnterpriseSystems-2026/prescription-management-web) · [Database](https://github.com/EnterpriseSystems-2026/prescription-management-db) · [Playwright](https://github.com/EnterpriseSystems-2026/prescription-management-e2e) · [Wiki](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki) · [Contribution rules](https://github.com/EnterpriseSystems-2026/.github/blob/dev/CONTRIBUTING.md)

Earlier revisions remain in the [API documentation history](https://github.com/EnterpriseSystems-2026/prescription-management-api/tree/750232e2e63feb8dd093be7328464030ed9c6924/docs) and [organisation design history](https://github.com/EnterpriseSystems-2026/.github/tree/c3514851a6f217424c6039e0c7909ba3559aff5c). The source register identifies teaching materials kept in the local Lectures folder. Keep individual assessments and private records outside this public repository.
