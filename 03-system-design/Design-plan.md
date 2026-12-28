# System analysis and design plan

[KAN-85 · Independent development tools](../05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](../05-development-readiness/Foundation-audit.md)

**28 December 2026** · [Jira status and sprint forecast](../01-project-management/Refined-backlog.md) · 30 Done, 16 In Refinement, 1 In Review, 1 In Progress and 47 To Do. Sprint 1 is active and Sprint 2 is planned. Remaining work totals 29 points in Sprint 1 and 36 in Sprint 2.

[KAN-37 walkthrough](contracts/README.md) · [OpenAPI 3.1](contracts/openapi.yaml) · [Database conventions](contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](access/README.md)

The supplementary KAN-15 authority matrix and administrator wireframe extend the shared design without increasing the sprint estimates. [Decision record](Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

[Full design and development readiness review](Readiness-review.md) · [Original six-design review](Consistency-review.md) · [Story and acceptance coverage](Consistency-review.md#story-coverage)

**KAN-17** · [Review the system context diagram](system-context/README.md) · [Edit the draw.io source](system-context/KAN-17-System-Context.drawio)

**KAN-18** · [Review the paper process and assumptions](as-is/README.md) · [Editable BPMN](as-is/KAN-18-AS-IS.drawio) · [View PNG](as-is/KAN-18-AS-IS.png)

**KAN-16** · [Proposed supply and reporting processes](to-be/README.md) · [Editable two-page BPMN](to-be/KAN-16-TO-BE.drawio)

**KAN-19** · [Architecture and decision record](architecture/README.md) · [Editable architecture](architecture/KAN-19-System-Architecture.drawio) · [View PNG](architecture/KAN-19-System-Architecture.png)

**KAN-21** · [Logical model and reconciliation](erd/README.md) · [Data dictionary](erd/Data-dictionary.md) · [Editable ERD](erd/KAN-21-ERD.drawio)

**KAN-22** · [Staff wireframes and walkthrough](wireframes/README.md) · [Editable screens](wireframes/KAN-22-HCI.drawio) · [Navigation map](wireframes/KAN-22-HCI-Navigation.png)

**KAN-20** · [Use case descriptions and story mapping](use-cases/README.md) · [Editable UML](use-cases/KAN-20-Use-Cases.drawio) · [View PNG](use-cases/KAN-20-Use-Cases.png)

**KAN-23** · [State transitions and walkthroughs](lifecycle/README.md) · [Editable UML](lifecycle/KAN-23-Lifecycle.drawio) · [Request states](lifecycle/KAN-23-Lifecycle-Request.png) · [Reply recovery](lifecycle/KAN-23-Lifecycle-Recovery.png)

**KAN-24** · [Class responsibilities and ERD comparison](domain/README.md) · [Editable UML](domain/KAN-24-Domain.drawio) · [People and access](domain/KAN-24-Domain-People.png) · [Supply rules](domain/KAN-24-Domain-Supply.png)

**KAN-25** · [Deployment, quota checks and ownership](deployment/README.md) · [Editable draw.io](deployment/KAN-25-Deployment.drawio) · [Azure](deployment/KAN-25-Deployment-Azure.png) · [Local](deployment/KAN-25-Deployment-Local.png)

**KAN-26** · [Pipeline checks, approval and recovery](pipeline/README.md) · [Editable draw.io](pipeline/KAN-26-Pipeline.drawio) · [Integration](pipeline/KAN-26-Pipeline-Integration.png) · [Release](pipeline/KAN-26-Pipeline-Release.png)

**KAN-27** · [Component contracts and recovery boundary](components/README.md) · [Editable UML](components/KAN-27-Components.drawio) · [Contracts](components/KAN-27-Components-Contracts.png) · [Persistence](components/KAN-27-Components-Persistence.png)

**KAN-30** · [Data flows and permissions](data-flow/README.md) · [Editable DFD](data-flow/KAN-30-Data-Flow.drawio) · [Counter](data-flow/KAN-30-Data-Flow-Counter.png) · [Reporting and inventory](data-flow/KAN-30-Data-Flow-Reporting.png)

**KAN-31** · [Confirmation sequences and KAN-8 acceptance checks](sequences/confirmation/README.md) · [Editable UML, four pages](sequences/confirmation/KAN-31-Confirmation.drawio)

**KAN-32** · [Stock availability and KAN-6 acceptance checks](sequences/availability/README.md) · [Editable UML, three pages](sequences/availability/KAN-32-Availability.drawio)

**KAN-33** · [ID verification and KAN-7 acceptance checks](sequences/verification/README.md) · [Editable UML, three pages](sequences/verification/KAN-33-Verification.drawio)

**KAN-34** · [Low-stock warning and KAN-9 acceptance checks](sequences/low-stock/README.md) · [Editable UML, three pages](sequences/low-stock/KAN-34-Low-Stock.drawio)

**KAN-35 · Prescription reporting** · [Walkthrough and acceptance checks](sequences/reporting/README.md) · [Editable UML, three pages](sequences/reporting/KAN-35-Reporting.drawio)

**KAN-28 and KAN-29 · Customer verification and history** · [Walkthrough and acceptance checks](sequences/customer/README.md) · [Editable UML, three pages](sequences/customer/KAN-28-KAN-29-Customer.drawio)

**Design backlog.** [KAN-15 · System Analysis and Design](https://enterprisesystems-2026.atlassian.net/browse/KAN-15) coordinates the shared models. Drafts now cover all 13 shared tasks and seven story-specific sequences. Review the drafts against the current brief before accepting them. The estimates below preserve the original forecast. Re-estimate remaining review and implementation work at planning.

### Sequence review across the seven stories

The seven stories share six editable sources and 19 pages. KAN-28 and KAN-29 share the customer lookup. Each subtask remains included in its parent estimate.

| Handoff | Expected result for review |
| --- | --- |
| [Customer match](sequences/customer/README.md) to [product verification](sequences/verification/README.md) | Match C001 before opening a draft. A customer match alone cannot approve a flagged medicine. |
| [Availability](sequences/availability/README.md) to [confirmation](sequences/confirmation/README.md) | Looking up ten usable units reserves nothing. Recheck under lock before committing one unit. |
| Confirmation to [warning](sequences/low-stock/README.md) and history | P101 leaves nine usable at A and 24 at B. Recovering P101 adds no second deduction or history line. |
| Completion to [reporting](sequences/reporting/README.md) | Count each receipt once and limit the result to authorised stores. Reset to the independent P01–P04 examples before reconciling report totals. |

This walkthrough checks consistency between drafts. Team acceptance and implementation tests remain open.

## Design work by sprint

The [Scrum plan and Gantt chart](../01-project-management/Scrum-and-release-plan.md) retain the original allocation below for traceability. All 13 estimated tasks and seven embedded sequences are Done. KAN-86, KAN-87 and KAN-89 completed seven of the 16 Sprint 1 foundation points. The 14 design points closed before Sprint 1. Core and stretch are historical priorities.

| Sprint | Task | Deliverable | Scope | Points | Suggested lead |
| --- | --- | --- | --- | ---: | --- |
| 1 | [KAN-16](https://enterprisesystems-2026.atlassian.net/browse/KAN-16) | TO-BE BPMN model | Core | 1 | Project lead |
| 1 | [KAN-17](https://enterprisesystems-2026.atlassian.net/browse/KAN-17) | System context diagram | Stretch | 1 | Project lead |
| 1 | [KAN-18](https://enterprisesystems-2026.atlassian.net/browse/KAN-18) | AS-IS BPMN model | Core | 1 | Project lead |
| 1 | [KAN-19](https://enterprisesystems-2026.atlassian.net/browse/KAN-19) | High-level architecture diagram | Stretch | 1 | Backend lead |
| 1 | [KAN-21](https://enterprisesystems-2026.atlassian.net/browse/KAN-21) | Entity relationship diagram and data dictionary | Core | 1 | Backend lead |
| 1 | [KAN-22](https://enterprisesystems-2026.atlassian.net/browse/KAN-22) | HCI wireframes and navigation flow | Core | 1 | Frontend lead |
| 2 | [KAN-20](https://enterprisesystems-2026.atlassian.net/browse/KAN-20) | UML use case diagram and descriptions | Stretch | 1 | Project lead |
| 2 | [KAN-23](https://enterprisesystems-2026.atlassian.net/browse/KAN-23) | Prescription lifecycle state machine | Core | 2 | Backend lead |
| 2 | [KAN-24](https://enterprisesystems-2026.atlassian.net/browse/KAN-24) | UML domain class diagram | Stretch | 1 | Backend lead |
| 2 | [KAN-25](https://enterprisesystems-2026.atlassian.net/browse/KAN-25) | Azure deployment diagram | Stretch | 1 | Frontend lead |
| 2 | [KAN-26](https://enterprisesystems-2026.atlassian.net/browse/KAN-26) | CI/CD pipeline diagram | Stretch | 1 | Frontend lead |
| 2 | [KAN-27](https://enterprisesystems-2026.atlassian.net/browse/KAN-27) | Component diagram | Stretch | 1 | Backend lead |
| 2 | [KAN-30](https://enterprisesystems-2026.atlassian.net/browse/KAN-30) | Data flow diagram | Stretch | 1 | Project lead |

**Sprint 1 allocation.** Six points closed before the sprint across process, scope, architecture, data and interface design.

**Sprint 2 allocation.** Eight points closed before the sprint across the lifecycle and six supporting views.

The project owner waived peer walkthroughs for the published package. Estimate later redesign separately and retain the original design as evidence.

## How to decide where a ticket belongs

- **One story needs the work.** Create a Subtask under that Story. For example, [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) remains under Fulfilment and owns its confirmation sequence diagram. Include that effort in the story estimate when refining. Do not add the same points again.
- **Several stories need one artefact.** Create one Task under KAN-15 and list the stories it covers. The ERD is shared across customer records, stock, fulfilment and reporting. Maintain one model and review it incrementally.
- **An existing story needs a shared model.** Use the epic's “relates to” links and the mapping below. A link is not a blocker. Use a blocking relationship only when progress actually depends on an unresolved decision.
- **A future change affects an existing diagram.** Update its source as part of the story. Create another task only for a distinct deliverable or independently planned revision.

Jira places Tasks and Stories at the same level in its [default hierarchy](https://support.atlassian.com/jira-cloud-administration/docs/configure-the-issue-type-hierarchy). A story has one parent epic. Keep customer outcomes in their existing epics so design work does not replace the product backlog.

## Scope and priority

The earlier Assignment.docx images 12, 13 and 18 identify BPMN, an ERD and HCI wireframes. Producing separate current and future BPMN views is a team recommendation. COMP70047.pdf pages 2–3 support retaining models, phased feedback and a reproducible handover. The November 2026 assessment sheet confirms dates and weights. It does not confirm a mandatory diagram count.

### First priority · Earlier brief

| Jira | Planned view | Stories | Review question or scope |
| --- | --- | --- | --- |
| [KAN-18](https://enterprisesystems-2026.atlassian.net/browse/KAN-18) | AS-IS BPMN model | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Show the current paper process, participants, handoffs and exceptions. Label inferred steps and record the questions needed to validate them. |
| [KAN-16](https://enterprisesystems-2026.atlassian.net/browse/KAN-16) | TO-BE BPMN model | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Cover successful supply, refusal, cancellation and shortage. Check gateway labels, lane ownership and all end events. Keep reporting independently triggered. |
| [KAN-21](https://enterprisesystems-2026.atlassian.net/browse/KAN-21) | Entity relationship diagram and data dictionary | [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5), [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Show identifiers, cardinalities, required fields and integrity rules. Validate the existing-prescription versus new-request assumption and reconcile multi-batch supply. |
| [KAN-22](https://enterprisesystems-2026.atlassian.net/browse/KAN-22) | HCI wireframes and navigation flow | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4), [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5), [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6), [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Cover lookup, customer details, verification, inventory, confirmation, warnings and reports. Include error, empty, permission and recovery states. Walk through the flow with a teammate. |

### Recommended shared views

| Jira | Planned view | Stories | Review question or scope |
| --- | --- | --- | --- |
| [KAN-17](https://enterprisesystems-2026.atlassian.net/browse/KAN-17) | System context diagram | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Identify the system boundary, external participants and information exchanged. Distinguish confirmed interactions from assumptions. |
| [KAN-20](https://enterprisesystems-2026.atlassian.net/browse/KAN-20) | UML use case diagram and descriptions | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4), [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5), [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6), [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Identify actors and their permitted goals. Include preconditions, main paths, alternatives and outcomes. Map all seven stories to use cases. |
| [KAN-19](https://enterprisesystems-2026.atlassian.net/browse/KAN-19) | High-level architecture diagram | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Identify responsibilities, interfaces and trust boundaries. Explain one architectural alternative and record any outstanding technology approvals. |
| [KAN-24](https://enterprisesystems-2026.atlassian.net/browse/KAN-24) | UML domain class diagram | [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5), [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Show domain responsibilities, associations, multiplicities and business invariants. Explain where the domain model differs from the ERD. |
| [KAN-23](https://enterprisesystems-2026.atlassian.net/browse/KAN-23) | Prescription lifecycle state machine | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7), [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Identify permitted transitions, guards, failure paths and terminal states. Check verification changes and repeated confirmation against the sequence diagrams. |
| [KAN-25](https://enterprisesystems-2026.atlassian.net/browse/KAN-25) | Azure deployment diagram | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Map intended environments, runtime boundaries, network access and configuration ownership. Record the local development database, student quota assumptions and unverified dependencies. No provisioning. |

### Conditional views

Review these only if they answer a question the other models leave open. Record any decision to omit them. The separate data flow view is optional.

| Jira | Planned view | Stories | Review question or scope |
| --- | --- | --- | --- |
| [KAN-27](https://enterprisesystems-2026.atlassian.net/browse/KAN-27) | Component diagram | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Add only if component interfaces or dependency direction are unclear in the architecture view. Record the specific question answered or agree to omit. |
| [KAN-26](https://enterprisesystems-2026.atlassian.net/browse/KAN-26) | CI/CD pipeline diagram | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Describe proposed checks, release approval, environment promotion and recovery. Distinguish planned automation from operational workflows. Do not implement a pipeline. |
| [KAN-30](https://enterprisesystems-2026.atlassian.net/browse/KAN-30) | Data flow diagram | [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5), [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Use only if the team needs a separate view of sensitive information flows. Identify data stores, permissions and boundaries, or record why the context diagram suffices. |

### Story-level interactions

Sprint 1 includes KAN-28, KAN-29, KAN-32 and KAN-33 through their parent stories. Sprint 2 includes KAN-31, KAN-34 and KAN-35. Each ticket below is a Subtask of the story in the third column. Start with the most consequential interaction, confirmation and retry. Keep routine interactions concise. A single reviewed source may cover multiple interactions if each ticket points to its own section.

| Jira | Planned view | Stories | Review question or scope |
| --- | --- | --- | --- |
| [KAN-28](https://enterprisesystems-2026.atlassian.net/browse/KAN-28) | Sequence diagram · Verify a registered customer | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) | Show a matching customer, unknown ID and failed verification. Check that prior details clear and ineligible requests cannot proceed. |
| [KAN-29](https://enterprisesystems-2026.atlassian.net/browse/KAN-29) | Sequence diagram · Review the customer record | [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) | Show authorised lookup and a denied request. Distinguish same-name customers and unknown history from a confirmed empty record. |
| [KAN-32](https://enterprisesystems-2026.atlassian.net/browse/KAN-32) | Sequence diagram · Inspect store and batch stock | [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) | Show store selection, batch availability and expiry handling. Cover unauthorised access and zero usable units. |
| [KAN-33](https://enterprisesystems-2026.atlassian.net/browse/KAN-33) | Sequence diagram · Record a required ID check | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) | Compare flagged and unflagged items, failed evidence and revalidation when details change. |
| [KAN-31](https://enterprisesystems-2026.atlassian.net/browse/KAN-31) | Sequence diagram · Confirm supply exactly once | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | Show a successful commit, retry after a lost response, competing requests for the final unit and rollback after a failed write. Use separate frames where needed. |
| [KAN-34](https://enterprisesystems-2026.atlassian.net/browse/KAN-34) | Sequence diagram · Display a stock warning | [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) | Trace a balance changing from ten to nine and a second unaffected store. Include a lookup where no warning is needed. |
| [KAN-35](https://enterprisesystems-2026.atlassian.net/browse/KAN-35) | Sequence diagram · Investigate prescriptions | [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | Trace combined filters and store authorisation. Include an empty result, an invalid date range and reconciliation by unique reference. |

## Refinement and capacity

1. **Before starting a sprint**, review the current brief, technology constraints and open business rules. Agree whether prescriptions precede fulfilment. Identify who can view each type of record. Decide which models need separate submissions.
2. **At Sprint 1 planning**, consider the context, BPMN, early ERD and wireframes needed by KAN-4 to KAN-7. The project lead can coordinate business process review, the frontend developer can lead wireframes and the backend developer can lead data and interaction reviews. Confirm ownership with the team.
3. **At Sprint 2 planning**, refine the models for KAN-8 to KAN-10, especially failure recovery, stock reconciliation and reports. Compare deployment options only after hosting constraints are clear.
4. **Capacity check.** The [refined backlog](../01-project-management/Refined-backlog.md) records 29 remaining points in Sprint 1 and 36 in Sprint 2 including technical preparation. Reforecast if the remaining work exceeds capacity.
5. **At each review**, retain the editable source, a legible export, relevant requirement and Jira IDs, reviewer comments and the response to feedback. Link the actual GitHub revision. Accepted documentation uses Done without a production deployment.

[Business requirements](../02-system-analysis/Business-Requirements-and-User-Stories.md) · [Scrum and Gantt plan](../01-project-management/Scrum-and-release-plan.md) · [Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog)
