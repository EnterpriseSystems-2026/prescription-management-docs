# KAN-31 · Confirm a prescription exactly once

Require a current Counter assignment at the request store. A retry returns the original receipt, never a new prescription or repeat entitlement. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-31-Confirmation.drawio) · [Jira subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-31) · [Parent story KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8)

**A receipt proves a committed supply record. It cannot tell staff whether the customer has collected the medicine.** A missing reply therefore calls for a status check before anyone tries again.

The four pages follow [UC05](../../use-cases/README.md#uc05) and [US05, R01 and R03](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us05--confirm-supply-exactly-once). Read each page from top to bottom. The examples use fictional data. Only pages 01 and 02 share a transaction.

## 01 · Successful confirmation · AC1

![A staff member confirms R101. The service checks eligibility and commits P101 before returning the low-stock warning.](KAN-31-Confirmation-Success.png)

On 15 January 2027, counter staff select C001 at Store A and confirm one M101. The API derives the actor from the session and checks the current store assignment. R101 must still be Ready at revision 2. Recheck the customer match, medicine rule and required ID pass for this revision. Ready reserves no stock.

The proposed transaction locks the request first, then reads the current eligible batches under lock. StockPolicy selects earliest expiry first, breaking ties by batch ID. The critical region covers this request and its affected stock. Other stores can continue independently.

| Store A | Before | After |
| --- | ---: | ---: |
| A0, expired | 5 | 5 |
| A1, first eligible | 4 | 3 |
| A2, later expiry | 6 | 6 |
| Physical total | 15 | 14 |
| Usable total | 10 | 9 |

Store B stays at 24. Nine triggers the below-ten warning. The committed line appears once in customer history, even when multiple batches contribute to a line.

**Later sale check.** Save the post-deduction usable balance with the completed line. If a later sale leaves eight units, recovering P101 still shows ten before and nine after at the original confirmation time. Only a new authorised inventory lookup reports eight. See the [recovery decision](../../Readiness-review.md#receipt-recovery).

## 02 · Lost reply · AC3

![R101 commits but the reply is lost. An authorised lookup or duplicate submission returns the original P101.](KAN-31-Confirmation-Recovery.png)

The dot marks the lost reply. The upper alternative shows the staff action. Retain R101 and check its status. The lower alternative shows what happens if the same submission reaches the API again. Check current access before returning the original receipt. A duplicate arriving before commit must wait for a definitive outcome. A changed payload cannot reuse the old approval.

While the outcome is unknown, block further confirmation, cancellation and handover. A missing receipt during an outstanding write proves nothing. If the service establishes that no commit occurred, reload the saved request and revalidate. P101 records nine usable units at the time of confirmation. A later sale can change the current balance. Do not repeat the deduction or assume a second handover is due.

## 03 · Competing requests · AC4

![Two requests overlap. R201 commits the last unit. R202 reads zero after waiting and receives a shortage.](KAN-31-Confirmation-Contention.png)

Reset A to one eligible unit. Each confirmation lifeline represents a separate invocation of the same service. Either request can acquire the batch lock first. The winner commits one receipt, one movement and one history entry. The loser remains uncompleted with no movement. If the first transaction rolls back, the waiting request must check the restored balance.

**Review exercise** — Retry R201 after the illustrated result. It returns P201 even though stock is now zero. R202 has a different reference and cannot claim P201. Its shortage persists until stock changes. This is why the service checks for an authorised existing completion before allocating stock.

## 04 · Rejection and rollback · AC2 and AC5

![An invalid request is rejected. In a separate valid attempt, a failed completion write causes a full rollback.](KAN-31-Confirmation-Rollback.png)

| Condition | Expected response |
| --- | --- |
| Zero, negative or fractional quantity | Ask for a positive whole number. |
| Unknown medicine | Ask staff to select a recognised item. |
| Eleven requested against ten usable | Explain the shortage to authorised staff. Supply none. |
| Stale revision or amended line | Reload the latest revision. Edits return the request to Draft and invalidate earlier approval. |
| Access revoked | Deny access without returning a receipt or restricted balance. |
| Completion write fails after a staged deduction | Confirm rollback. With the page 01 opening data, A1 still has four, A has ten usable and no new movement, receipt or history survives. |

A shortage or confirmed rollback leaves the unchanged Ready request subject to fresh checks. If rollback itself is uncertain, follow page 02. These are design expectations for later tests.

## KAN-31 review against ID verification

The [KAN-33 walkthrough](../verification/README.md) supplies the precondition for page 01. A pass for R101 revision 2 permits review. Before a new supply, the API checks the current assignment, request state, revision, customer match and product rule again. A pending or refused request, or a pass for revision 2 after an edit to revision 3, must stop before any deduction. A completed request follows authorised receipt recovery instead.

The four traces remain consistent with AC1–5. Retrying the winner on page 03 must return its receipt at zero stock. The competing request has no such receipt. A confirmed rollback leaves no movement, whereas an unanswered confirmation requires recovery. These conclusions come from the diagrams. Peer and runtime checks remain open.

## Evidence and review

The [source register](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies the working assignment extracts. Assignment.docx images 7–8 inform the inventory, history and ID rules. Images 12 and 18 identify BPMN, ERD and HCI deliverables. The team uses this additional UML view to explain transaction order. The Bizagi lecture examples in images 3, 6–10 and 12–13 inform the handoffs and alternatives in [KAN-16](../../to-be/README.md). The locking approach is a design proposal.

Compared with [KAN-23](../../lifecycle/README.md) and [KAN-24](../../domain/README.md), the design keeps timeout uncertainty on the screen and completion in the database. The first demonstration assumes one whole-unit line and no partial supply. Recheck the store date under lock, including expiry day. Confirm handling of interrupted handover and current assessment brief with the team.

Peer review is pending. Walk through the final-unit exercise and the failure after deduction with the KAN-8 reviewers. Record their feedback, decision and any revised page on KAN-31 before acceptance.

To edit, download the raw draw.io file and open it from your device. Export each page to its corresponding PNG after revisions.

## Current customer evidence

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification) · Recheck the encounter, live assignment, revision and customer identity version under lock. A customer recheck shares the five-attempt rolling minute with initial matching. Product DOB evidence is separate. A terminal outcome clears processing authority while preserving the audit trail.

## KAN-5 · Medication history

At commit freeze each item’s medicine name and usable balance with the receipt, UTC instant, stock movements and audit. Rollback leaves no snapshot. Replay preserves the original snapshot. History uses the supplying store’s calendar date and item ID, including when several batches supplied one item.

[Agreed decisions and test plan](../../../05-development-readiness/KAN-5-Medication-History.md)

[KAN-6 decisions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). A lookup reserves nothing. If midnight passes, use the confirmation date when rechecking locked balances. Preserve the committed usable_after for retries.

## KAN-7 · Product ID verification

At confirmation recheck the current grant, encounter, registration, identity version, revision, rule, applicable product decision and stock. A conflicting DOB flag returns 409 ruleChanged. Resolve any outstanding save before restarting. KAN-7 recovers verification status only. KAN-8 owns atomic supply and repeated retrieval of the original receipt.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
