# KAN-15 · Three project decisions

[KAN-36 · Staff sign-in, authorisation and audit](access/README.md)

The team agreed the following scope for the Drugs 4U classroom prototype. The case in Assignment.docx, images 7–8, describes the service. The technology choice and role boundaries are team decisions. The [course evidence](../01-project-management/COMP70047-Assignment-Guide.md) includes an older brief, so lecturer approval remains outstanding.

## 1 · Technology pending lecturer approval

Use Next.js with TypeScript for the staff web app, ASP.NET Core on .NET 10 for the API, EF Core 10 Code First and MySQL 8.4. Only the API accesses the database. Plan two Azure App Service apps and Azure Database for MySQL Flexible Server. Keep a reproducible local rehearsal with synthetic data.

The project lead must confirm whether the current cohort may depart from PHP/HTML, MySQL 9.2 and Abyss localhost. The local rehearsal alone does not meet a mandatory Abyss requirement. Before committing, check the database provider, runtimes, region, quota and student credit. If permission is refused, revise the architecture, deployment and delivery plans before implementing. See [KAN-25](deployment/README.md).

## 2 · What counts as one prescription

A store request becomes one reportable prescription when the confirmation transaction commits. A reference identifies that completion. Count distinct completed references by completion date and sum only matching line quantities. A line split across two batches still counts once. Drafts, failed checks, refusals and cancellations add neither supply history nor completed totals.

The prototype starts with one positive whole-unit line. All lines must be supplied together. Only Ready can complete. Recheck authority, customer match, current revision, product-specific ID and eligible stock. Save the supply, movements and original balance together. A lost reply is a status enquiry against the same request. A retry returns the original receipt without another deduction. Physical handover remains a separate staff check.

Clinical authority is external. Prescriber records, issued prescription validity, repeat entitlement and partial dispensing are future work. A repeat entitlement would require issued lines and a remaining allowance across collections. A confirmation retry is never a new collection. This keeps the seven stories tied to R01–R06 while leaving the additional model explicit.

## 3 · Staff access across stores

[Edit both pages in draw.io](access/KAN-15-Access.drawio) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

![Scope and limits of the four authenticated roles](access/KAN-15-Access-Authority.png)

Only staff sign in. There is no Guest role or customer login. Customers participate at the counter. The three project team positions confer no application privileges.

| Action | Counter Staff | Inventory Staff | Manager | System Administrator |
|---|---|---|---|---|
| Match an active registered customer and review their history | Assigned store, verified person | Deny | Deny | Deny |
| Open, edit, safely cancel, check ID, confirm or recover a request | Assigned store and current authority | Deny | Deny | Deny |
| Read availability and warnings | Active store, usable total | Assigned stores | Assigned stores | All stores |
| Inspect batches and expiry | No batch detail | Assigned stores | Assigned stores | All stores |
| Filter completed prescriptions and reconcile totals | Deny | Deny | Explicit store grants | All stores |
| Manage accounts, resets, roles, stores, catalogue and settings | Deny | Deny | Deny | Organisation |
| Review administrative audit | Deny | Deny | Deny | Read only |
| Override checks, delete a completion or alter audit history | Deny | Deny | Deny | Deny |

**Sign-in walkthrough.** Authenticate a staff identity. Reject disabled accounts. Choose an active role and, for store work, an assigned store. The API derives authority from the current identity on every operation. A store selector or URL never grants access. A person holding several roles selects one context at a time. Switching roles or stores, expiry or logout clears customer details and cached results. Recheck access at confirmation and retrieval.

**Customer boundary.** At B, Counter Staff may enter C001 and ask the customer for their name and birth date. Return no customer information before the API matches all three fields to an active record. Bind the match to that staff assignment, customer and request. Only then show the profile, allergies, conditions, prior medicines and completed lines across stores for C001. Clear the view on mismatch or revocation. A product-specific DOB check still applies separately. This shared view avoids duplicate registrations but exposes more history than a local view. Limit it to the verified encounter and audit access.

**Store boundary.** A supply at B cannot change A. A manager assigned only to A cannot see B rows or totals. A manager assigned to A and B may compare both. Filter scope before counting. An administrator can inspect the same limited reports across stores. Return reference, time, store, customer ID, medicine and units only. No address, medical profile or ID evidence.

**Grant model.** Staff.identity_ref links to the authenticated identity. A dated Assignment grants one of the three operational roles at one store. System Administrator is an organisation-level identity grant, never a null store, a wildcard assignment or an implicit Counter role. Administrative operations require their own policy. Prevent self-elevation. Revoke access without deleting historical assignments. Keep actor, action, target reference, scope, timestamp and outcome in protected audit records. Exclude credentials, ID images and clinical details.

![Proposed administrator workspace for assigning S005 to Store B](access/KAN-15-Access-Administration.png)

**Delivery boundary.** Preconfigure synthetic identities and test all four permission sets. KAN-40–42 cover authentication, authorisation and read-only audit review. Configuration screens remain outside the ten estimated stories. Keep the assessed warning below ten usable units. Any future configurable threshold needs a versioned policy so recovered receipts retain their meaning. No stock adjustment, role bypass or self-service customer journey is implied.

## Evidence to collect

