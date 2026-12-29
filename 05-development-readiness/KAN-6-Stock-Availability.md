# KAN-6 · Store stock availability

**29 December 2026 · Sprint 1 · R03 / US03 · 3 points · In Refinement**

[Story](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) · [KAN-57 database](https://enterprisesystems-2026.atlassian.net/browse/KAN-57) · [KAN-55 backend](https://enterprisesystems-2026.atlassian.net/browse/KAN-55) · [KAN-58 acceptance](https://enterprisesystems-2026.atlassian.net/browse/KAN-58)

Inventory staff must explain why Store A can supply only ten of the fifteen units on its shelves. The same medicine at B has 24 usable units. A lookup is a read at one instant. It gives no guarantee that a later prescription can be filled.

## Scope and readiness

KAN-47 and KAN-49 provide the workspace guard and grant integrity. KAN-61 provides the catalogue. Jira still shows KAN-41 blocking KAN-6. The backend-only handoff was agreed on 29 December 2026. [KAN-57 · Local stock batches and disposable MySQL evidence](KAN-57-Stock-Persistence.md). Keep the integrated dependency. KAN-7 needs KAN-4 and KAN-6. KAN-91 precedes integrated acceptance.

All four choices are agreed for the academic prototype. KAN-57 is Done. KAN-55 is Done. The local HTTPS run verified all eight batches and all four roles on 29 December 2026. [KAN-55 · Stock availability and inventory API tests](KAN-55-Stock-Reads.md). Both share the parent estimate. KAN-56 owns display and stale-response handling. KAN-58 owns independent evidence. See KAN-57 for persistence coverage of ST01–05 and ST08–11. The API checks covered disposable MySQL and local pms_dev. Browser and independent acceptance remain open.

## Four agreed decisions · 29 December 2026

| Decision | Existing baseline | Agreed design and trade-off |
| --- | --- | --- |
| D1 · Batch ownership | KAN-21 and the database conventions define a store-specific batch, catalogue FK and unique lot per store and medicine. | Add only stock_batches in KAN-57. Keep one balance per batch. Reuse medicines and stores. This explains expiry differences that a single product balance would lose. Leave movements to KAN-69. |
| D2 · Expiry day | BR3 includes expiry day. Use one business date for the store. | Include positive units through expires_on. At local midnight the next day they cease to count. This is a team assumption for this prototype. Revisit if the current brief specifies another rule. |
| D3 · Quantities | Physical includes expired units. Usable excludes expired units. | Derive both from one consistent read. Avoid storing totals that can drift after midnight. The cost is scanning matching batches. Measure the query before adding a cache or aggregate table. |
| D4 · Response and access | Existing OpenAPI separates availability from batch inventory. The role matrix and warning threshold already apply. | Retain both projections. Treat a known product with no local rows as outOfStock with an empty list. Return lots in expiry then batch ID order. Return all matching batches without pagination. Independent lookups require no customer encounter. Never infer another store’s balance. |

## Decision record

D1 option 3 · Store each batch at one store for one medicine. D2 option 2 · Include expiry day in the store’s calendar. D3 option 2 · Compute live totals from physical balances and retain the historical usable_after only at confirmation. D4 option 3 · Provide two read-only views with distinct permissions and one shared StockPolicy. These are design decisions, not evidence of implementation or lecturer approval.

## KAN-57 · Persistence design

Keep the Code First migration and model snapshot in the API repository. Record synthetic fixture instructions and reconciliation queries in the database repository. Reuse the existing EF context, provider pins and migration history. Compare the generated MySQL 8.4 DDL with the parent key definitions before applying it to a disposable schema.

| Column | Agreed mapping and checks |
| --- | --- |
| batch_id | Required opaque primary key. Follow the existing case-sensitive ID mapping and 64-character limit. |
| store_id, medicine_id | Required FKs to existing stores and medicines. Match parent types, lengths and binary collations exactly. Restrict parent deletion. |
| lot_code | Required nonblank label up to 64 characters. Unique on (store_id, medicine_id, lot_code). Reject whitespace-only labels and use consistent case-sensitive comparison. |
| expires_on | Required MySQL DATE mapped to DateOnly. Preserve the printed calendar date. |
| on_hand | Required INT with a database check for zero or more physical units. Preserve zero-balance and expired rows for inspection. |

Use the planned index (store_id, medicine_id, expires_on, batch_id). Inspect the medicine FK index and avoid redundant indexes. The lot uniqueness constraint serves a different purpose. Do not store flags for expired, usable, low stock or the current date. Keep display_name and dob_check on medicines.

Seed through a separate fixture writer on a freshly provisioned disposable schema. The runtime needs SELECT only on stock_batches. Preserve existing session and audit rights. Check counts before and after reads, rejected constraints and migration replay. Never apply to pms_dev as part of these tests.

## KAN-55 · Backend flow

1. Keep two thin GET handlers in the existing .NET API. Validate a single store path, a single medicineId query value and a positive X-Context-Version. Use the protected staff cookie. No customer, request ID, supplied role, date override or client-calculated quantity is required.
2. Use the existing Availability or Inventory workspace policy. Resolve exactly one requested store. Recheck session, account, current grant and context before accessing catalogue or stock data. Use the authorised store in every filter, including totals. Reject forged scope before disclosing product existence.
3. Capture the server clock once and convert it using the authorised store’s time zone. Read the medicine and matching batches in one consistent snapshot. Keep both store and medicine predicates on the batch side of a left join so a known medicine without rows can still be distinguished from an absent catalogue entry. Include expired rows.
4. Apply one shared stock policy. Sum on_hand for physical units. Under D2 each positive unexpired balance contributes its on_hand to usable units, otherwise zero. Accumulate in a wider integer and check the contract range 0–2,147,483,647 before returning totals. Fail safely on overflow, invalid zone or corrupt data. Never return a partial or fabricated zero balance.
5. Project only the permitted fields. Apply the same warning rule to both summaries. Use the existing audit and correlation mechanism for authorised and denied operations. Record actor, operation, scope, outcome and safe reason. Exclude credentials, cookies, clinical data and response bodies. Withhold data on required audit failure. Return Cache-Control no-store on success and failure.

The lookup must leave stock, requests and movements untouched. KAN-7 consumes the catalogue DOB flag. KAN-8 must recheck eligibility and quantity under lock before deduction. KAN-9 owns the wider warning workflow. A warning alone does not refuse supply.

## HTTP contract

Both routes use the existing /api/v1 prefix and required medicineId query parameter. The examples below are expected results only.

| GET route | Permitted scope | 200 response |
| --- | --- | --- |
| /stores/{storeId}/availability?medicineId=M101 | Counter and Inventory in the selected store, Manager within selected grants, System Administrator within the organisation. One store per call. | Availability with storeId, medicineId, medicineName, businessDate, dobCheck, usableUnits, availability, lowStock and warningText. No physical total or batch rows. |
| /stores/{storeId}/inventory?medicineId=M101 | Inventory, Manager and System Administrator under the same store rules. Deny Counter even when authorised for the summary. | Batches containing summary, physicalUnits and batches. Each row has batchId, lotCode, expiresOn, onHand and usableUnits. No customer fields. |

Return available when usable units are positive, expiredOnly when physical units remain but all positive balances have expired, and outOfStock when physical units are zero. At fewer than ten usable units, lowStock is true and warningText identifies the store, medicine and usable count. At ten or more return false and null. A failed lookup must never generate a warning.

| HTTP | Expected refusal |
| --- | --- |
| 400 | Malformed identifier, missing medicineId or invalid context header. Reject ambiguous duplicate values. |
| 401 | Missing, invalid or expired session. |
| 403 | Forbidden role, unassigned store or revoked grant. Clear invalid selection according to the workspace policy. |
| 404 | Authorised lookup of an absent medicine returns unknownMedicine. Do not reveal a store outside the caller’s scope. |
| 409 | Stale context version after a workspace change. |
| 503 | Storage or audit unavailable. Proposed safe failure for invalid zone or totals outside the response range. |

Use the existing problem schema and safe correlation reference. Do not include balances, batch rows or warning fields in errors.

## Test plan · Database evidence recorded separately

Freeze time at 15 January 2027, 09:12:43 UTC with Europe/London stores unless specified. Use KAN-61’s actual catalogue label Sample item M101 and dobCheck true. The earlier KAN-32 illustration uses a shortened label. Keep the stored label authoritative.

| Case | Setup and action | Expected evidence |
| --- | --- | --- |
| ST01 · AC1 | Inventory at A reads M101. A0 expired 14 Jan with 5, A1 expires 31 Jan with 4, A2 expires 28 Feb with 6. | Three rows with usable 0, 4, 6. Physical 15, usable 10, available, false and null warning. Both endpoints agree. |
| ST02 · AC2 | Use a disposable two-grant fixture. Switch A to B and back. B1 expires 31 Mar with 24. | B has only B1, 24 physical and usable. A still has 15 and 10. Old version returns 409. |
| ST03 · AC2 | A-only user requests B with both known and unknown IDs. Counter tries inventory at A. | 403 without a product or quantity disclosure. Counter summary at A succeeds. |
| ST04 · AC3 | At A compare expired-only M104, zero-balance M105, absent M999 and a known product without a local batch. | Respectively expiredOnly, outOfStock, 404 unknownMedicine and outOfStock with empty rows. Only known zero results warn. |
| ST05 · D2 | Move A1 expiry to yesterday, today and tomorrow in isolated runs. Advance the unchanged baseline to 1 March. | Usable 6, 10, 10 under inclusive expiry. On 1 March physical 15, usable 0, expiredOnly. Test an instant where UTC and store dates differ. |
| ST06 · Threshold | Vary eligible units to 11, 10, 9 and 0. Restore 10 and refresh. | No warning at 11 or 10. Text at 9 and 0. Warning clears at 10. No reservation or deduction. |
| ST07 · Permissions | Exercise Manager within and outside grants, Administrator at each store, expired session, revoked assignment and malformed requests. | Each permitted call returns one store. Refusals follow the table. Verify no-store and redaction. |
| ST08 · Integrity | Reject negative units, orphan FKs, duplicate batch ID and duplicate lot in one store and medicine. Reuse a lot at a different store or medicine. | Invalid inserts fail. Valid reuse succeeds. Equal-expiry rows follow batch ID order. Runtime writes fail. |
| ST09 · Isolation | Add a different medicine at A and reread M101 twice. Compare database totals and inspect EXPLAIN on representative quantities. | Same M101 totals and rows. No unrelated items, per-batch queries or business writes. Record plan and query count. |
| ST10 · Failure | Simulate storage and audit outages, missing zone and aggregate overflow separately. | No stock payload or false alert. Check safe error, correlation and unchanged balances. |
| ST11 · Migration | Apply migrations twice to a clean schema and verify the snapshot, existing catalogue, constraints and runtime permissions. | Second application is a no-op. Existing tables remain intact. Remove only the owned test schema and users. |

**Additional boundary checks.** At 23:59 local time an expiry-today batch contributes its positive balance. At 00:00 the next day it contributes zero. KAN-8 must re-evaluate under lock even if the earlier screen showed sufficient stock. For ST09, measure the full inventory payload, query count and p95 for 1, 10, 100 and 1,000 matching rows before considering pagination.

For each run record the build, fixture clock, role, store, expected and actual HTTP result, database reconciliation and evidence link. KAN-58 independently verifies AC1–3 including the later browser journey. Keep application testing separate from this design review.

## References

[Assignment R03](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/01-project-management/COMP70047-Assignment-Guide.md) · [KAN-32 sequence](https://github.com/EnterpriseSystems-2026/prescription-management-docs/tree/main/03-system-design/sequences/availability) · [Data dictionary](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/erd/Data-dictionary.md) · [Database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md) · [OpenAPI](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/openapi.yaml) · [Synthetic fixtures](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Synthetic-test-data.md)
