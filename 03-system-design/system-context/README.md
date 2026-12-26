# KAN-17 · System context

The diagram shows the store journey. System Administrator manages identity, store grants and configuration outside that journey. The customer has no login. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft 02 · Awaiting team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-17) · [Editable draw.io source](KAN-17-System-Context.drawio) · [Full-size PNG](KAN-17-System-Context.png)

![The customer deals with counter staff. Counter staff, inventory staff and managers exchange information with one Prescription Management System.](KAN-17-System-Context.png)

## Reading the diagram

The dark box represents the entire Drugs 4U system. Its four entries are business capabilities. The web interface, API, database and hosting sit inside the boundary at this level. Each solid arrow points towards the recipient. Dashed arrows represent the proposed in-person conversation.

| Interaction owner | Input and expected response | Trace |
| --- | --- | --- |
| Registered customer | Requests medicine from counter staff and presents ID when needed. Staff communicate supply or refusal. No direct customer login is assumed. | KAN-4, KAN-7 |
| Counter staff | Select a customer and item, record verification and confirm supply. Review relevant history, prompts, the outcome and warnings. | KAN-4, KAN-5, KAN-7, KAN-8, KAN-9 |
| Inventory staff | Select a store and medicine. Review batches, quantities, expiry dates and warnings. | KAN-6, KAN-9 |
| Manager | Select permitted stores, dates, customer or medicine and reconcile completed records. | KAN-10 |

The counter provides the quantity as well as the item. The system returns a receipt only after a successful save. A refused, cancelled or blocked request has no receipt. The account determines permitted stores even when a user selects a wider filter. The stock role in the paper model is a proposed handoff. The proposed system lets counter staff check availability, while inventory staff retain a separate batch view.

## Boundary decisions for review

The case describes registration checks, customer history, store inventory, reporting, product-specific ID alerts and warnings below ten units. See [R01–R06](../../02-system-analysis/Business-Requirements-and-User-Stories.md#3-business-requirements).

- Counter Staff match customers before history access. Managers need explicit store grants.
- Completion and stock deduction commit together. Issuance, payments and repeats are outside the boundary.
- Walk through one rejected ID check and one successful supply. Verify who receives each response. Record reviewer feedback and the agreed changes on KAN-17.

## Editing

Download the source using GitHub’s **Download raw file** option. In draw.io, choose **File → Open From → Device**. Move a participant as a group, or select its text to edit the label. The arrows and their labels are attached to the groups. Save the original draw.io file, export the updated PNG under the same name and commit both files together. The wiki uses the same image as GitHub.

## KAN-17 walkthrough

Desk review against [the acceptance examples](../../02-system-analysis/Business-Requirements-and-User-Stories.md) and Assignment.docx images 7–8. The context diagram describes the proposed service. The [paper process](../as-is/README.md) treats the staff roles as assumptions.

| Scenario | What the arrows show | What remains open |
| --- | --- | --- |
| KAN-4 and KAN-7 · Failed match or ID check | Counter staff receive the result and tell the customer. The customer has no direct system connection. | Confirm acceptable evidence. A failed match must clear prior details and prevent completion. |
| KAN-8 · One unit supplied from ten | Staff confirm supply and receive the result and warning. Inventory staff can check the balance. | Expect nine units at this store. Check retries and other stores in the sequence model. |
| KAN-10 · Manager investigates a supply | The manager sends date, customer and medicine filters and receives completed prescriptions and quantities. | Confirm permitted stores and how corrections appear. Exclude unrelated clinical history. |

**Decision** — Retain the current boundary for team discussion. Its eight directed connections cover these exchanges. The diagram cannot establish transaction order or access controls. Confirm the source of the prescription and the staff role split before accepting the model. Peer review is pending.
