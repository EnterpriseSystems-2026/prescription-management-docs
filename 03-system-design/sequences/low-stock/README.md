# KAN-34 · Display a low-stock warning

The demonstration threshold stays below ten. Limit warnings to the active authorised store and medicine. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-34-Low-Stock.drawio) · [Jira subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-34) · [Parent story KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9)

**Ten usable units at Store A produce no alert. Confirming one unit leaves nine, so the warning appears alongside the receipt.** Store B still has 24. The warning helps staff spot low stock. Whether the next request can proceed depends on how many units it needs.

The pages expand [UC06](../../use-cases/README.md#uc06) for [US06, R06 and BR5](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us06--display-a-stock-warning). Follow the arrows down each page. Dashed dividers separate independent alternatives.

## 01 · Inventory lookup · AC1

![A verified lookup returns a warning at nine or zero, no warning at ten or eleven, and no quantity on failure.](KAN-34-Low-Stock-Threshold.png)

On [screen 06](../../wireframes/KAN-22-HCI-Inventory.png), staff select one store and medicine. [KAN-32](../availability/README.md) supplies the authorised batch results. The API uses [StockPolicy](../../domain/README.md) to evaluate the total usable quantity once for that selection. The web app displays the returned decision.

| Verified usable units | Expected display for M101 at A |
| ---: | --- |
| 11 | Show 11 without a warning. |
| 10 | Show 10 without a warning, even if individual batches hold fewer than ten. |
| 9 | **Low stock · Store A · M101 · 9 usable units** |
| 0 | **Low stock · Store A · M101 · 0 usable units** |

At nine, an eligible request for one can still proceed. At zero, any positive request exceeds availability. An unknown medicine, access denial or retrieval failure gives no reliable balance. Clear stale results and show the applicable correction, denial or retry action.

## 02 · Confirmation crosses the threshold · AC2

![A confirmed deduction changes A from ten to nine. The P101 response includes the warning, which appears on the receipt without a refresh.](KAN-34-Low-Stock-Confirmation.png)

Start on 15 January 2027 with R101 revision 2 ready to confirm. The reference frame reuses [KAN-31 page 01](../confirmation/KAN-31-Confirmation-Success.png). After commit, A1 has three and A2 has six. Expired A0 still holds five, so using the physical count of fourteen would hide the warning.

The confirmation response carries P101, Store A, M101, nine usable units and the low-stock flag together. [Screen 05](../../wireframes/KAN-22-HCI-Receipt.png) shows the text warning with the receipt in the same update. Staff need no extra lookup. Colour may reinforce the message, but the words and number convey the result on their own.

A rollback leaves the opening ten unchanged. A timeout leaves the outcome uncertain. Follow [KAN-31 recovery](../confirmation/KAN-31-Confirmation-Recovery.png) with the same request reference. If a current balance is needed later, use a fresh authorised lookup because another supply may have occurred since the receipt.

## 03 · Clear an earlier warning · AC2 and AC3

![Switching to B at 24 clears the A warning. A later lookup at A with ten usable units also removes the previous warning.](KAN-34-Low-Stock-Refresh.png)

Start each walkthrough with a warning for A at nine.

1. **Switch to B.** Clear A’s rows and warning immediately. Display B1 with 24 usable units after authorisation. A delayed reply for A must not restore its warning over B.
2. **Look up A again after its balance changes.** Use a separate example where A now has ten usable units. Replace the displayed nine with ten and remove the warning. The lookup itself adds no units.

## KAN-34 review

The KAN-9 walkthrough agrees with KAN-31 and KAN-32. At ten usable units A has no warning. After P101 commits, nine triggers text on the receipt. Zero is a valid shortage, whereas a failed read supplies no balance. Switching to B at 24 or reloading A at ten clears the earlier message. No change to the sequence is needed. The inline presentation remains open for team review.

## Evidence and open decisions

The [assignment guide](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies Assignment.docx images 7–8 as working case material. R06 gives the below-ten threshold. The Bizagi lecture examples in images 3, 6–10 and 12–13 inform the decisions and handoffs in [KAN-16](../../to-be/README.md). This UML view explains when the app receives and displays the result.

Use the agreed per-store, per-medicine usable total including expiry day. Confirm whether the current brief requires a pop-up. Ask the frontend reviewer to walk through all four boundary values, the receipt and both clearing cases without relying on colour. Record actual feedback and the decision on KAN-34 with KAN-9. Peer review and runtime tests remain pending.

To edit, open the raw draw.io file from your device. Export Threshold, Confirmation and Refresh to the corresponding PNG files after revisions.

[KAN-6 decisions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Both GET views share the same warning for 0–9 usable units. A known medicine without local rows gives zero. An unknown medicine or failed lookup carries no warning.
