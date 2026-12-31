# KAN-37 · Database development conventions

[KAN-4 · Customer verification, persistence and planned checks](../../05-development-readiness/KAN-4-Customer-Verification.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](../../05-development-readiness/KAN-40-Authentication.md)

[API contract](openapi.yaml) · [Operational dictionary](../erd/Data-dictionary.md) · [Staff and audit extension](../access/README.md) · [Testing strategy](../../04-testing/Testing-Strategy.md)

**Proposed physical conventions for review.** Use EF Core 10 Code First with MySql.EntityFrameworkCore and MySQL 8.4 InnoDB, subject to the current brief. No schema, migration, environment or deployment is created here. All fixtures are fictional.

## Ownership and change control

| Owner | Responsibility |
|---|---|
| API repository and backend lead | One EF model, provider configuration, migrations and model snapshot. Keep the identity model and application tables within the same controlled migration history. |
| Database repository | Reproducible setup, fictional fixtures, reset and reconciliation guidance. No parallel DDL or second migration chain. |
| Docs repository | Logical dictionary, constraints, design decisions, example payloads and this contract. |
| Web and Playwright repositories | Consume the HTTP contract. Use isolated fixture profiles. No runtime database credentials in the browser. |

Use the Jira feature branch, review into dev and promote the verified dev revision to main. Record migration ID, tested API revision, fixture version and supported previous revision together. The backend lead resolves snapshot conflicts after integration. No runtime schema updates at app startup.

## Names and types

Use singular PascalCase for the logical model, lower snake_case plural tables and lower snake_case columns. JSON uses lower camelCase. Examples include Customer to customers, Request to prescription_requests, Condition to customer_conditions, Assignment to staff_assignments and Completion to completions. Map exceptional names explicitly. Use pk_table, fk_child_parent, uq_table_columns, ix_table_columns and ck_table_rule. Keep identifiers within 64 characters and stable across environments.

| Logical value | Proposed storage and rule |
|---|---|
| ID | VARCHAR(64) ASCII with binary collation. Exact comparison, no padding or case folding. Match FK and parent definitions. Generate stable opaque IDs server-side. Fixture labels are examples. |
| Text | utf8mb4 with a consistent deployment collation. Trim input and reject blank values. Name and medicine label 150, address and condition 300, substance 160, lot and time zone 64, source reference 128. Store issuer and subject as a unique case-sensitive identity reference up to 255. Never match a customer by display name alone. |
| Code and Bool | Named string codes with enumerated constraints and explicit mappings, not numeric enum positions. Use a constrained 0 or 1 for flags. Enforce state, outcome, role and check type in the API and database. |
| Counts | Signed INT for revision and units. Positive for line and movement quantities, non-negative for on-hand and frozen balance. Aggregate using wider arithmetic. Cap demo totals at the contract range and fail explicitly on overflow. No fractional units. |
| Calendar date | DATE for DOB, expiry and prior medication date. Derive age in completed years at the store business date. Never persist an age that becomes stale. |
| Instant | DATETIME(6) in UTC for visits, changes, assignments, checks, events and completions. Apply UTC consistently on both reads and writes. Store the business time zone on Store, using Europe/London for the examples. |

Only allow null where the dictionary or D1 permits it. A missing history review date and no rows means unknown. A dated review without rows means reviewedEmpty. Keep existing entries visible as recorded. Use no sentinel date, empty identifier or zero balance as a substitute for missing information.

## Keys, invariants and access paths

