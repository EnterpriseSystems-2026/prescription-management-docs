# KAN-20 · Staff use cases

UC01–UC07 describe store goals. System Administrator may review limited reports across stores and administer accounts separately. This role has no inherited Counter rights. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-20) · [Editable draw.io file](KAN-20-Use-Cases.drawio) · [Full-size diagram](KAN-20-Use-Cases.png)

![Counter staff verify customers, review history, check ID and confirm supplies. Inventory staff inspect stock. Managers investigate prescriptions. Low stock can trigger a warning during inspection or confirmation.](KAN-20-Use-Cases.png)

## Scope and notation

The boundary covers the staff-facing Prescription Management System. The customer participates through counter staff in [KAN-17](../system-context/README.md). No customer portal is assumed. A staff member may have several assignments, but each action requires an active role at the selected store. The API must check access before returning a record, receipt, report row or count.

Solid lines show direct participation. The two dashed **«extend»** arrows point from UC06 to the goals where a warning can appear. Each base goal can finish without a warning. A required ID decision is a prerequisite for confirming a flagged item. Staff can record a refusal without ever reaching confirmation. The [TO-BE BPMN](../to-be/README.md) shows the order of activities.

## Story mapping

Each story has one primary use case. Follow the acceptance links for the original scenarios. Screen numbers refer to the [wireframes](../wireframes/README.md).

