# KAN-7 · Product ID verification

[Story](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) · [KAN-63 backend](https://enterprisesystems-2026.atlassian.net/browse/KAN-63) · [KAN-65 database](https://enterprisesystems-2026.atlassian.net/browse/KAN-65) · [KAN-66 acceptance](https://enterprisesystems-2026.atlassian.net/browse/KAN-66)

**Sprint 1 · US04 · R05 · 3 points shared across subtasks · 29 December 2026**

Refinement only. All ID01–18 checks below are planned and unrun. KAN-4 and KAN-6 have verified backend components. Both Jira dependencies remain open. Confirm a backend-only handoff before implementation. KAN-64 owns the prompt and KAN-66 owns independent acceptance. Direct confirmation bypass belongs to KAN-8 AC8 in Sprint 2.

## What the check means

The [assignment guide](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/f46aabd42935cc69268f4ec318afdead7a36e4e0/01-project-management/COMP70047-Assignment-Guide.md) requires a prompt for products that need date-of-birth evidence. The [verification sequence](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/f46aabd42935cc69268f4ec318afdead7a36e4e0/03-system-design/sequences/verification/README.md) and [request lifecycle](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/f46aabd42935cc69268f4ec318afdead7a36e4e0/03-system-design/lifecycle/README.md) define the project behaviour below. A customer match establishes whose record is in use. For a flagged medicine, Counter Staff also compare the DOB on evidence with the registered DOB and record the result. No age threshold, document scan or administrator override is part of this story.

| Acceptance | Trigger at the authorised store | Saved result and next action |
| --- | --- | --- |
| AC1 | Matched C001, empty draft revision 1, select one usable M101 | Revision 2, pendingId / productDob. No product decision yet. |
| AC1 | Same starting point on a separate request, select M102 | Revision 2, ready / confirm. No product event. |
| AC2 | No answer on M101 | Stay pendingId. Never infer unavailable from silence or a timeout. |
| AC2 | Explicit pass on pending M101 | Retain the product decision at revision 2, ready / confirm. |
| AC2 | Explicit fail or unavailable | Retain the actual outcome at revision 2, refused / stop. End processing authority. |
| AC3 | Replace a selected medicine or change quantity before supply | Advance once, draft / matchAgain. Prior checks remain historical. On successful rematch evaluate the new line again. |
| AC3 | Customer or store changes | Start a separate request after authorisation and matching. No inherited decision. |

Ready means eligible for later review. No KAN-7 path reserves or deducts stock, issues a receipt, creates a completion or adds medication history.

## Four decisions for team approval

These recommendations address implementation choices within the published contract. They have not been approved.

1. **D1 · One current line and edits.** Let KAN-63 own the missing PATCH. Prefer a unique request_id for the one-line release after checking existing data and KAN-8 compatibility. The current pair key permits two different medicines. A service-only alternative needs a locked parent and a cardinality check on every writer. Reject ambiguous existing rows without deleting them. Treat an identical repeat at the current revision as a no-op after authority checks. Reject a stale expectedRevision even if its payload matches.
2. **D2 · Evidence and revision two.** Keep the existing append-only verification events. On first selection, validate the active revision-one customer evidence and unchanged identity under lock. Record a server-derived customerMatch event for revision two and rebind the slot atomically. Distinguish this revalidation from fresh staff input in the audit. A bare revision change would break the evidence binding. If policy requires fresh answers instead, revise the first-selection contract before implementation. Keep productDob separate and store only the staff decision and existing metadata.
3. **D3 · Invalidation and rule changes.** Clear the encounter binding on genuine later edits, preserve the lookup generation discipline and require fresh customer answers at the new revision. Never copy a product pass. If the live rule changes while pending, reject the obsolete decision with 409 ruleChanged. Define the permitted rematch or restart route before accepting another decision. Do not silently convert a pending check to a pass.
4. **D4 · Competing decisions and recovery.** Serialize writers on the request and allow only one pending-to-outcome transition per revision. Use the current state as well as revision because a decision need not increment revision. Reject a second decision without appending another outcome. Prefer a transaction guard over a blanket unique key on verification type, which would prevent repeat customer checks. Agree how staff recover a lost response before enabling retries. The existing status and receipt GET is assigned to KAN-8. Do not claim that recovery route is available in Sprint 1.

## KAN-63 · Backend and contract

Follow the [OpenAPI contract](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/f46aabd42935cc69268f4ec318afdead7a36e4e0/03-system-design/contracts/openapi.yaml). The [current handler](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/cedc39ffdaec17dbbb21178e0aec1af0be4c753b/src/PrescriptionManagement.Api/Authentication/CustomerEndpoints.cs) accepts only customerMatch on the shared verification route. The [current flow](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/cedc39ffdaec17dbbb21178e0aec1af0be4c753b/src/PrescriptionManagement.Api/Authentication/CustomerFlow.cs) returns an empty line and assumes an empty draft. Extend both behaviours when implementation is approved. Reuse the workspace guard and the [store stock calculation](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/cedc39ffdaec17dbbb21178e0aec1af0be4c753b/src/PrescriptionManagement.Api/Authentication/StockEndpoints.cs). Do not make a loopback HTTP call.

| Operation under /api/v1/prescriptions/{requestId} | Body | Expected response |
| --- | --- | --- |
| PATCH | `{"expectedRevision":1,"medicineId":"M101","units":1}` | 200 Request with current line, revision 2, pendingId and productDob |
| POST /verifications | `{"expectedRevision":2,"type":"productDob","outcome":"pass"}` | 200 Request at revision 2, ready and confirm |
| POST /verifications | Same shape with fail or unavailable, each on a fresh pending request | 200 Request, refused and stop. This is a saved decision. |
| POST /verifications | Existing type customerMatch with expectedRevision, name and birthDate | Recheck the request customer using current lookup generation. Return the saved line and the next step determined by the current flag. |

Return requestId, customerId, storeId, revision, state, line and next. Include receipt with a null value until completion. Client input cannot select an actor, store, state, DOB flag, verification ID or server time. Reject extra properties. For a product decision accept only the three documented fields. Never accept document numbers, images or a client-declared customer pass.

### Processing and access

1. Require HTTPS, session cookie, trusted Origin, CSRF proof and positive X-Context-Version. Resolve the current Counter assignment and original store from persisted data. Inventory, Manager and System Administrator cannot edit or record a decision. Deny out-of-scope access before revealing product, customer or request details.
2. Recheck the session, grant, request ownership, state and expected revision under the existing lock order. For edits and product decisions require the matching live encounter, successful customerMatch, session context and unchanged identity_version. A rematch after clearance must be possible using the authorised request and fresh answers. It must never depend on the cleared slot being bound.
3. On selection validate one integer quantity from 1 through 2,147,483,647, catalogue membership and sufficient usable stock at the original store. Include expiry day in the store calendar. Read dob_check on the server and re-evaluate it on rematch and product decision. A low-stock warning alone does not refuse supply.
4. Persist the line or outcome, request state, encounter change and required success audit together. A refusal is a committed business result. Clear its binding. Preserve KAN-4's separately committed pre-clearance for new customer lookups and shared five attempts per staff member per rolling minute. A product decision is a distinct operation. Do not consume a customer lookup merely to record it.
5. Use no-store responses and redacted problems with a correlation reference. Audit actor, effective role, store, request reference, revision, action, time and safe result. Keep answers, document data, session tokens and raw payloads out of logs. Verify how to represent revision in the existing audit fields before adding columns.

| Failure family | Contract expectation |
| --- | --- |
| Invalid shape or context header, absent session, forbidden operation | 400, 401 or 403 respectively. No change to another encounter. |
| Missing resource within scope | 404. Do not reveal foreign resource existence. |
| Stale revision or workspace, closed state, not ready, insufficient stock or changed rule | 409. No partial edit or decision. A closed encounter may fail authority checks first. |
| Invalid quantity or field value | 422 for semantic input errors. Distinguish malformed transport. |
| Customer lookup limit | 429 on the customer path. A blocked lookup cannot restore an earlier match. |
| Storage or required audit failure | 503. Withhold approval. Roll back failed writes. If commit is uncertain, reconcile before retry. |

## KAN-65 · Persistence review before migrations

[Request and evidence mappings](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/cedc39ffdaec17dbbb21178e0aec1af0be4c753b/src/PrescriptionManagement.Api/Persistence/CustomerMappings.cs) · [Line mappings](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/cedc39ffdaec17dbbb21178e0aec1af0be4c753b/src/PrescriptionManagement.Api/Persistence/MedicationMappings.cs) · [Data dictionary](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/f46aabd42935cc69268f4ec318afdead7a36e4e0/03-system-design/erd/Data-dictionary.md)

| Existing data | Reuse and integrity check |
| --- | --- |
| prescription_requests | Resolve store via opened_by assignment. Reuse state constraint, positive revision and EF concurrency token. Guard against overflow and concurrent same-revision decisions. |
| request_items | Reuse item_id, request_id, medicine_id and positive units. The unique pair (request_id, medicine_id) does not enforce one line. Keep usable_after and medicine_name_snapshot null until completion. Resolve D1 before changing the key. |
| medicines and stock_batches | Read current dob_check and eligible quantities. Keep both read-only for this workflow. |
| verifications | Reuse event_id, request_id, revision, check_type, checked_by assignment, checked_at and outcome. Preserve pass, fail and unavailable. Inspect the request/revision/type/time/event index. Foreign keys alone do not prove a valid pending state. |
| session_encounters and customers | The composite evidence reference binds verification, request, revision and assignment. Validate customerMatch type, pass, context, generation and identity_version in the service. Never bind the slot to productDob. |
| audit_events | Retain a safe trace for allowed and refused operations. Correlate the transaction with the verification event without retaining the original document. |

The [database runbook](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/main/README.md) records SELECT-only access to request_items. Inspect effective grants first. Plan only the required insert columns and updates to medicine_id and units, plus narrowly scoped request state, revision and timestamp changes where missing. Preserve insert-only evidence and audit writes, existing encounter rights and read-only stock. Test forbidden deletes, snapshot writes, ownership changes and event rewrites using the runtime login.

Check for multi-line requests before any proposed unique key migration. Stop on conflicts and report counts. Keep any justified EF migration and snapshot in the API repository. Use a disposable MySQL 8.4 database for fresh installation, upgrade, repeat application, constraint checks and rollback rehearsal. If no schema change is needed, document the enforced invariant and prove it under concurrency. No migration, grant change or seed is authorised by this plan.

## Planned verification matrix · ID01–18

Use fictional C001, authorised Counter S001 at A, separate fresh requests for terminal branches and the fixed 15 January 2027 store date in disposable tests. A/M101 has 10 usable units, A/M102 has 12, A/M104 is expired-only and A/M105 has zero. Compare stock at both A and B before and after. Record HTTP status, state, next, revision, line, encounter, evidence count and audit result. Never record actual ID data.

| Case | Exercise | Required evidence |
| --- | --- | --- |
| ID01 · AC1 | First select one M101 | Revision 2 pendingId, current match bound, one line, no product event. |
| ID02 · AC1 | First select M102 and attempt a product decision | Ready without a prompt. Reject the extra decision with no product event. |
| ID03 · AC2 | Leave M101 unanswered, then record pass | No event until submission. One pass, ready at the same revision. |
| ID04 · AC2 | Submit fail and unavailable on separate pending requests | Each returns refused with its own retained outcome and cleared binding. No completion. |
| ID05 · AC3 | After pass change units from 1 to 2 | Revision 3 draft. Preserve revision 2 events. Rematch before a new product decision. |
| ID06 · AC3 | Replace M101 with M102, then reverse on a fresh case | One line only. After rematch M102 skips the prompt and M101 requires fresh evidence. |
| ID07 · AC3 | Change customer or store, invalidate identity or switch workspace | No inherited authority. Stale tab and prior session cannot submit evidence. |
| ID08 · AC1 | Request 10 then 11 units of M101 on separate drafts, try M104, M105 and M999 | Exact balance accepted. Excess, expired and zero stock rejected. Unknown product distinguished. No failed edit mutates the draft. |
| ID09 · Contract | Omit revision, submit zero units, invalid outcome, forged actor, extra document field or unknown type | Redacted 400 or 422 according to shape versus semantics. No decision saved. |
| ID10 · Access | Exercise all four roles, foreign request, expired session, revoked grant, wrong Origin and missing CSRF | Only current authorised Counter succeeds. No leakage across stores. |
| ID11 · AC3 | Submit stale edits, replay a passed decision or try to reopen a terminal request | Reject each attempt. No replacement outcome or revision regression. |
| ID12 · Recovery | Race two edits, then race pass against fail on a separate request | One committed transition in each pair. Losing writer cannot overwrite evidence. |
| ID13 · Rule | Change dob_check between selection and decision | Re-read the catalogue, refuse the obsolete decision and verify the agreed D3 recovery. |
| ID14 · Failure | Inject audit failure, storage rollback and lost response separately | No success before commit. Rollback leaves no partial line or pass. Lost response requires reconciliation. |
| ID15 · Database | Attempt a second distinct medicine, orphan keys, nonpositive units, malformed outcome and evidence rewrites | Prove D1 at the chosen layer. Verify constraints and runtime write denials separately. |
| ID16 · Customer | Exhaust the shared customer limit during rematches and deliver a late earlier result | 429 on the excess lookup, no restored binding and no product event. |
| ID17 · Audit | Compare request, assignment, time and revision against each outcome and safe audit reference | No raw evidence, answers, tokens or clinical payload in diagnostics. No-store on success and errors. |
| ID18 · Deployment | Rehearse current-schema upgrade and least-privilege access, then compare all original rows and migration history | No unintended data changes. Verify repeatability, clean up owned test resources and document any migration decision. |

**Exit criteria.** Resolve D1–D4 and the backend handoff, then review KAN-65 before KAN-63. KAN-66 independently checks AC1–3 with KAN-64. Carry missing, failed, unavailable and stale evidence bypass attempts to KAN-8 AC8. A passing backend suite alone cannot demonstrate the visible prompt required by R05.