Walk through the [permission checks](../04-testing/Testing-Strategy.md#role-and-store-checks) with two stores. Record observed outcomes separately from expected results. The [readiness review](Readiness-review.md) retains the outstanding course and operational checks. No approval, provisioned Azure resource, executed software test or sprint start follows from these decisions.

## KAN-4 · Agreed customer verification rules

These are design decisions for the prototype. KAN-53 owns persistence and KAN-51 owns enforcement. No live customer processing is claimed.

| Decision | Agreed rule | Why |
| --- | --- | --- |
| 1 · Match | Require an active registration, exact case-sensitive ID and exact birth date. Compare the full name after NFC normalisation, trimming, collapsing whitespace and ordinal case-insensitive comparison. Preserve accents, punctuation and name order. | C001 and C002 share a name. Never disclose a profile or masked hint before matching all fields. |
| 2 · Throttle | Admit five attempts per staff ID in any rolling 60 seconds across initial matches and customer rechecks. Count successes and failures. A sixth returns 429 with Retry-After until the oldest attempt expires. | One staff member cannot exhaust another's allowance. Switching store, browser or session does not reset it. |
| 3 · Version | Start customers.identity_version at 1. Increment once per committed change to name, birth date or registration, including reactivation. The ID is immutable. Exclude address, allergy, condition and medication changes. | An old match stays invalid even if corrected values are later restored. |
| 4 · Bind | One optional session_encounters row per session. Keep the generation when clearing the binding. Only the latest lookup can attach a verified request. | Session authority expires independently of historical evidence. A delayed match cannot replace a newer failure. |

All four rules apply on the server. Product ID evidence remains separate. A failed lookup never permits supply or reserves stock.

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification)

## KAN-5 · Four agreed decisions · 28 December 2026

1. **Source identity.** Project external prior records and committed local lines for the verified customer across stores. Key each result by (source, reference). Use prior with prior_id or completed with item_id. Keep source_ref internal and unique per external source line. Never copy completions into prior_medications. Keep repeated legitimate supplies. Exclude uncompleted requests and never multiply a line by its batch allocations.
2. **Ownership.** KAN-61 maps prior_medications, medicines, request_items and completions in the API’s existing EF history. KAN-57 adds stock_batches. KAN-69 adds stock_movements and owns atomic confirmation. New KAN-61 runtime access is SELECT only. Until movements exist, keep partial completion fixtures exclusively in disposable schemas, outside pms_dev.
3. **Historical facts.** For prior entries retain medicine_name and nullable taken_on (DATE). At successful confirmation freeze the current catalogue name in request_items.medicine_name_snapshot alongside usable_after. Retain medicine_id. A later rename cannot alter earlier lines. Store completions.completed_at in UTC DATETIME(6). Derive takenOn at the original supplying store, independent of the reader’s store. Assume stable store time zones. No extra date column.
4. **Complete history.** For this prototype return all authorised entries without pagination or truncation. Sort known takenOn dates descending, then unknown dates last. Break ties within each date or the undated group by source then reference, both ordinal ascending. Test through 1,000 entries. Reassess cursor pagination before unbounded deployment.

## KAN-6 · Agreed stock design · 29 December 2026

[Decisions and test plan](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Each batch belongs to one store and one medicine. Derive physical units from all balances and usable units from positive balances through expiry day. Use one store-local date per operation. Warn below ten usable units. Recheck at confirmation and freeze the historical balance separately.

All four roles may read the summary within scope without an encounter. Inventory and Manager may inspect authorised batches, and Administrator may inspect any store. Counter has summary access only. Return one store and medicine per lookup, with every authorised batch ordered by expiry then batch ID. A known medicine with no batches returns outOfStock and an empty list. Unknown medicine returns 404.

## KAN-7 · Agreed verification rules · 29 December 2026

**Design target only.** [Decision record and ID01–22](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification). KAN-65 owns the integrity review and KAN-63 owns the Counter operations. The design does not change the deployed schema or runtime permissions.

| Decision | Rule |
| --- | --- |
| D1 · One line | A request owns zero or one current item. Require one positive line for supply. Enforce UNIQUE(request_id) after checking for conflicts. A current identical submission is a no-op after authority, state and revision checks. Advance once on genuine item or quantity change. US10 remains deferred. |
| D2 · Evidence | On first selection revalidate the revision-one match against the same live session, context, assignment, customer, registration and identity version. Commit the revision-two customerMatch, line, new binding and audit together. Link the event to its source and label server revalidation separately from fresh staff input. This consumes no manual lookup attempt. Only Counter Staff can record productDob. Keep the structured outcome, never a document number, image or copied DOB. |
| D3 · Invalidation | After later edits keep old evidence, clear the binding and require fresh customer answers at the new revision. Apply the current DOB rule again. Identity mismatch or a conflicting flag blocks processing. Reconcile outstanding writes, cancel the open request safely and restart with a fresh match. Changed customer or store needs a separate request. Inactive registration blocks supply. Stock changes alone require a new availability check. |
| D4 · Concurrency | Combine expectedRevision and current state with short READ COMMITTED transactions and a request row lock. One accepted product decision per pending revision. Commit state, event, encounter changes and audit atomically. Never wait for human input under lock. Reconcile uncertain writes before retry, cancellation or replacement. Sprint 1 covers minimal status and cancellation. KAN-8 owns confirmation, stock deduction and receipt recovery. |

The current DOB flag governs the check. No rule version is added. An intervening flag change that reverses between reads cannot be detected. No new business state, blanket evidence uniqueness constraint or separate idempotency table is planned.
