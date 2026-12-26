# KAN-18 · Paper prescription requests

This paper baseline predates digital roles. The four-role model applies only to the proposed system. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

[Editable draw.io file](KAN-18-AS-IS.drawio) · [Full-size PNG](KAN-18-AS-IS.png) · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-18) · [Context review](../system-context/README.md#kan-17-walkthrough)

![Staff check a customer record, ID and usable stock. Each failed check ends without supply.](KAN-18-AS-IS.png)

## What the case tells us

Drugs 4U uses paper processes. The working brief describes the proposed system but gives no observed counter procedure. This draft reconstructs **one possible visit to one store** so the team can question it before drawing [KAN-16](https://enterprisesystems-2026.atlassian.net/browse/KAN-16). Check the older extracts against the current brief.

| Lecture folder reference | Use in the model |
| --- | --- |
| Assignment.docx, images 7–8 | Paper process and proposed requirements for registration, product-specific ID checks, quantity and expiry. The requirements suggest questions about current practice. |
| Assignment.docx, images 12 and 18 | The working brief requests a BPMN model. The project plan separates the current and proposed views. |
| bizagi-Model.docx, images 3, 6–10 and 12–13 | Separate participants, message and sequence flows, exclusive decisions, one start and an end for every path. |

## Four routes to check

| Example | Expected outcome in this draft | Question to validate |
| --- | --- | --- |
| [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) · No matching record | Counter staff explain the mismatch and stop before checking stock. | Does the customer bring a prescription or request one held by the store? How do staff distinguish two customers with the same name? |
| [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) · Required ID fails | Staff explain why supply cannot proceed. No stock entry follows. | Where do staff find the item rule? How do they handle missing evidence? |
| [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) · Too few usable units | Stock staff report the shortage to the counter. The customer leaves without medicine. | Can one person cover both roles? Can staff make a partial supply or refer the customer elsewhere? |
| KAN-8 · One unit supplied from ten | The stock card shows nine units and the counter log shows one supply. | Which entry comes first? Who checks both records against the physical count? |

## Why the order matters

The customer is outside the pharmacy pool. The split between counter and stock staff is an assumption about responsibility. One person may perform both tasks. The ID evidence on the incoming message represents what may be presented during the visit. Confirm when staff actually ask for it. Cancellation and corrections have no verified paper path. Ask how each is handled before adding a lane or an end event.

For the process comparison, trace one anonymous request from the card to the counter log and the shelf count. Record how many entries staff make, any mismatch and who resolves it. Repeat the same scenario using the proposed receipt and movement records. No comparison has been observed yet.

Suppose staff reduce the card balance from ten to nine and the customer leaves before handover. Returning the item to the shelf restores the physical count to ten. The card still shows nine unless someone corrects it. This is a possible failure, not an observed incident.

## KAN-18 walkthrough

The four paths start with a customer request. Only the successful path reaches both the stock card and the counter log. A failed match or failed ID stops at the counter. A shortage crosses back from stock staff to counter staff before the customer receives an explanation. Each path ends once. The five dashed exchanges cross the customer boundary.

**Review decision** — Retain this as a provisional baseline. It covers the paper handoffs for KAN-4 and KAN-8. The separate staff roles, order of entries and full-quantity rule still require confirmation. The brief does not establish that the store currently performs each check. [KAN-16](../to-be/README.md) combines the two entries and adds cancellation, system warnings and a separate reporting process.

**Draft for team review.** Record answers and decisions on KAN-18. To edit, download the raw source, open it in draw.io via **File → Open From → Device**, then export the PNG with the same filename.
