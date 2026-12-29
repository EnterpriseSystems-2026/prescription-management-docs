# KAN-32 · Inspect stock by store and batch

This sequence uses Inventory Staff at assigned stores. Counter Staff receive only usable quantities for supply. Managers and administrators may inspect inventory within their respective scopes. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-32-Availability.drawio) · [Jira subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-32) · [Parent story KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6)

An inventory staff member sees fifteen units on the shelf at Store A. Can the counter supply eleven? **No. Five have expired, leaving ten usable units.** The stock view explains the difference without opening a customer record.

These three pages follow [US03 and R03](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us03--inspect-stock-by-store-and-batch), [UC03](../../use-cases/README.md#uc03) and [screen 06](../../wireframes/KAN-22-HCI-Inventory.png). Read downward. Each alternative begins with the same lookup conditions unless a different assignment or date is specified.

## 01 · Reconcile the batches · AC1

![Store A returns three M101 batches. StockPolicy checks each expiry and the screen shows 15 physical and 10 usable units.](KAN-32-Availability-Batches.png)

Use the [opening inventory](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#inventory-walkthrough) on 15 January 2027. The API checks the staff member’s active inventory assignment for A. It retrieves the medicine display name **M101 · Sample item M101** and the batches belonging to A and M101 together.

| Batch | Expiry | Physical | Usable | Reason |
| --- | --- | ---: | ---: | --- |
| A0 | 14 Jan 2027 | 5 | 0 | Earlier than the store business date |
| A1 | 31 Jan 2027 | 4 | 4 | Eligible |
| A2 | 28 Feb 2027 | 6 | 6 | Eligible |
| **A total** | | **15** | **10** | **No low-stock warning at ten** |

Use [KAN-21 StockBatch](../../erd/Data-dictionary.md#stockbatch) for the store, medicine, expiry and on-hand quantity. [StockPolicy](../../domain/README.md) evaluates each row using one store business date for the whole lookup. Filtering expired rows out of the query would hide the five units staff must reconcile.

## 02 · Switch to Store B · AC2

![An authorised switch returns B1 only. A caller restricted to A receives no B inventory.](KAN-32-Availability-Stores.png)

Clear the old rows, quantities and warning when the selection changes. If an earlier reply arrives late, discard it unless it belongs to the latest lookup. Check the requested store on the server even if the selector normally hides it.

| Review case | Expected screen and data |
| --- | --- |
| Staff authorised at A and B select B | B1 only, expiring 31 March 2027. All 24 units are usable on 15 January. No A rows or warning. |
| Staff restricted to A submit B directly | Access denied before batch retrieval. Return no B name, rows, totals or warning. |
| Authorised staff return to A | With no intervening writes, A still shows 15 physical and 10 usable. |

## 03 · Explain a zero balance · AC3

![All expired stock gives a numeric zero. An unknown medicine and a failed read each have their own correction and no numeric balance.](KAN-32-Availability-Exceptions.png)

For the expired case only, advance Store A to **1 March 2027** with all opening quantities unchanged. All three dates are now past. Keep the rows visible and show a text warning identifying A, M101 and zero usable units. An unknown medicine instead prompts staff to choose a listed item. A failed read offers retry. Neither error can establish a balance or justify a low-stock alert.

## KAN-32 review for the warning sequence

The three traces cover KAN-6 AC1–3. A0 contributes five physical units and no usable units. A1 and A2 contribute four and six respectively. Neither batch alone reaches ten, yet the combined balance of ten at A correctly produces no warning. B1 stays independent at 24. A denied lookup exposes no B balance.

The all-expired example establishes a valid zero. A failed read or unknown medicine cannot establish a quantity. Carry that distinction into [KAN-34](../low-stock/README.md) and apply the threshold to the combined usable balance. The existing sequence needs no change. Peer review remains pending.

## Design evidence and review

The [assignment guide](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies the working pharmacy case in Assignment.docx images 7–8. R03 requires quantities and expiry by store. The Bizagi lecture examples in images 3, 6–10 and 12–13 inform the handoffs and decisions in [KAN-16](../../to-be/README.md). This UML view explains the order of access checks, retrieval and calculation.

Inventory inspection changes no data. [KAN-33](../verification/README.md) covers the separate counter decision. [KAN-31](../confirmation/README.md) rechecks stock before committing a deduction. The warning uses the agreed below-ten rule from US06.

**Agreed BR3.** Include the expiry date at the authorised store. Ask a reviewer to reconcile A, try B with each assignment and explain when zero is valid. Record their feedback and decision on KAN-32 with KAN-6 before acceptance.

To revise, open the raw draw.io file from your device and export the Batches, Stores and Exceptions pages to the corresponding PNG files.

## KAN-6 · Agreed stock design · 29 December 2026

[Decisions and test plan](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Each batch belongs to one store and one medicine. Derive physical units from all balances and usable units from positive balances through expiry day. Use one store-local date per operation. Warn below ten usable units. Recheck at confirmation and freeze the historical balance separately.

All four roles may read the summary within scope without an encounter. Inventory and Manager may inspect authorised batches, and Administrator may inspect any store. Counter has summary access only. Return one store and medicine per lookup, with every authorised batch ordered by expiry then batch ID. A known medicine with no batches returns outOfStock and an empty list. Unknown medicine returns 404.
