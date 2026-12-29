# KAN-23 · Prescription lifecycle

A completed request counts once. There is no repeat or partial state. Recheck Counter authority before completion and recovery. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-23) · [Editable two-page draw.io file](KAN-23-Lifecycle.drawio) · [KAN-20 walkthrough](../use-cases/README.md#kan-20-walkthrough)

The model follows **one store request** from a verified customer match to completion, refusal or cancellation. A completed supply counts as a reportable prescription. If the store must manage a prescriber-issued authorisation, its validity, permitted repeats and remaining quantity need a separate lifecycle.

## 01 · Request state

![Draft can proceed through Pending ID or directly to Ready. Only Ready can complete. The three open states share a cancellation exit.](KAN-23-Lifecycle-Request.png)

Read each label as **event [condition] / effect**. The filled circle marks entry. The outer box groups open states and shares the cancellation rule. Final markers close this attempt while retaining its record. Only the six named business states appear in [Request.state](../erd/Data-dictionary.md#request). Open request is a grouping.

| From | Event and condition | Result and evidence |
| --- | --- | --- |
| Before entry | Active customer matched at an authorised store | Open Draft with a stable request ID. A mismatch or unknown customer opens nothing. |
| Draft | Validate an eligible item and positive whole quantity within usable stock | M101 requires evidence and enters Pending ID. M102 bypasses the extra check and enters Ready. Invalid input stays in Draft with a correction message. |
| Pending ID | No decision yet | Remain pending. Direct confirmation cannot bypass the prompt. |
| Pending ID | Current evidence passes | Record the staff assignment, request revision, outcome and time. Enter Ready. |
| Pending ID | Evidence fails or staff record it as unavailable | Record the decision and enter Refused. Store no ID image. No receipt, movement or medication history entry follows. |
| Pending ID or Ready | Change item or quantity | Return to Draft, increment the revision and invalidate earlier checks. Keep old outcomes for audit. Reconfirm customer details and apply the current product rule. |
| Any open state | Staff cancel before commitment with no unresolved save | Enter Cancelled without a deduction. Switching customer or store requires a new matched request. |
| Ready | Confirm the same revision with current access, registration, checks and sufficient usable stock | Commit the receipt, line allocations, batch balances and Completed state together. Freeze the lines. Show the reference and any warning. |
| Ready | Shortage or confirmed rollback | No completion or partial movement. Ready remains the last saved state. Recheck availability before retrying. Editing returns to Draft. |
| Completed | Authorised retry of the same request | Retrieve the original receipt. No state transition, duplicate history or new movement. |

**Rule change while Ready.** If a previously unflagged medicine now requires DOB evidence, reject confirmation. With no outstanding save, cancel the old request and open a new matched draft under the current rule. Do not silently mark the old check as passed. This agreed route uses the existing cancellation exit. A changed customer or store also needs a fresh request. Resolve any uncertain save first.

**Guards at confirmation.** Ready is an earlier eligibility decision. It reserves no stock. Reject a stale revision, expired assignment or newly required check even on direct submission. A rejected stale call cannot overwrite a newer revision. Refused and Cancelled cannot be reopened. A correction after completion needs an agreed process.

## 02 · Recovery after confirmation

![The staff screen awaits a reply. A timeout triggers a status check. Staff must distinguish a recovered receipt from a confirmed failure.](KAN-23-Lifecycle-Recovery.png)

A timeout changes what staff know. The database may already contain the receipt. Keep R101 on [screen 08](../wireframes/KAN-22-HCI-Recovery.png) and check its status under the current user's store permissions. The server must distinguish an outstanding operation from a definitive failure. A missing receipt during an in-flight save, a denied lookup or another timeout cannot establish rollback.

- **Committed** — Display the original P101. Check whether handover already happened before acting. The receipt records the supply decision only.
- **Definitive failure** — Display the reason and return for revalidation. Do not reuse an obsolete approval or silently resubmit.
- **Unresolved** — Keep confirmation, cancellation and handover blocked. Escalate with R101. Do not open a replacement request.

The final markers here end a screen interaction. They do not introduce extra request states. The team still needs to agree how the API signals that an operation has definitively finished and who handles prolonged uncertainty.

## Walkthroughs for review

| Scenario | Expected trace | Check against related work |
| --- | --- | --- |
| Required ID unavailable | Draft → Pending ID → Refused | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) and [UC04](../use-cases/README.md#uc04). Compare this explicit outcome with an unanswered prompt that remains pending. |
| Verified M101 quantity changes | Draft → Pending ID → Ready → Draft → Pending ID | Try the old revision directly. It must fail. A new pass is required before Ready. With unflagged M102, repeat the customer check but skip extra DOB evidence. |
| Lost response after save | Ready → Completed while the screen moves from Awaiting reply to Checking status | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) and [UC05](../use-cases/README.md#uc05). Recover P101 once. A falls from ten to nine and shows a warning. B stays at 24. No second deduction. |
| Two requests for the last unit | One Ready request completes. The other encounters a shortage. | One receipt and one movement. Zero units remain. The losing request may be edited or cancelled. A unique request key alone cannot prevent competing deductions. |
| Failure after a batch update | Ready remains unchanged after rollback | Restore all opening quantities. No committed receipt, history or movement. Confirm failure before allowing revalidation. |

## KAN-23 walkthrough

The request and recovery pages answer different questions. The first records what happened to the request. The second records what staff know about the confirmation. Retain both views and the six business states in the dictionary.

| Case | Decision carried into [KAN-24](../domain/README.md) |
| --- | --- |
| Staff have not answered the prompt | Keep Pending ID. Only an explicit failed or unavailable decision leads to Refused. |
| Staff change an approved quantity | Request increments the revision and returns to Draft. Verification retains the earlier pass but cannot authorise the new revision. |
| Two requests compete for the final unit | Ready reserves nothing. SupplyConfirmation rechecks the batch before committing. A losing attempt stays uncompleted. |
| A reply is lost after commit | Recovery can read the existing receipt while the request remains Completed. The screen cannot infer a rollback or physical handover. |

The desk review checked 13 request and nine recovery transitions. [KAN-31](../sequences/confirmation/README.md) agrees on revision checks, completion at commit, contention and recovery using the same reference. Runtime behaviour and team acceptance remain unverified.

## Sources and review limits

Assignment.docx images 7–8 supply the working registration, ID, inventory and warning requirements. The event and decision examples in bizagi-Model.docx images 6–13 inform the [KAN-16 process](../to-be/README.md). This UML view follows one record across those activities. The cancellation, retry and revision policies are project proposals drawn from the [lifecycle and BR1–BR6](../../02-system-analysis/Business-Requirements-and-User-Stories.md#request-lifecycle). See the [coursework source register](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) for the limits of the older extracts.

The [KAN-33 sequence](../sequences/verification/README.md) preserves Pending ID until a decision and ties each outcome to the current revision. An old pass cannot authorise an edited request. Ask the frontend lead to walk through the first three cases with screens 03, 04, 05, 08 and 09. Record actual feedback and the resulting decision before acceptance.

To edit, download the raw draw.io file and open it from your device. Export both tabs under the existing PNG names after changes.

## KAN-7 · Product ID verification

The first selection revalidates the initial match and binds revision 2. An amendment from Pending ID or Ready creates a fresh Draft revision and clears the binding. If customer identity changes or the live flag conflicts with saved eligibility, stop. Reconcile first, cancel the open attempt safely, then match afresh. A change of stock alone requires an availability check. See [verification recovery](../sequences/verification/README.md#04--verification-recovery) for the Sprint 1 status path.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
