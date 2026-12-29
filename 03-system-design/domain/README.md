# KAN-24 · UML domain class model

The three store roles belong to Assignment. System Administrator is a separate organisation grant on the staff identity. A grant alone cannot satisfy a supply operation. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-24) · [Editable two-page draw.io file](KAN-24-Domain.drawio) · [KAN-23 walkthrough](../lifecycle/README.md#kan-23-walkthrough)

**Which class decides whether a supply can proceed?** Request checks the current revision and verification. StockPolicy checks whether eligible batches can cover the full quantity. SupplyConfirmation brings those decisions together so a retry returns the same receipt. A foreign key can identify the request attached to a check. It cannot decide whether that check still applies after the quantity changes.

## 01 · People and access

![Customer owns separate history entries. Staff and stores are linked through dated assignments that authorise opening, verification and confirmation.](KAN-24-Domain-People.png)

Read a multiplicity beside a class as the number of its instances for one instance at the opposite end. For example, one staff member may have zero or more assignments. Each assignment belongs to exactly one staff member and one store. Repeated class names across pages represent the same concept. The compact boxes point to details on page 2.

| Responsibility | Rule and consequence |
| --- | --- |
| Customer, Allergy, Condition and PriorMedication | Customer derives age on a given business date and distinguishes unknown history from reviewed empty history. Preserve known entries. Use a source reference for earlier medicines and combine them with completed local lines only once. |
| Staff, Assignment and Store | Staff needs an active assignment for the action and store. Evaluate the start inclusively and the end exclusively. Store determines the local business date. End an assignment without rewriting past receipts. |
| Request, Verification and Completion | The opening, checking and confirming assignments may identify different staff, but they must refer to the same store and permit each action at the time. Check current access separately on later recovery. |

The filled diamond denotes exclusive ownership. A history entry belongs to one customer. A request owns its optional line and verification events. These ownership rules give no permission to delete audit history. A receipt retains a separate identity and remains traceable after a staff assignment ends.

## 02 · Supply rules

![Request owns checks and at most one line. Each line relates to its stock movements. SupplyConfirmation uses StockPolicy and returns the single completion for the request.](KAN-24-Domain-Supply.png)

| Class or service | Invariant |
| --- | --- |
| Request and Verification | A revision change invalidates the earlier approval. Only a matching decision on the current revision can satisfy a required check. An unanswered check stays pending. Failed or unavailable evidence ends the attempt. |
| RequestItem and Medicine | A draft may have no lines. The first demonstration confirms one positive whole-unit line. Each line references one medicine. Recheck its current DOB rule before saving. |
| StockBatch and StockMovement | One batch holds one medicine at one store. A movement links one item to one compatible batch. Its units must be positive. No balance may fall below zero. Completed lines require movements summing exactly to the requested units. Incomplete lines have none. |
| StockPolicy | Count usable units by store and medicine on the business date. Allocate earliest eligible expiry first, then batch ID for ties. A balance below ten triggers a warning. Insufficient usable stock blocks supply. |
| SupplyConfirmation and Completion | Authorise access before returning an existing receipt. Otherwise check Ready, revision, current evidence and available stock. Save the receipt, completed state, movements and balances together. Roll back all effects on failure. One request has at most one completion. |

**Receipt invariant.** RequestItem.usableAfter maps to [usable_after](../erd/Data-dictionary.md#requestitem). Its optional multiplicity covers incomplete lines. Completing a line requires a non-negative result, frozen alongside the quantity. StockPolicy uses eligible batches for current availability, never a historic receipt balance.

## How the model differs from the ERD

The [ERD and dictionary](../erd/Data-dictionary.md) define 14 persistent record types, their fields and 17 relationships. This view selects attributes and shows responsibilities alongside those relationships. The operation names express design intent. Their parameters and return types are illustrative.

- **Two services, no extra tables.** StockPolicy evaluates multiple batches. SupplyConfirmation coordinates a decision involving a request and stock. Both sit inside the proposed [API](../architecture/README.md). Neither requires a separate deployment or an additional database record.
- **Time matters.** A row linking staff to a store remains valid historical evidence after access expires. Assignment decides whether it permits an action now. Similarly, a stored pass can be stale when the request revision changes.
- **State limits multiplicity.** Zero movements are valid in Draft. The same count would violate a completed positive line. The [lifecycle](../lifecycle/README.md) supplies the condition missing from the static association. Checking status belongs to the screen and adds no Request state.
- **Alternative considered.** Putting allocation inside a single StockBatch would make it responsible for comparing other batches and coordinating the whole request. Keeping the selection rule in StockPolicy lets each batch protect its own quantity while the confirmation service enforces the all-or-nothing result. The cost is an extra coordination step for the API to test.

## Walkthroughs

Use the [fictional acceptance examples](../../02-system-analysis/Business-Requirements-and-User-Stories.md#6-information-and-reporting). Reset inventory before each case. These are expected outcomes for review.

| Story | Trace and expected result |
| --- | --- |
| [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · Customer record | Select C001 by ID despite a shared name. A birth date of 15 January 2000 gives age 26 on 14 January 2027 and 27 the next day. No allergy entries and no review date means unknown. With a recorded review and no entries, show none reported. |
| [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) · Stock | On 15 January 2027, A0 has five expired units. A1 and A2 have four and six usable units. The physical total is 15 and the eligible total is ten. Store B has 24, visible only with permission. |
| [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) · Five units | Allocate four from A1 and one from A2. Two movements satisfy one line and one receipt. A has five usable units left. A0 and B remain unchanged. Summing the five-unit line once per movement would incorrectly report ten. |
| KAN-8 · Retry and contention | For a separate one-unit request R101, recover P101 after a lost response. A stays at nine usable units on retry. For two different requests competing for one remaining unit, only one can commit. A unique request key alone cannot prevent the second request from spending the same stock. |

## KAN-24 review for confirmation

The 14 record classes and 17 associations match the ERD. The two services explain who checks eligibility and who commits the result. Walking through [KAN-31](../sequences/confirmation/README.md) exposed two separate risks. A unique completion per request protects against duplicate receipts. Different requests can still spend the same unit unless the service checks the latest locked balance. Keep both controls. No new class is needed.

The recovery screen can be uncertain while the request is already Completed. Keep that uncertainty in the interaction model. Read customer history from completed supply so recovering a receipt cannot append another entry. Peer review remains open.

## Evidence and open decisions

Assignment.docx images 7–8 describe the case and inventory, history and ID rules. Images 12 and 18 request an ERD. The team chose the additional UML view to explain responsibility. The Bizagi lecture examples in images 3 and 12–13 inform the actor handoffs in [KAN-16](../to-be/README.md). The class and service split is a design proposal. See the [source register](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register).

Confirm whether a batch is usable on its expiry date, and who corrects an interrupted handover. The current model assumes a completed store request counts once. A receipt cannot prove physical handover. Record the team's actual feedback and resulting decision on KAN-24 before acceptance.

To edit, download the raw draw.io file and open it from your device. Export both pages alongside the source after changes.

## KAN-5 · Medication history

PriorMedication retains its original name and optional date. Medicine.displayName is current. RequestItem.medicineNameSnapshot retains the name at completion. SupplyConfirmation freezes both name and usable balance atomically. A rename changes only subsequent supplies.

[Agreed decisions and test plan](../../05-development-readiness/KAN-5-Medication-History.md)

[KAN-6 decisions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). StockPolicy.totals uses one store-local date for all rows. Sum onHand for physical stock and usableOn(day) for usable stock. Include expiry day. Apply isLow to the usable total.

## KAN-7 · Product ID verification

Request owns zero or one RequestItem and retains its Verification events. reviseLine checks the expected revision and ignores an identical current line. A real amendment invalidates earlier checks. Verification applies only to the matching revision, customer identity and authorised assignment. A product decision also requires pendingId. Status reconciliation is a service responsibility, not a new request state.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