| Goal | Jira | Requirement | Acceptance criteria | Screens |
| --- | --- | --- | --- | --- |
| [UC01 · Verify customer](#uc01) | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) | R01 | [US01 AC1–3](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us01--verify-a-registered-customer) | 01, 02, 09 |
| [UC02 · Review history](#uc02) | [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) | R02 | [US02 AC1–4](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us02--review-the-customer-record) | 02, 05 |
| [UC03 · Inspect stock](#uc03) | [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) | R03 | [US03 AC1–3](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us03--inspect-stock-by-store-and-batch) | 06, 09 |
| [UC04 · Record ID outcome](#uc04) | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) | R05 | [US04 AC1–3](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us04--record-a-required-id-check) | 03, 04, 09 |
| [UC05 · Confirm supply](#uc05) | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) | R01, R03 | [US05 AC1–5](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us05--confirm-supply-exactly-once) | 03–05, 08, 09 |
| [UC06 · Display warning](#uc06) | [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) | R06 | [US06 AC1–3](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us06--display-a-stock-warning) | 03, 05, 06 |
| [UC07 · Investigate prescriptions](#uc07) | [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) | R04 | [US07 AC1–3](../../02-system-analysis/Business-Requirements-and-User-Stories.md#us07--investigate-prescriptions) | 07, 09 |

## UC01

**Verify a registered customer · Counter staff**

- **Before** — Staff have an authorised store and a customer ID. A request has not yet been opened.
- **Main path** — Find the ID, check active registration and have the API compare the supplied name and birth date before revealing full details. Confirm the match and open a request at the assigned store.
- **Alternatives** — An unknown ID clears the previous selection. Inactivity or a mismatch stops the attempt. The API rejects direct confirmation under an invalid identity.
- **Outcome** — A successful match identifies one customer and store. A failed match leaves no supply, new history entry or stock change.

## UC02

**Review customer history · Authorised counter staff**

- **Before** — Counter Staff have matched the active customer and have permission to view the details.
- **Main path** — Review the selected person's name, address, birth date, derived age, medication history, allergies and conditions. Combine prior records and completed items across stores once each.
- **Alternatives** — Distinguish same-name customers by ID. With no entries, use the review date to distinguish “Unknown” from “None reported”. Clear previous data on a failed or denied lookup.
- **Outcome** — Only the selected record is visible. Viewing it adds no history. One subsequent completed line appears once and a refusal adds nothing.

## UC03

**Inspect store stock by batch · Inventory staff**

- **Before** — Staff have inventory access at the selected store. No customer record is needed.
- **Main path** — Choose store and medicine. Review physical quantity, expiry and usable units for each batch. Sum eligible units for that store and item. **Extension point** — Display the lookup balance and apply UC06.
- **Alternatives** — Clear earlier rows on a store change. Deny an unauthorised store. Distinguish an unknown item, a failed lookup and a valid balance of zero. An expired batch remains in the physical count.
- **Outcome** — Store A shows three batches, 15 physical and 10 usable units in the opening example. An authorised switch to B shows 24 usable units. Inspection changes no stock.

## UC04

**Record a required ID check · Counter staff**

- **Before** — An open request identifies the matched customer, store, medicine, quantity and current revision.
- **Main path** — For M101, show the DOB prompt. Staff compare the evidence with the recorded birth date. Save the outcome, request revision, staff assignment and time. A pass enables review.
- **Alternatives** — M102 skips this extra check. An unanswered prompt stays pending. Failed or unavailable evidence ends the attempt as refused. Staff may cancel before commitment. Item or quantity edits require fresh checks. A changed customer or store requires a new request.
- **Outcome** — Only a current pass satisfies a required check. Keep the decision without an ID image or document number. No stock is reserved or deducted.

## UC05

**Confirm supply exactly once · Counter staff**

**Before** — The customer is active and matched, the store is authorised and the current request has one valid item. Any required ID check has passed. The screen shows the request reference before submission.

1. Review C001, Store A, one M101 and the current usable balance of ten. **Extension point** — Apply UC06 when presenting the review balance.
2. Staff confirm R101. Keep this reference and the expected revision while waiting for the response.
3. The API verifies access and resolves any existing receipt for the same request. For a new confirmation it rechecks the current details, product rule and eligible batches under concurrency control.
4. Record the completion, batch deductions and resulting balances together. Freeze the supplied line. A1 falls from four to three. A2 stays at six. Expired A0 and Store B remain untouched.
5. Return receipt P101 and nine usable units at A. **Extension point** — Apply UC06 to the committed balance immediately. Staff check the receipt before handover.

**Success** — One receipt, one completed history entry and one unit deducted. The report counts one prescription. A receipt proves recording only. It cannot establish physical handover.

### Exceptions and recovery

| Point of interruption | Required response | Evidence to inspect |
| --- | --- | --- |
| 1 · Invalid item or quantity | Identify the invalid field. Reject an unknown item, zero, negative, fractional or excessive quantity. Allow correction or cancellation. | No partial deduction or completed history. |
| 1–2 · Edit or cancel | Invalidate stale approvals after edits. Repeat the checks for the new revision. Cancellation ends an uncommitted attempt. | No receipt for a cancelled request. Earlier decisions remain traceable. |
| 3 · Authority or eligibility changes | Deny a revoked role or store. Reject a stale revision, inactive customer or missing required check even on a direct submission. | No new completion. Do not expose another store's receipt or balance. |
| 3 · Two requests compete for the last unit | Recheck the balance when saving. Only one may commit. Explain the shortage to the other user and offer a refreshed review. | One completion, one movement and zero usable units. The losing request has no deduction. |
| 4 · Write fails after a deduction | Roll back all affected records. Once failure is confirmed, show the reason and allow revalidation. | Opening balances restored, no receipt, movement or completed history for the failed attempt. |
| 4–5 · Reply lost or confirmation repeated | Open screen 08. Check R101 under the caller's current authority. If saved, recover P101. If unresolved, keep confirmation blocked and escalate. Only a definitive failure permits revalidation. | The same receipt returns on retry. Compare the original movement count, stock and history. Never submit a replacement request while the outcome is unknown. |
| 5 · Customer leaves after save | Retain P101 and escalate. Verify any earlier handover before acting. Do not treat a saved supply as a cancelled draft. | A correction requires an agreed authority and audit process. No reversal is assumed. |

For a separate five-unit request, reset the [inventory fixture](../erd/README.md#kan-6-and-kan-8--reconcile-a-five-unit-supply). Four units from A1 and one from A2 produce two movements but still only one receipt and one five-unit report line.

## UC06

**Display a low-stock warning · Counter staff and inventory staff**

- **Before** — UC03 or UC05 has a verified usable balance for one store and medicine.
- **Main path** — When the balance is below ten, show the store, medicine and remaining units in text. Refresh immediately after confirmation. Nine usable units at A therefore trigger a warning.
- **Alternatives** — At ten or eleven, remove the warning. Zero triggers a warning and any positive demand exceeds availability. A failed lookup has no known balance. Clear previous warnings when the store changes.
- **Outcome** — The warning informs the user without modifying inventory. Availability determines whether a requested quantity can be supplied.

## UC07

**Investigate completed prescriptions · Manager**

- **Before** — The manager has an active assignment covering each requested store. The report starts independently of a counter visit.
- **Main path** — Select stores, dates, customer and medicine. Validate access and dates. Show active filters, local completion times, references, stores, customer IDs, items, quantities and totals. Reconcile unique receipts against matching lines.
- **Alternatives** — Invalid dates clear stale results. A valid empty search shows zero and offers reset. A manager restricted to A receives no rows or counts for B. Exclude clinical details and refusal attempts.
- **Outcome** — The independent 15 January example returns P01 and P02, two prescriptions and three units. Reporting leaves stock and supply records unchanged.

## KAN-20 walkthrough

The three store roles cover seven primary story mappings. UC06 extends stock inspection and confirmation when the usable balance is below ten. UC04 can end in refusal before UC05 starts. A warning alone cannot cause refusal.

| Question | Review decision |
| --- | --- |
| Does changing a verified line preserve approval? | No. Retain prior verification as evidence. Return the request to Draft and validate the new revision before allowing UC05. |
| Does an absent reply imply a failed save? | No. Hold confirmation and check the same request. A repeated authorised call for a committed request retrieves the existing receipt. |
| Does a receipt establish handover? | No. Preserve it and escalate an interrupted handover. A reversal requires a separate decision. |

Retain the existing actor and use case diagram. The [KAN-23 state machines](../lifecycle/README.md) show how the same goal can end in different states. The [sequence comparison](../Readiness-review.md#story-trace) covers all seven cases. A teammate walkthrough remains pending.

## Evidence and review

The working case in Assignment.docx images 7–8 supplies the pharmacy goals. Images 12 and 18 specify BPMN, an ERD and HCI mock-ups. The team selected this additional UML view to check role boundaries. The Bizagi examples in images 3 and 12–13 inform the participant and exception analysis in KAN-16. See the [source register](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register), [architecture boundaries](../architecture/README.md) and [consistency review](../Consistency-review.md#story-coverage).

One completed request counts once. Issued records, repeats and partial dispensing are deferred. Interrupted physical handover still requires a correction procedure.

To edit, download the raw draw.io file, open it from your device and export the revised PNG alongside the source.
