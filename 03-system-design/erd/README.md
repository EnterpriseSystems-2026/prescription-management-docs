# KAN-21 · Logical entity relationship model

[KAN-37 walkthrough](../contracts/README.md) · [OpenAPI 3.1](../contracts/openapi.yaml) · [Database conventions](../contracts/Database-conventions.md)

One shared customer record can contribute completed lines from several stores. Stock and request records retain store ownership. Administrator authority comes from staff identity, outside the three store role codes. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Jira](https://enterprisesystems-2026.atlassian.net/browse/KAN-21) · [Editable three-page ERD](KAN-21-ERD.drawio) · [Field definitions and keys](Data-dictionary.md)

**What counts as one prescription?** For the prototype, a customer makes a request at a store. A completed request counts once, even when several batches supply it. A refusal has a request reference but no receipt. This interpretation follows the [working case and report examples](../../02-system-analysis/Business-Requirements-and-User-Stories.md#6-information-and-reporting) and is the agreed prototype boundary.

For a future extension with issued prescriptions, add a separate issued prescription and its authorised lines. Link supplies to those lines, check remaining quantities and repeats, and agree whether reports count issues or fulfilments. The current model cannot enforce an external prescriber's limits.

## 01 · People and access

![Customer entries and the assignment connecting each staff role to a store](KAN-21-ERD-People.png)

**KAN-5 · Customer history.** Choose C001 by identifier even if two customers share a name. A birth date of 15 January 2000 gives age 26 on 14 January 2027 and 27 the following day. Show earlier medication entries alongside completed local lines. Do not copy a completion into PriorMedication. Keep known entries visible even if the review is incomplete. With no entries, distinguish an unknown history from a review that found none.

**Store access.** Assignment resolves the many-to-many relationship between staff and stores. End an old assignment and create a new one when the role or location changes. Never rewrite its staff or store, which would move historical receipts. Repeated REF boxes on page 2 point to the same page 1 entities.

## 02 · Supply and inventory

![A request can have one completion. Each item can draw units from multiple stock batches through StockMovement.](KAN-21-ERD-Supply.png)

Read the number beside an entity as the number of its rows allowed for one row at the opposite end. For example, one request may have zero or one completion. Every completion belongs to exactly one request. Minimums for drafts change at confirmation.

### Integrity rules

1. **Open and verify.** Require an active registration, confirmed identity and authorised counter assignment. The opening assignment fixes the store. Start a new request for a different customer or store. Increment the revision for item or quantity edits. Use only the latest applicable checks for that revision. Recheck the current medicine rule. A failed or missing required DOB check blocks supply.
2. **Protect history.** Retain referenced customers, products, assignments, checks and batches. End access without deleting historical rows. Verification records outcomes without ID images. The revision number invalidates stale checks but does not reconstruct every previous line value. Confirm whether full edit history is required.
3. **Allocate stock.** A draft can have no lines. The first demonstration requires one positive line at confirmation. Allow at most one item per request. Recheck usable stock at the opening store for that medicine. Exclude expired batches, then allocate by earliest expiry and batch ID. Include expiry day.
4. **Complete once.** Only a completed request has a Completion row. Its key is the request key. Freeze completed lines. Each completed line has one or more movements whose positive units sum to the line units. All other lines have none. Each item and batch pair occurs once. The batch must match both store and medicine.
5. **Handle failures.** The [API](../architecture/README.md#kan-19-review) must save the state, receipt, movements and balances in one transaction. Recheck stock under concurrency control. A second request cannot spend the same units. A failed write leaves all balances unchanged. A retry of a committed request returns the original receipt. Foreign keys alone cannot enforce these rules.

6. **Preserve the receipt.** Save RequestItem.usable_after for each completed medicine in the same transaction as its movements. Compute it from the locked eligible balance less the supplied units. An incomplete line has no snapshot. Retain it unchanged after later sales or expiry. [Screen 05](../wireframes/KAN-22-HCI-Receipt.png) displays these historical quantities.

### KAN-6 and KAN-8 · Reconcile a five-unit supply

Use 15 January 2027 as the store date. Reset the fictional inventory before each scenario.

| M101 batch | Expiry | Opening physical | Deduction | Closing physical | Closing usable |
| --- | --- | ---: | ---: | ---: | ---: |
| A0 | 14 Jan 2027 | 5 | 0 | 5 | 0 |
| A1 | 31 Jan 2027 | 4 | 4 | 0 | 0 |
| A2 | 28 Feb 2027 | 6 | 1 | 5 | 5 |
| B1 | 31 Mar 2027 | 24 | 0 | 24 | 24 |

Store A moves from 15 physical and 10 usable units to 10 physical and 5 usable. Two movements of four and one account for one five-unit line. Store B stays at 24. In the separate one-unit case, A1 falls to three and the usable total falls to nine. A warning below ten does not block an otherwise eligible sale.

### KAN-10 · Reconcile reports

Apply the manager's active store permissions first. Filter by completion time in the store time zone, from local midnight up to but excluding the next midnight. Count distinct receipts and sum matching line units once. Joining the five-unit line directly to its two movements would falsely report ten units. Aggregate movements per item before comparing totals.

The independent [report fixture](../../02-system-analysis/Business-Requirements-and-User-Stories.md#6-information-and-reporting) gives P01–P03, three completions and six units. P04 is refused. On 15 January only P01 and P02 qualify, giving three units. P03 falls at midnight on the 16th and belongs to B. An A-only manager cannot see its row or count. Clinical details are outside the report.

## KAN-21 review

### State and reporting decisions

The latest customer match belongs to the request created after successful lookup. Unknown identifiers create no request or customer history. A failed product check on an existing request records a refusal. In the reporting fixture, P01–P03 are receipt labels. P04 labels a refused attempt for comparison and has no Completion row. It cannot contribute a receipt or units.

The sample uses separate revision and receipt identifiers. A quantity or medicine change increments the revision and invalidates earlier approvals. A fresh customer match and any required product check must refer to that revision before confirmation. Starting over for another customer or store requires a different request. Keep earlier verification outcomes for audit. The earlier line values cannot be recovered from a revision number alone.

**Consistency check.** The completed state and the existence of a receipt express the same fact. Derive report inclusion from Completion. If Request.state is persisted, change both together and flag either mismatch during reconciliation. Check for movements on an incomplete request, missing movements on completed lines and any difference between line units and the sum of its movements. Preserve assignment identifiers after access ends.

Pages 1 and 2 describe the operational model. Page 3 connects the session to the current verification. The [wireframes](../wireframes/README.md) use the following distinctions.

| Review case | Decision for the screens |
| --- | --- |
| KAN-5 · No allergy entries | Use the review date to distinguish unknown from reviewed and empty. A name alone cannot identify a customer. |
| KAN-6 · Expired units | Show physical and usable totals separately. A retrieval failure gives an unknown balance. Only a successful lookup can establish zero usable units. |
| KAN-8 · Reply lost | Keep Request.request_id during recovery. Display Completion.receipt_ref only after a confirmed save. A receipt proves recording, not physical handover. |
| KAN-10 · Two batches on one line | Use the receipt and matching line quantity in the report. Exclude unrelated history and unauthorised stores. |

**Decision** — Retain the logical model for the draft. It has no physical handover flag or reversal record. Confirm how staff resolve a saved but interrupted handover before adding a correction screen. Prescriber records, repeat supply and partial fulfilment are deferred. This is a desk review pending team feedback.

## Normalisation and evidence

Separate history rows avoid lists in a customer field. The movement quantity depends on the complete item and batch key. Product rules belong to Medicine, while store balances belong to batches. Derive age, usable totals and warning status. Keep the physical balance alongside supply movements because the prototype starts with seeded quantities and has no complete receipt ledger. Reconcile both at confirmation.

Assignment.docx images 7–8 supply the working case. Images 12 and 18 request an ERD. The [source register](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies the older material. The Bizagi lecture's participants and decision paths inform [KAN-16](../to-be/README.md), while the entity split and constraints are proposed design decisions. Issued records, repeats and partial supply are deferred. Apply inclusive expiry and confirm interrupted handover before approval.

Download the raw draw.io file and open it from your device. Keep all three page exports and the dictionary aligned after edits. These walkthroughs describe expected results, with peer review and implementation tests still pending.

## 03 · Current customer authority

![Session encounter, parent references and nullable binding](KAN-21-ERD-Encounter.png)

[Field constraints](Data-dictionary.md#03--sessionencounter) · [Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification)

## KAN-5 · Medication history

PriorMedication carries external facts only. Use (prior, prior_id) and (completed, item_id) independently of the batch count. RequestItem.medicine_name_snapshot is null for uncompleted lines. KAN-69 freezes the nonblank name and usable_after with the UTC completion. KAN-61 fixtures lacking movements are confined to disposable schemas.

[Agreed decisions and test plan](../../05-development-readiness/KAN-5-Medication-History.md)

[KAN-6 decisions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Use a unique store, medicine and lot combination. Physical stock includes expired balances. Store only batch balances and derive totals for the store’s local date.

## KAN-7 · Product ID verification

A request may start empty. The release allows one current item and many allocations from eligible batches. The unique request key is a design target for KAN-65. Check existing rows before replacing the pair key. Verification history remains one-to-many because edits and fresh customer checks can create additional events.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
