# KAN-16 · Proposed prescription process

Use the active Counter assignment for supply and explicit reporting authority for the manager journey. The administrator cannot override a failed check. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

[Editable two-page draw.io file](KAN-16-TO-BE.drawio) · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-16) · [Paper process review](../as-is/README.md#kan-18-walkthrough)

## 1 · Counter request

![Supply process with separate exits for a failed match, refused ID, cancellation, shortage, failed save and successful handover.](KAN-16-TO-BE-Supply.png)

The paper example has two entries that can disagree. The proposed system saves a completed supply and its stock deduction together. Staff check the returned reference before handing over the medicine. A separate stock clerk is unnecessary for the balance check in this model. Staff still need to confirm that the recorded quantity matches the shelf.

| Walkthrough | Expected result |
| --- | --- |
| KAN-4 · The customer record is inactive or details differ. | Clear previous details and block the request. No stock changes. |
| [KAN-7 · Product ID check](../sequences/verification/README.md) | Prompt for M101. An unanswered prompt stays pending. A recorded failure or unavailable evidence ends the attempt. M102 skips the extra prompt. Changing customer, store, item or quantity invalidates prior approval. |
| KAN-8 · The customer withdraws before confirmation. | Cancel without a completion or deduction. The page shows cancellation at the final decision. Earlier withdrawal during entry or pending ID has the same effect. |
| KAN-8 · Two requests compete for the last usable unit. | Recheck eligible batches at confirmation. Only one request can succeed. Explain the shortage to the other customer without a partial deduction. |
| KAN-8 · Saving fails or the reply is lost. | A known failure leaves neither entry. An unknown outcome requires a status check using the same request reference. Never hand over on an uncertain result. |
| KAN-9 · Store A supplies one unit from ten. Store B has 24. | Show nine and a text warning at A. B stays at 24. A warning below ten still allows supply if enough usable units remain. Show the same rule on lookup. |

**Open decision** — If the customer leaves after the system saves the transaction but before handover, who authorises a correction? The team needs to agree how to reconcile the reference, physical count and audit record. Pre-confirmation cancellation cannot resolve this case.

**Reading the gateways.** Validation holds invalid input for correction or cancellation before the ID gateway. A pending prompt has no outgoing decision until staff answer. The confirmed-failure exit requires a known failed save. A timeout leaves the screen in [recovery](../lifecycle/README.md) until the outcome is established. An end event closes this counter interaction and does not by itself change the stored request state.

## 2 · Manager enquiry

![Manager starts an independent report. Access denial, invalid filters, no rows and reviewed results have separate endpoints.](KAN-16-TO-BE-Reporting.png)

KAN-10 starts when a manager requests a report. Check store permissions and date order before searching. Clear old rows on denial or invalid input. A valid search with no results shows zero. For a successful search, compare unique completion references and quantities using the active date, customer and item filters. Exclude unrelated clinical details. Running a report cannot alter stock.

## KAN-16 walkthrough

**Draft 02.** The counter starts in an authorised store. Staff submit ID, name and birth date. The API checks registration and compares the supplied details before releasing the profile. Only the matched path enters item selection. The customer message summarises the visit. Staff request DOB evidence only when the item rule requires it.

The item check includes a correction step on screen 03. Unknown items, non-positive or fractional units and insufficient availability keep the request on that screen until corrected or cancelled. Only valid input reaches the ID gateway. Staff can still cancel before confirmation. A shortage at the later save means availability changed since the check. It ends this confirmation attempt without a deduction. Staff may revise the uncompleted request and revalidate it.

The save result is the system's decision. A lost response is a separate problem for the user. Follow [screen 08](../wireframes/KAN-22-HCI-Recovery.png) until a definitive result is known. A failed save and a missing reply require different actions.

The supply page has ten paths to six outcomes. Failed customer matching and failed ID each end once. After the ID branches rejoin, either branch can lead to cancellation, shortage, a failed save or supply. Only the two saved paths reach handover. The counter team owns the ID decision and handover. The system checks the rule and commits the records.

Reporting has its own start and four outcomes. Denial stops before the query. Invalid filters stop before a search, whereas a valid empty search displays zero. Neither route should leave old results visible. Only a successful search with rows reaches reconciliation.

**Review decision** — Retain both pages as the basis for [KAN-19](../architecture/README.md). The model separates a low-stock warning from a blocking shortage. It shows timeout recovery as a note and cancellation at the final decision. Check earlier cancellation and recovery by reference in the detailed interaction models. A saved supply followed by an interrupted handover still needs an agreed correction procedure. Team review is pending.

## Evidence and review

- **Assignment.docx, images 7–8 and 12/18** give the working case, product-specific ID rule, warning below ten, report filters and BPMN requirement. Check these older extracts against the current brief.
- **bizagi-Model.docx, images 3, 6–10 and 12–13** guide the pools, lanes, exclusive decisions, directed flows and terminal events. The customer is a separate participant. Solid arrows stay inside the store. Each page has its own start.
- **[Project requirements, BR1–BR5 and US01–US07](../../02-system-analysis/Business-Requirements-and-User-Stories.md)** supply the proposed transaction, retry and access rules. These examples describe intended behaviour. Implementation tests and peer review remain pending.

Download the raw draw.io file and choose **File → Open From → Device**. Use the **01 Supply** and **02 Reporting** tabs. Export both pages individually after edits. Record the team's response on KAN-16 before acceptance.