The [ERD](../erd/README.md) defines the 14 operational entities. D1 adds four supporting records. [KAN-4](../erd/Data-dictionary.md#03--sessionencounter) adds session_encounters and a customer identity_version. Use one committed increment per identity-changing transaction and one durable generation increment per authorised lookup. The local staff_accounts table stores Identity password hashes and security stamps. With EF history the eight migrations produce 21 tables. Use restrictive deletes for historical references. Deactivate or end-date rather than deleting a staff member, assignment, medicine or customer referenced by an event. Keep an independent retention policy for transient session data.

| Records | Required invariant | Proposed query index or key |
|---|---|---|
| Customer, Allergy, Condition, PriorMedication | One registered customer ID. Unique prior source reference. Never import a local completion again. | Customer PK, child customer IDs and prior medication (customer_id, taken_on, prior_id). |
| Staff, Store, Assignment | Unique identity_ref. Each dated assignment names one staff, store and operational role. Enforce exclusive end after inclusive start. | (staff_id, role, store_id, active_from). Check active_until at evaluation time. |
| OrganisationGrant, StaffSession, SessionAssignment | No wildcard store. One current role and owner. Unique (session_id, assignment_id). Admin grant excludes selected store assignments. No ungranted selection. | Grant (staff_id, active_from), session (staff_id, revoked_at), expiry cleanup and reverse assignment lookup. |
| AuditEvent | Unique event ID and independent correlation reference. Actor may be absent on anonymous failure. Preserve events after session removal. | (at_utc, event_id), (action, at_utc, event_id) and correlation_id. Keep time and stable ID for pagination. |
| Request, RequestItem | Opening assignment determines store. Positive revision. Unique (request_id) since migration six. One line in this release. Freeze completed lines. | Request (customer_id, state, request_id), (opened_by, state) and item (medicine_id, request_id). |
| Verification | Preserve outcomes by request revision, assignment, check type and time. The server decides customer match. No images or document numbers. | (request_id, revision, check_type, checked_at, event_id). Lock the request before accepting a decision. |
| Medicine, StockBatch | Unique (store_id, medicine_id, lot_code). Non-negative on_hand. Exclude expired units from availability. | (store_id, medicine_id, expires_on, batch_id) for deterministic allocation and locking. |
| Completion | request_id is both PK and FK. receipt_ref is unique. The confirming assignment must be for the opening store. | (completed_at, request_id) for report ranges. Join through Request and its historical opening assignment. |
| StockMovement | Composite PK (item_id, batch_id). Positive allocated units. The item and batch must match medicine and store. | Index on batch_id for batch reconciliation. |

A single row check cannot enforce cross-row sums, grant ownership, overlapping periods or state transitions. Lock and validate those relationships inside the service transaction. When creating or ending grants, lock the affected staff record first so concurrent changes cannot create an overlapping grant. Review actual query plans against representative fixtures before keeping optional secondary indexes.

## Stock and confirmation

Use one store-local date per operation. Apply the agreed BR3. A batch is eligible when expires_on is on or after that date and its balance is positive. The team includes equality for the academic prototype. Include a batch expiring yesterday, today and tomorrow in the boundary test. If the rule changes, revise availability, confirmation, fixtures and UI together. This is an academic assumption.

1. **Authorise and serialize.** Start one short explicit transaction for the commit. Use indexed [InnoDB locking reads](https://dev.mysql.com/doc/refman/8.4/en/innodb-locking-reads.html). Lock current staff and scope records, then the request. Verify active account, session, context version and store ownership. Use the same lock order for competing operations. No database transaction stays open while a person reviews the screen.
2. **Reconcile retries.** Reject a different revision. If the same request already has a completion, return its original receipt only after reauthorising the read. Do not reapply stock rules to a historical result. Otherwise require Ready and a live customer match. Recheck active registration, current product rule and applicable verification outcome. A new ID requirement blocks the old approval.
3. **Allocate.** Lock line and eligible stock records in stable store, medicine, expiry and batch ID order. Recompute usable units under lock. No stock is reserved at lookup. If insufficient, release with no deduction. Allocate earliest expiry first and break ties by batch ID. Guard each deduction against a negative result and check affected row counts.
4. **Commit once.** Write movements, freeze usable_after for the store and medicine, insert one completion, set Completed and append the successful audit event in the same transaction. Require one movement sum per line equal to its units. Only completed lines have a snapshot. Opening units equal usable_after plus units. Build history and reports from completions, never from batch join counts.
5. **Recover.** Roll back the entire attempt on a known failure. Log a denial or rollback independently. If audit is unavailable, withhold protected output and alert separately. A denied operation stays denied and logout still revokes. For deadlocks or lock waits, end the transaction, reconcile outcome and retry only a confirmed safe operation with the original identity and bounded attempts. Never retry an uncertain commit blindly.

A status read must not interpret an old snapshot as a definitive failed save. Migration seven stores operation_generation, operation_id and operation_status on prescription_requests. Use FOR UPDATE NOWAIT to check the request and fence delayed writes before retrying. Return savePending if unresolved. Serialize cancellation against confirmation. Once cancellation commits, a delayed writer cannot complete it. An uncommitted Ready read alone is not permission for physical handover.

**Optimistic edits.** On a detail change compare the expected revision and allowed state under the request lock. Increment exactly once, invalidate earlier matches and preserve evidence. The first line submission takes R101 from revision 1 to 2 and records a revalidated current match. Editing after a pass creates revision 3 and requires fresh checks. Verification and confirmation guard both state and revision. Never update the immutable historical opening assignment to represent a staff transfer.

## Reports and privacy

Apply authorised stores first. For each store convert the inclusive local date filters to a UTC half-open interval from local midnight through the next midnight after the end date. Use the store calendar rather than adding 24 hours across a clock change. Group at receipt and matching line level. Count distinct receipt references and sum matching line units before paging. Keep rows and totals on one read snapshot. Exclude refusal, cancellation and incomplete work.

Migration eight adds stock_movements and the freeze_supplied_item trigger, which rejects updates when the old usable_after is non-null. The runtime can insert audit_events only. A separate TLS account suffixed _audit has column SELECT excluding target_ref. Keep migration rights separate. No application role can update or delete audit evidence. Never store raw session secrets in AuditEvent. Retain opaque references, controlled outcomes and timestamps only as specified in [KAN-36](../access/README.md). Agree retention, access review and reset procedures before use. Keep credentials outside repositories and suppress parameter values in shared logs.

## Migration and recovery checklist

- Confirm the permitted stack and pin compatible EF tooling, provider and MySQL versions. Check collation, date precision, check constraints, generated DDL and transaction behaviour on isolated MySQL 8.4. A mock provider cannot establish these results.
- Generate future migrations and snapshot together in the API repository. Review for unplanned drops, rename mistakes, type narrowing, missing indexes, default values and lock duration. Prefer additive changes and backfill before requiring values or retiring columns.
- Follow the [EF migration review guidance](https://learn.microsoft.com/en-us/ef/core/managing-schemas/migrations/applying). Test an empty install and an upgrade from the last released revision. Verify constraints, fixture counts, role denials and last-unit contention. Check that applying the intended release to an already current database makes no change.
- Before a controlled release, verify target and current migration history, pause writes, take a backup and prove restoration in isolation. Apply reviewed changes once using the deployment identity. Reconcile schema version and smoke checks before reopening writes.
- For failure, hold writes and assess actual schema state. Do not assume DDL rolled back. Prefer a reviewed forward repair or a rehearsed restore paired with compatible application revisions. Record any reconciliation of writes since backup. Do not drop shared data or reset a deployed target with test fixtures.

## Synthetic acceptance evidence

Reset only a disposable test environment. Use separate inventory, reporting and access fixtures. Capture expected versus actual values, build and migration revisions, store date and reviewer. Do not put real customers or credentials in evidence.

| Independent test | Expected result |
|---|---|
| A0 expired 5, A1 eligible 4, A2 eligible 6 and B1 eligible 24 | Store A has 15 physical and 10 usable. Store B has 24 usable. |
| One M101 at A from opening balances | A1 has 3. P101 shows 10 to 9, one warning and one movement. B is unchanged. |
| Five M101 at A from opening balances | Deduct 4 from A1 and 1 from A2. One prescription, five units, two movements. |
| Two distinct eligible requests for the final unit | One completion, one shortage, no negative stock. |
| Lose the reply and repeat R101 after another sale | Return P101 with 9 remaining at confirmation even when live stock is 8. |
| Force failure between deduction and completion, including audit failure | No committed movement, receipt or new history. A confirmed rollback leaves Ready. |
| Report profile P01 to P04 | Three completed references and six units. Reconcile the [six filter cases](README.md#acceptance-walkthrough). |
| Switch or revoke a grant during review | Deny stale requests and preserve the historical actor. Manager totals never reveal an ungranted store. |

These are proposed acceptance checks. They have not been run against a database.

## KAN-5 · Four agreed decisions · 28 December 2026

1. **Source identity.** Project external prior records and committed local lines for the verified customer across stores. Key each result by (source, reference). Use prior with prior_id or completed with item_id. Keep source_ref internal and unique per external source line. Never copy completions into prior_medications. Keep repeated legitimate supplies. Exclude uncompleted requests and never multiply a line by its batch allocations.
2. **Ownership.** KAN-61 maps prior_medications, medicines, request_items and completions in the API’s existing EF history. KAN-57 adds stock_batches. KAN-69 adds stock_movements and owns atomic confirmation. New KAN-61 runtime access is SELECT only. Keep partial completion fixtures exclusively in disposable schemas, outside pms_dev.
3. **Historical facts.** For prior entries retain medicine_name and nullable taken_on (DATE). At successful confirmation freeze the current catalogue name in request_items.medicine_name_snapshot alongside usable_after. Retain medicine_id. A later rename cannot alter earlier lines. Store completions.completed_at in UTC DATETIME(6). Derive takenOn at the original supplying store, independent of the reader’s store. Assume stable store time zones. No extra date column.
4. **Complete history.** For this prototype return all authorised entries without pagination or truncation. Sort known takenOn dates descending, then unknown dates last. Break ties within each date or the undated group by source then reference, both ordinal ascending. Test through 1,000 entries. Reassess cursor pagination before unbounded deployment.

[KAN-6 decisions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). The new runtime grant is SELECT on stock_batches. The fixture writer is separate. Reuse the KAN-61 catalogue. Never store live summary fields on a batch.

## KAN-7 · Product ID verification

Migration six enforces UNIQUE(request_id) on request_items. Preflight groups with more than one row and halt on conflicts. Preserve the medicine-first lookup index and required foreign key indexes. Keep completion fields null on drafts. Check minimum insert and change permissions for the runtime role. No evidence rewrites or stock writes. Under READ COMMITTED use the established staff and session lock order, then lock the request and relevant evidence consistently. Recheck expected revision and pending state after waiting. No broad unique constraint across customer matches. Commit decision, binding, state and audit together. A bounded lock wait alone cannot prove that a delayed writer will never commit.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
