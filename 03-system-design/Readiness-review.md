# COMP70047 · Design consistency and development readiness

The [refined backlog](../01-project-management/Refined-backlog.md) supersedes historical estimates and acceptance counts. It covers ten stories and 39 criteria.

[KAN-38 preparation guides](../05-development-readiness/README.md) cover the environment, coding standards, test profiles and Ready and Done decisions. A proposed setup is not evidence of a working environment.

[KAN-37 walkthrough](contracts/README.md) · [OpenAPI 3.1](contracts/openapi.yaml) · [Database conventions](contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](access/README.md)

Use the agreed boundaries below for refinement. Course approval remains open. [Decision record](Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Decision for KAN-15** · Ready for a team walkthrough. The team adopted the completed-request model and four roles. Confirm the current brief and platform with the lecturer before committing. Deployment, implementation and peer validation remain outstanding.

The review covers [the baseline before corrections](https://github.com/EnterpriseSystems-2026/prescription-management-docs/tree/ea817fe748f378c765aa70ea2938d014793553f5) and the accompanying revisions. At the original review, seven Jira stories matched the [24 acceptance statements](Consistency-review.md#story-coverage) in the requirements. All seven stories, 13 shared design tasks and seven sequence subtasks were To Do at review. The baseline has 19 editable sources and 49 pages because KAN-28 and KAN-29 share one file. The KAN-15 supplement adds two pages, giving 20 sources and 51 pages. KAN-36 adds three sources and twelve pages for a total of 23 sources and 63 pages. File counts demonstrate coverage only.

## Course evidence and limits

| Evidence | How it informs this review | What the team must still demonstrate |
| --- | --- | --- |
| COMP70047 descriptor and November 2026 assessment sheet, summarised in the [assignment guide](../01-project-management/COMP70047-Assignment-Guide.md) | Group mini project and individual report each carry 50%, with 2,000 and 1,500 words respectively. Both are due 10 February 2027. | Check the current marking grid, word-count boundaries, templates and submission instructions. Keep personal assessment and reflection records private. |
| Assignment.docx images 7–8, 12–13 and 15–18 | The working brief asks for a pharmacy prototype, Scrum records, project plan, BPMN, ERD, wireframes, finished code and models. | The older pages specify MySQL 9.2, PHP/HTML and Abyss localhost. The proposed MySQL 8.4, .NET and Azure stack needs explicit confirmation. A local .NET demo alone would not demonstrate compliance with an Abyss requirement. |
| bizagi-Model.docx images 3, 6–10 and 12–13 | Compare labelled gateway choices, lane responsibility, start and end events and messages across pools. | Validate who actually makes the paper entries. A plausible process model cannot establish observed practice. |
| Prject Managemnt Lecture.docx images 4–8, 11, 14 and 16 and Project Managment.docx images 3–9 | Structure work around deliverables, owners, dependencies and acceptance evidence. Protect core quality if the time or cost constraint tightens. | Reforecast after review. The original 23 points per sprint are estimates, with no measured velocity. |

## Story trace

Each row connects a staff goal to a decision and a result that could disprove the design. Use the [full AC matrix](Consistency-review.md#story-coverage) for individual criteria, [KAN-20](use-cases/README.md) for actors and [KAN-22](wireframes/README.md) for screens. The checks below have not run against software.

| Story and case rule | Sequence and screen | Decision and failure check |
| --- | --- | --- |
| US01 · KAN-4 · R01 | [KAN-28](sequences/customer/README.md) · 01–02 | Reject a same-name mismatch. Start a second search while the first response is outstanding. A late response must not restore the previous person. |
| US02 · KAN-5 · R02 | [KAN-29](sequences/customer/README.md) · 02, 05 | Select C001 by ID. Distinguish missing history, reviewed empty history and a denied read. Only completed lines extend history. |
| US03 · KAN-6 · R03 | [KAN-32](sequences/availability/README.md) · 06, 09 | A0 is expired. The 15 physical units at A include only ten usable. Switch to B and reject stale A rows. Zero, no item and lookup failure differ. |
| US04 · KAN-7 · R05 | [KAN-33](sequences/verification/README.md) · 03–04, 09 | An unanswered prompt stays pending. A reported mismatch or unavailable evidence ends in refusal. Revoke a pass by editing the line. |
| US05 · KAN-8 · R01/R03 | [KAN-31](sequences/confirmation/README.md) · 04–05, 08–09 | Commit once. Test a duplicate request, a separate competing request and a failed write independently. Reconcile the frozen receipt after a later sale. |
| US06 · KAN-9 · R06 | [KAN-34](sequences/low-stock/README.md) · 03, 05–06 | Ten has no warning. Nine and zero require a visible text alert. Another store cannot inherit A’s warning. Nine can still satisfy a request for one. |
| US07 · KAN-10 · R04 | [KAN-35](sequences/reporting/README.md) · 07, 09 | Reconcile six filter cases by receipt and matching line quantity. Restrict rows before counting. A denied query must never reveal even a store total. |

## Cross-model review

| Shared views | Finding and treatment | Remaining evidence |
| --- | --- | --- |
| [KAN-17 context](system-context/README.md), [KAN-18 paper](as-is/README.md), [KAN-16 proposed](to-be/README.md) | Keep the customer outside the software. Staff relay the result. Clarified valid input, explicit unavailability and known failure in the supply BPMN. A pending decision is not a refusal. | Walk through one failed match, refusal, cancellation and completed handover with the team. Verify the two paper entries against a stakeholder account. |
| [KAN-19 architecture](architecture/README.md), [KAN-27 components](components/README.md), [KAN-30 flows](data-flow/README.md) | One API controls data access. The reporting process reads permitted supply lines without the clinical profile. Inventory receives no customer ID. An authorised receipt read has no stock write operation. | Check permission loss between selection and retrieval. A component boundary alone cannot guarantee enforcement. |
| [KAN-20 use cases](use-cases/README.md), [KAN-22 HCI](wireframes/README.md), [KAN-23 lifecycle](lifecycle/README.md) | All seven cases have an interaction trace. A timeout changes the screen, while the saved request may already be Completed. An edit invalidates the earlier pass. A confirmed failed save leaves Ready unchanged. | Check that a staff member can explain what to do on screen 08 without prompting. Record the answer and revise if needed. |
| [KAN-21 data](erd/README.md), [KAN-24 domain](domain/README.md) | The 14 records and 17 associations align. StockPolicy chooses batches. SupplyConfirmation coordinates the atomic update. Added a line-level receipt balance without another entity. | Verify persistence, locking and rollback on a disposable database. |
| [KAN-25 hosting](deployment/README.md), [KAN-26 delivery](pipeline/README.md) | Separate the source revision, tested package, deployed target and post-deployment result. The local option keeps the same transaction boundary. | Verify actual runtimes, access, student allowances and restoration before relying on Azure. No deployment is implied. |

## Receipt recovery

**Observed design gap.** Screen 05 promises the original before and after totals. The previous model retained current batch quantities and the amount deducted, but no original usable total. After another sale or expiry, a fresh stock query cannot recover what the first receipt showed.

**Proposed correction.** In the confirmation transaction, save [RequestItem.usable_after](erd/Data-dictionary.md#requestitem) using the same locked eligible stock and store date used for allocation. Leave it absent on all uncompleted lines. Because each medicine appears once per request, the original before value equals this snapshot plus the supplied units. Storing both would introduce an avoidable consistency check. Replaying an inventory ledger would require a complete history of deliveries, adjustments and expiry decisions that the current prototype does not collect.

| Event at A | Current usable M101 | What P101 must show |
| --- | ---: | --- |
| Opening inventory | 10 | No receipt |
| R101 supplies one | 9 | 10 before, 9 after |
| Another request supplies one | 8 | Still 10 before, 9 after |
| Authorised recovery of R101 | 8 | Same P101 and timestamp. No new movement. |
| Later attempt rolls back | 8 | P101 unchanged. Failed attempt has no committed snapshot. |

An original warning describes the confirmation instant. A fresh inventory result describes the present. This design assumes the threshold remains ten. If thresholds become configurable, retain the applicable policy version or original warning decision. A receipt alone cannot prove physical handover.

## Development decisions

| Priority and lead | Proposed working rule | Evidence or change required |
| --- | --- | --- |
| Before stack commitment · project lead | Keep the current technology choices provisional. | Obtain cohort-specific guidance on the case, technology, modelling format, hosted demonstration and submission. If an older platform is mandatory, revise deployment, build and handover plans. |
| Before schema commitment · backend lead | One completed request counts once. No repeats or partial supply. | Reconcile a split batch and a retry. Confirm whether seeded inventory is sufficient. |
| Before personal data screens · project and frontend leads | Only a matched Counter encounter permits shared history. | Test a store change and a revoked grant. Confirm no profile is visible to Inventory, Manager or System Administrator. |
| Before confirmation · backend and frontend leads | Use request ID plus expected revision. Derive actor from the session. An amended line invalidates old checks. | Review the KAN-36 session proposal and apply inclusive expiry and agree acceptable DOB evidence and who handles interrupted handover. If a new rule requires evidence while Ready, block and start a fresh matched attempt only after cancellation is safe. |
| Before release · whole team | Rehearse locally with separate fictional datasets. | Confirm the assessed target. Retain a clean setup record, release versions, actual tests and recovery evidence. Escalate unresolved outcomes in their original environment. |

## Evaluate the design at MSc level

**LO1 · Compare alternatives.** A lookup-only availability check can become stale. An early reservation could protect the final unit but introduces hold expiry, cancellation and abandoned-request recovery. The proposal rechecks locked stock at commit. Two counters can both see one unit, so one customer may experience a late refusal. This is a trade-off to measure.

**LO2 · Test the claim.** Use the [planned evaluation](../04-testing/Testing-Strategy.md#evidence-record). Compare observer-recorded paper handoffs and corrections with the same synthetic digital journey. Record completion errors, unclear recovery actions, time and assistance. Mark a simulated baseline as simulated. Three teammates cannot establish general usability or clinical safety.

**LO3 · Reflect individually.** Each member should retain a dated decision, their own contribution, a reviewer’s actual observation, what changed and what evidence challenged their original assumption. Keep individual reflections and peer forms out of this public repository.

**Next meeting.** Check lecturer approval, walk through the counter and manager paths, then revisit [sprint dependencies](../01-project-management/Scrum-and-release-plan.md#acceptance-dependencies). Record who decided what, the evidence, affected Jira keys and revision. Treat unresolved decisions as open. At the original review, no sprint or implementation had started. See the [current backlog](../01-project-management/Refined-backlog.md) for live planning context.
