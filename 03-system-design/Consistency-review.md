# Six-design consistency review

**Historical baseline.** See the [full review](Readiness-review.md) for the later diagrams, corrections and development decisions. The acceptance matrix below remains the detailed index of US01–US07.

**KAN-15 · COMP70047 · Design evidence for review**

Scope covers the six shared drafts on [the original documentation revision](https://github.com/EnterpriseSystems-2026/prescription-management-docs/tree/d8e3022c3358751cf7fb0944175b2e6692be3580/03-system-design) and the corrections in this review. All seven Jira stories and six design tasks were To Do when checked. This review records design decisions, not peer acceptance or working software.

**Finding.** The drafts describe one coherent staff-assisted journey if the team accepts a completed store request as one reportable prescription. The highest-impact unresolved question is whether the store must also honour an existing prescription, including authorised quantities and repeats. Confirm that before approving the logical model. The six drafts alone cannot demonstrate a working enterprise application.

## Evidence and scope

| Material in the local Lectures folder | What it supports | Limit |
| --- | --- | --- |
| COMP70047.pdf pp. 2–3 and the November 2026 SAIS p. 1 | Group project, individual report and the learning outcomes for understanding, practical delivery and reflection | The schedule establishes the two assessments. It does not settle the case or technology stack. |
| Assignment.docx images 5, 7–8, 12–18 | Paper pharmacy case, R01–R06, BPMN, ERD, HCI mock-ups, Scrum records and handover material | These copies include older semester extracts. Confirm the current rubric and mandatory technologies. The visible marking rows are incomplete. |
| bizagi-Model.docx images 3, 6–10, 12–13 | Pools, roles, events, sequence and message flows, labelled exclusive decisions and terminating paths | The lecture explains notation. It does not establish the actual sequence used at a store. |
| Prject Managemnt Lecture.docx images 4–8, 11–16 and Project Managment.docx images 3, 5–9 | Separate deliverables from activities, identify dependencies, trade scope against time and cost, and use stakeholder feedback | Story points do not establish team capacity. No velocity, earned value or saving has been measured. |

The [assignment guide](../01-project-management/COMP70047-Assignment-Guide.md) records source details. The older extracts request BPMN, an ERD and wireframes. The team selected the context and architecture views to explain boundaries and trade-offs. Treat them as supporting evidence. The [design plan](Design-plan.md) separates core and stretch tasks.

## Changes across the six drafts

| Draft | Finding and decision | Residual question |
| --- | --- | --- |
| [KAN-17 · Context](system-context/README.md) | The exchange labels omitted quantity and report store scope. Added both, clarified the receipt and broadened the customer outcome to include stopped attempts. | Is the customer always assisted, and where does the prescription originate? |
| [KAN-18 · AS-IS](as-is/README.md) | The two paper entries can diverge. Retained the four paths and clarified how to check the handoff hypothesis. A new paper correction route would invent evidence. | Who updates the card and how is an abandoned handover corrected? |
| [KAN-16 · TO-BE](to-be/README.md) | Item selection was grouped with lookup. Moved selection after matching and added validation, usable stock and an early warning before the ID decision. Confirmation still rechecks availability. | Confirm the product evidence policy and who may correct a saved transaction. |
| [KAN-19 · Architecture](architecture/README.md) | Linked the three trust boundaries to observable failures. Require store authorisation on recovery and before reporting totals. | Agree identity verification, provider compatibility and hosting constraints. |
| [KAN-21 · ERD](erd/README.md) | Separated a refused attempt from a receipt. Specified which record drives report inclusion, revision checks and how to detect inconsistent balances. | Confirm repeat and partial supply, stock expiry on the business date and audit depth. |
| [KAN-22 · Wireframes](wireframes/README.md) | Added the report store selector, routed failed ID to the refusal example and removed the receipt shortcut into an inventory role. The receipt no longer implies a recorded handover status. | Check actual comprehension with a teammate and test keyboard and screen-reader behaviour later. |

## Story coverage

All 24 Jira acceptance statements matched the [requirements baseline](../02-system-analysis/Business-Requirements-and-User-Stories.md#5-user-stories-and-acceptance-criteria) at review. Each numbered check below corresponds to its story's AC number. P1–P8 refer to the [process steps](../02-system-analysis/Business-Requirements-and-User-Stories.md#4-process-and-business-rules). Screen numbers refer to [KAN-22](wireframes/README.md). These are expected results for the [testing strategy](../04-testing/Testing-Strategy.md).

| Story and case rule | Journey and data | Checks to demonstrate |
| --- | --- | --- |
| [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) · US01 · R01 | Counter, P1–P2, screens 01–02 and 09. Customer, Assignment, Request. | **1** Matching active C001 starts at the assigned store. **2** Unknown ID clears prior details. **3** Direct submission after inactivity or mismatch changes no stock, history or completion. |
| [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · US02 · R02 | Authorised lookup, screens 02 and 05. Customer, PriorMedication, Allergy, Condition and completed lines. | **1** Same-name selection returns only C001 and the two earlier medicines. **2** Age changes from 26 to 27 on 15 January 2027. **3** Unknown differs from reviewed empty. **4** One completion adds one history line, refusal adds none. |
| [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) · US03 · R03 | Inventory, screens 06 and 09. Store, Medicine, StockBatch. | **1** A shows all three batches, 15 physical and 10 usable. **2** B shows 24 without A rows, and an A-only user is denied. **3** All expired means zero usable, distinct from a missing item or unavailable service. |
| [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) · US04 · R05 | Counter, P3–P5, screens 03–04 and 09. Medicine, Request revision and Verification. | **1** M101 waits for a decision and M102 skips it. **2** Missing decision blocks confirmation. Failed or unavailable evidence records actor, request, time and outcome without deduction. **3** A changed customer or flagged item invalidates approval even through direct submission. |
| [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) · US05 · R01/R03 | P6–P8, screens 03–05, 08 and 09. Completion, RequestItem, StockMovement and StockBatch. | **1** One receipt leaves A at nine and B at 24. **2** Invalid quantities, product or shortage give a specific correction and no partial result. **3** Retry returns the original receipt once. **4** Two requests for one unit yield one success. **5** A forced write failure leaves no committed effects. |
| [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) · US06 · R06 | P3 and P8, screens 03, 05 and 06. Eligible batch total per store and medicine. | **1** Warn at 0 and 9, not at 10 or 11. **2** A changes from 10 to 9 immediately. B inherits no warning. **3** Clear the warning at 10 and use text with store, product and remaining units. |
| [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) · US07 · R04 | Separate manager process, screens 07 and 09. Assignment, Completion and matching lines. | **1** Compare all six filter cases below. **2** Distinguish a valid empty result from reversed dates and clear stale rows. **3** Deny B rows and counts to A-only staff. Display filters, completion time, reference, store, customer, product and units without clinical details. |

## Evaluate the design

**One request, several measures.** The [inventory example](erd/README.md) starts with 15 physical units at A. Five have expired. One eligible unit supplied from A1 leaves 14 physical and nine usable. The counter sees a warning and a receipt. Reset before the five-unit example. Four units from A1 and one from A2 leave five usable, two movements and one receipt. Summing the line once per joined movement would report ten units. Count distinct receipts and sum each matching line once.

**Independent report fixture.** P101 on the receipt screen belongs to the inventory walkthrough. Do not append it to the reporting fixture. P04 is refused. Local midnight on the 16th falls outside the 15th.

| Filter | Receipt references | Count | Units |
| --- | --- | ---: | ---: |
| All permitted stores | P01, P02, P03 | 3 | 6 |
| 15 January | P01, P02 | 2 | 3 |
| C001 | P01, P03 | 2 | 4 |
| M102 | P02, P03 | 2 | 5 |
| 15 January, C001, M101 | P01 | 1 | 1 |
| 15 January, C001, M102 | None | 0 | 0 |

**Why separate the API?** A single application reduces deployments and failure points. The proposed API gives the two technical leads a shared interface and one place to reject unauthorised requests. The trade-off is an extra call whose outcome can be lost. A unique request key handles duplicate retries, while competing requests need transaction isolation. Neither control establishes whether a person actually received medicine.

## Evidence still needed at Level 7

The Jira descriptions still link to the earlier API copy of the requirements. Use the [central requirements document](../02-system-analysis/Business-Requirements-and-User-Stories.md) for design reviews. Refresh the Jira references when coordinating the next backlog update.

| Outcome or risk | Next evidence and suggested owner | Decision criterion |
| --- | --- | --- |
| LO1 · Analyse and justify | Project lead validates the paper baseline and records a source, date, answer and design impact. Compare the same fictional request before and after. | Record manual entries, mismatches and recovery actions. Claim improvement only from observed differences. |
| LO2 · Manage and deliver | Frontend lead conducts the [screen walkthrough](wireframes/README.md#teammate-walkthrough-pending). Backend lead later collects access, rollback, retry and last-unit evidence on disposable data. | Record task failures and revisions. Demonstrate the seven stories, including denial paths. Reconcile the receipt, report and stock records. |
| LO2 · Quality and reproducibility | Team later checks N01–N06, including keyboard completion, accessible warnings, 20 warmed lookups against 1,000 fictional records and a clean setup by another member. | Record actual results and environment. Compare latency with the proposed 19 of 20 within two seconds. Link commits and failures to Jira. |
| LO3 · Individual reflection | Each member keeps their own decision, feedback, change and learning evidence privately. | Each claim should be supported by personal contribution and an observable result. |

**Planning constraint.** Each proposed sprint has 23 points, not a measured velocity. The second carries nine points of stretch design. Protect the core lifecycle and acceptance evidence before extra diagrams. If capacity is tight, defer stretch work through refinement. Keep sequence work within the parent story estimates.

**Before implementation.** The project lead should confirm the current brief, prescribed stack and whether seeded records suffice for maintenance. The backend lead should validate the prescription model, audit and correction rules. The frontend lead should confirm role views and collect walkthrough feedback. Check the [open questions](../02-system-analysis/Pre-Design-Review.md) before treating these drafts as accepted. No sprint, deployment or peer approval is recorded by this review.
