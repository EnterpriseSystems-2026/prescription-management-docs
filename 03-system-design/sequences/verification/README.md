# KAN-33 · Record a required ID check

A verified customer match and product-specific ID evidence are separate. Only Counter Staff at the assigned store can record the outcome. No administrator override. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-33-Verification.drawio) · [Jira subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-33) · [Parent story KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7)

Counter staff match the customer for every request. For a flagged medicine they also compare the date of birth (DOB) on the evidence with the recorded DOB. A pass lets staff review the request. Only [KAN-31](../confirmation/README.md) can complete supply.

Read each page from top to bottom. Dashed dividers separate alternatives. The screen numbers refer to [KAN-22](../../wireframes/README.md). The examples use fictional records.

## 01 · When to prompt · AC1

![M101 opens Pending ID on screen 03. M102 goes straight to review after the customer match.](KAN-33-Verification-Prompt.png)

Select C001 at Store A with a valid quantity and sufficient usable stock. The API checks the active assignment and the current medicine rule. For M101, screen 03 shows **Pending ID** and asks staff to compare the birth dates. Confirmation remains blocked. Repeat with M102 and the app opens screen 04 without a product DOB decision. Neither path reserves stock.

## 02 · What the staff decision changes · AC2

![An unanswered check blocks direct confirmation. A pass opens review. Failed or unavailable evidence ends the request.](KAN-33-Verification-Decision.png)

Start each case with R101 at revision 2 in Pending ID. The direct call represents an attempt to bypass the screen.

| Staff action | Saved product check | What happens next |
| --- | --- | --- |
| Leave the prompt unanswered | None | Remain Pending ID. Reject direct confirmation. |
| Confirm matching DOB | Pass | Ready. Review on screen 04. |
| Report a mismatch | Fail | Refused. Show screen 09 and block confirmation. |
| Explicitly report unavailable evidence | Unavailable | Refused. Show screen 09 and block confirmation. |

The API verifies the staff assignment, store, pending state and expected revision before saving the decision and state together. Record the [Verification fields](../../erd/Data-dictionary.md#verification) including the request, revision, check type, assignment, decision time and outcome. Keep no document number or image. A failed save cannot grant approval. Reload the saved state before proceeding.

Refusal ends this attempt. Clear the customer from the counter display after showing the reason. No verification path creates a receipt, stock movement or medication history entry.

## 03 · What invalidates a pass · AC3

![Editing R101 creates revision 3 and rejects an old confirmation. Changing customer or store opens R102 without inherited checks.](KAN-33-Verification-Revision.png)

Start with a pass for R101 revision 2 before supply. Change the quantity or choose another flagged medicine. Keep the old decision for audit, return to Draft at revision 3 and repeat the customer match and eligibility checks. A valid flagged line needs new evidence. A valid unflagged replacement skips only the product check.

Try confirming revision 2 from a stale tab, then try submitting an old decision. Reject both without changing revision 3. Even a caller sending revision 3 cannot confirm until the required current pass exists. Changing customer or store starts a separate request after access checks. R102 cannot use R101's decisions.

## KAN-33 review against stock availability

Four pages cover the KAN-7 decisions and recovery. M102 bypasses the additional DOB prompt only. An unanswered M101 prompt keeps confirmation blocked. Fail and Unavailable both end the attempt. A pass is valid only for the request and revision checked.

The opening example assumes enough usable stock. The [KAN-32 batch calculation](../availability/README.md) shows why a request for eleven M101 at A fails even with fifteen units on the shelf. Keep that request in Draft for correction. An inventory lookup cannot approve a customer, and a passed ID check cannot reserve stock. Recheck availability at confirmation. The existing diagrams preserve these boundaries.

## Basis and review

[US04 and R05](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us04--record-a-required-id-check) and [UC04](../../use-cases/README.md#uc04) define the checks. The sequence follows the [KAN-16 gateways](../../to-be/README.md), [KAN-23 states](../../lifecycle/README.md) and [KAN-24 responsibilities](../../domain/README.md).

The [source register](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies Assignment.docx images 7–8 as working case material. The DOB alert supports fraud prevention. The response to unavailable evidence is a proposed rule. The Bizagi examples in images 3, 6–10 and 12–13 guide the handoffs and decisions through KAN-16. This UML view adds interaction detail to the process model.

**Team review pending.** Ask a reviewer to demonstrate the difference between silence and unavailable evidence, then explain why the old pass fails after an edit. Confirm acceptable evidence, the refusal policy and the current brief. Record actual feedback and the resulting decision on KAN-33 with KAN-7.

To edit, open the raw draw.io file from your device. Export the Prompt, Decision and Revision pages to their corresponding PNG files after changes.

## Current customer evidence

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification) · Recheck the encounter, live assignment, revision and customer identity version under lock. A customer recheck shares the five-attempt rolling minute with initial matching. Product DOB evidence is separate. A terminal outcome clears processing authority while preserving the audit trail.

## 04 · Verification recovery

![Status check distinguishes an unresolved writer, a committed decision and a confirmed rollback.](KAN-33-Verification-Recovery.png)

On first selection bind a server-revalidated match to revision 2. A current identical edit changes nothing. For a new product decision lock the request and require pendingId and the expected revision. Save the event, state, binding and required audit together. A competing pass or failure cannot overwrite the winner.

A changed identity or conflicting medicine rule blocks progress. Check the original request before cancellation. GET returns a minimal authorised result even after a refusal clears the binding. A timeout is inconclusive. Hold new actions on savePending or outcomeUnknown. Only confirmed rollback with no writer outstanding permits revalidation. Never reopen a committed refusal.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
