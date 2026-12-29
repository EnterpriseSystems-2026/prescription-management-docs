# KAN-5 · Review a verified customer’s medication history

**Sprint 1 · US02 · R02 · 3 points · In Refinement**

[Story](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · [KAN-61 database](https://enterprisesystems-2026.atlassian.net/browse/KAN-61) · [KAN-59 backend](https://enterprisesystems-2026.atlassian.net/browse/KAN-59) · [KAN-62 acceptance](https://enterprisesystems-2026.atlassian.net/browse/KAN-62)

A Counter staff member reviewing C001 must see only the verified person’s profile and medication history, even if C002 has the same name. A history entry means that a prior medicine was recorded or a local supply completed. It does not establish that the customer took the medicine.

**Handoff on 29 December 2026.** KAN-53 and KAN-51 provide the database and verified encounter. [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) remains open for KAN-52 and KAN-54. KAN-61 is Done. KAN-59 is Done under the backend-only handoff. [KAN-59 · Live HTTPS results on pms_dev and disposable MySQL tests](KAN-59-Medication-History.md). Keep the KAN-4 dependency for integrated acceptance. Both subtask estimates are included in the parent. KAN-60 owns display and clearance, KAN-62 owns independent evidence and KAN-91 precedes integrated acceptance.

## KAN-5 · Four agreed decisions · 28 December 2026

1. **Source identity.** Project external prior records and committed local lines for the verified customer across stores. Key each result by (source, reference). Use prior with prior_id or completed with item_id. Keep source_ref internal and unique per external source line. Never copy completions into prior_medications. Keep repeated legitimate supplies. Exclude uncompleted requests and never multiply a line by its batch allocations.
2. **Ownership.** KAN-61 maps prior_medications, medicines, request_items and completions in the API’s existing EF history. KAN-57 adds stock_batches. KAN-69 adds stock_movements and owns atomic confirmation. New KAN-61 runtime access is SELECT only. Until movements exist, keep partial completion fixtures exclusively in disposable schemas, outside pms_dev.
3. **Historical facts.** For prior entries retain medicine_name and nullable taken_on (DATE). At successful confirmation freeze the current catalogue name in request_items.medicine_name_snapshot alongside usable_after. Retain medicine_id. A later rename cannot alter earlier lines. Store completions.completed_at in UTC DATETIME(6). Derive takenOn at the original supplying store, independent of the reader’s store. Assume stable store time zones. No extra date column.
4. **Complete history.** For this prototype return all authorised entries without pagination or truncation. Sort known takenOn dates descending, then unknown dates last. Break ties within each date or the undated group by source then reference, both ordinal ascending. Test through 1,000 entries. Reassess cursor pagination before unbounded deployment.

## KAN-59 · Backend and security

1. Keep the existing .NET API and scoped EF context. Use a thin GET handler and the existing MedicationHistory policy. Reuse the KAN-51 profile authorisation checks as one shared operation so that profile and history cannot drift. The existing policy enum and review timestamp alone do not serve history.
2. For each request use the session and grant transaction boundary. Validate the protected cookie, session expiry, account stamp, active Counter grant, single store and context version. Resolve X-Request-Id against the current session slot. Require the same opening assignment, exact customer, current revision, active registration, matching identity_version and a successful customerMatch for that revision. Reject terminal requests and cleared or superseded encounters. Never use an earlier successful profile response as proof.
3. Read the two sources against the same consistent database snapshot. Filter each branch by the verified customer before combining. A past completion needs no new grant at the historical store. Read the active encounter and historical completions separately. Joining only the current draft would hide all history.
4. Project just the contracted fields. Do not issue one query per line or join batches, verification attempts, allergies or conditions into history. Those joins can multiply rows. Preserve legitimate repeats even on the same date. Do not suppress integrity errors with DISTINCT on display fields.
5. Use the existing audit writer. Record action, actor when known, current scope, outcome, safe reason and correlation reference. Align the internal MedicationHistory action with the HistoryRead audit example before acceptance. Omit names, DOB, answers, medicine lists, cookies, tokens and raw bodies. Withhold the response on audit failure. A read must never create a draft, verification, completion or stock movement. Retain normal session and audit bookkeeping.

## HTTP contract

Use HTTPS, a protected session cookie, X-Context-Version and X-Request-Id. Both reads must reauthorise and return Cache-Control no-store. No request body or client-supplied role or store is needed.

| GET under /api/v1 | Responsibility |
| --- | --- |
| `/customers/{customerId}` | Existing KAN-51 profile. Name, address, birth date, derived age at the active store’s business date, allergy and condition sections. Reuse it. |
| `/customers/{customerId}/medication-history` | Implemented getHistory. Return 200 with exactly reviewedAt, status and entries. Each entry has source (prior or completed), reference, medicineName and takenOn (ISO date or null). |

**Expected example for C001 before local completions** (from the design contract)

```json
{
  "reviewedAt": "2027-01-15T09:12:43Z",
  "status": "recorded",
  "entries": [
    {"source":"prior","reference":"H02","medicineName":"Sample item M102","takenOn":"2026-12-04"},
    {"source":"prior","reference":"H01","medicineName":"Sample item M103","takenOn":"2026-10-21"}
  ]
}
```

Use customers.history_reviewed_at for reviewedAt. Any entry gives recorded, even without a review timestamp. With zero entries return unknown for a null timestamp and reviewedEmpty for a dated review. Both return an empty array. Preserve the stored timestamp. Never manufacture one from a supply date. Apply the profile’s allergy state separately.

**Proposed refusal mapping within the existing OpenAPI responses.** Return application/problem+json with type, title, status, code and correlationId only. Check access before resolving customer existence.

| Condition | Expected response |
| --- | --- |
| Missing or malformed identifier or required header | 400 invalidRequest |
| No valid session or expired session | 401 unauthenticated |
| Wrong role, absent binding or obsolete identity evidence | 403 accessDenied |
| Active assignment revoked | 403 contextRevoked |
| Valid binding but different customer path, whether real or absent | 404 notFound |
| Obsolete workspace version | 409 staleContext |
| Audit or storage unavailable | 503 auditUnavailable or unavailable |

On denial return no partial history. KAN-60 must clear prior clinical data on a failed read, lookup or context change and ignore late responses from older selections. A storage error must never appear as an empty medical record.

## KAN-61 · Database mappings delivered

[Disposable persistence evidence](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-61-Medication-Persistence). The mappings reached main through dev. The local pms_dev installation includes five catalogue entries and two C001 priors. No local completions were seeded. The KAN-59 HTTP tests passed on disposable MySQL. Independent acceptance remains with KAN-62.

Reuse customers, prescription_requests, staff_assignments, stores, verifications and session_encounters. The following mappings are agreed for KAN-61. Use exact binary parent-compatible ID columns, nonblank Unicode medicine names up to 150 characters, DATE for calendar dates and UTC DATETIME(6) for instants.

| Table | Keys, integrity and read path |
| --- | --- |
| prior_medications | prior_id PK, customer_id FK, medicine_name, unique source_ref identifying the external source and line, nullable taken_on. Index (customer_id, taken_on, prior_id). Reject duplicate imports. Never copy a local completion into this table. |
| medicines | medicine_id PK, display_name and required dob_check flag. Share a single catalogue with stock and product checks. External history does not require catalogue membership. |
| request_items | item_id PK, request_id and medicine_id FKs, deployed unique (request_id, medicine_id) with KAN-65 targeting unique (request_id), units greater than zero. usable_after and medicine_name_snapshot (VARCHAR(150)) are null before completion. Completed lines require a nonnegative balance and a nonblank frozen name. Enforce the cross-table state invariant in the write transaction and reconcile it separately. |
| completions | request_id PK and FK, unique receipt_ref, confirmed_by FK to assignment, completed_at in UTC. A confirming assignment belongs to the opening store. Join completed requests to their completion and items. Index (completed_at, request_id). |

Check the existing request index against (customer_id, state, request_id) and inspect both query plans on representative data before adding indexes. Only rows with completed state and a committed completion qualify. Exclude draft, pending, ready, refused and cancelled states. Report orphaned or inconsistent completion evidence during reconciliation. Never convert a missing line or invalid snapshot into a valid supply.

Keep migrations and snapshot together. Review generated MySQL 8.4 SQL for FK types, collations, uniqueness and restrictive deletes. Use the isolated fixture writer for setup. Grant the runtime only the new SELECT access needed for this read. Preserve existing audit and session rights. Prove denied writes on disposable schemas. Later write permissions require separate review. No changes to pms_dev during refinement.

## KAN-62 handoff · Independent acceptance pending

Use fresh disposable MySQL schemas and synthetic fixtures. Record actor, assignment, store, clock, fixture IDs, expected and observed response, database counts, audit reference, revision and reviewer. Keep the base and extended fixtures separate.

| Case | Setup and action | Expected evidence |
| --- | --- | --- |
| MH01 · AC1 | S001 at A matches C001. Read both routes with the current request. Then match same-name C002. | Only C001 shows H02, H01, Example A and Example B. C002 has its own address and no C001 rows. Old request denied. |
| MH02 · AC2 | Fix the store date to 14 and 15 January 2027 for birth 15 January 2000. | Profile age 26 then 27. No persisted age or change to history. |
| MH03 · AC3 | Read C002 with null reviews and C004 with dated empty reviews. Add one prior row without a history review in an isolated variant. | Unknown versus reviewedEmpty on empty sections. The added row gives recorded with null reviewedAt. Allergy status stays independent. |
| MH04 · AC4 | Extend C001 with one completed line at A and one at B. Include a refused line, a cancelled request, an open draft and a C002 completion. | Exactly four C001 entries including the two priors. Each completion appears once. Repeated GET returns the same identities and counts. C002 completion stays separate. |
| MH05 · AC1/4 | S004 at B makes a fresh C001 match. Attempt to reuse A’s request first. S002, S006 and S009 try the endpoint. | Reuse denied. Fresh match sees the same shared history. Inventory, Manager and Administrator denied without clinical details. |
| MH06 · AC4 | Fail a new lookup, change identity version, revoke the grant, switch workspace, expire the session or change revision. Try each independently. | Old evidence cannot read history. Verify status, redaction and no-store. KAN-60 must later demonstrate clearing and late-response handling. |
| MH07 · Contract | Omit each header, substitute a different and a missing customer ID, then inject an audit failure. | Match the refusal table, conceal existence and return no clinical payload. Confirm normal audit rows and no partial success during outage. |
| MH08 · Integrity | Attempt duplicate source, duplicate completion, duplicate line per medicine, invalid FK and nonpositive quantity. Repeat a medicine in two distinct valid requests. | Reject invalid rows. Preserve both legitimate entries. Verify no multiplied results from repeated evidence or split allocations when available. |
| MH09 · Retrieval | Test equal dates, an undated prior and a UTC completion near local midnight. Check ordering and query plans against a larger fixture. | Stable order under the agreed date rule, no missing or duplicate entries. Capture row counts, response size and timings for the scaling review. |

### Additional planned checks · MH10–24

| Cases | Expected evidence |
| --- | --- |
| MH10–12 | Rename the catalogue after completion. The old line retains the original name (10), a new supply captures the new name (11), and an undated prior stays null (12). |
| MH13–14 | At 23:30 UTC on 10 July 2027 a Europe/London supply is dated 11 July (13). Reading from a different zone preserves that date (14). |
| MH15–16 | Reject a change to a committed snapshot (15). Force a failed confirmation and verify no snapshot or completion survives (16). KAN-8 owns live write tests including MH11. |
| MH17–20 | Check newest first (17), equal dates ordered by source and reference (18), null dates last (19) and identical repeated reads of unchanged data (20). |
| MH21–24 | Return all 100 entries (21), then all 1,000 with timings (22). Keep distinct supplies of the same medicine (23). After revocation return no data (24). |

Run PT01–07 with 0, 2, 10, 50, 100, 500 and 1,000 synthetic entries per customer. Record warm-up, sample size, hardware, API p95, SQL duration, payload bytes, memory and query count. Compare ordered keys to the fixture manifest. Require no gaps, duplicates, foreign rows or per-entry query growth. Proposed local p95 targets are under 500 ms at 100 and under one second at 1,000. The KAN-59 evidence page reports the measured results against these targets.

**Completion boundary.** KAN-5 tests existing synthetic completions. KAN-8 AC7 must later show that live confirmation and replay add exactly one history entry. A passing KAN-51 profile test cannot establish that the new history route works.

## Design references

[Assignment R02](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/01-project-management/COMP70047-Assignment-Guide.md) · [Access decisions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/Decisions.md) · [Data dictionary](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/erd/Data-dictionary.md) · [OpenAPI](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/openapi.yaml) · [Database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md) · [Synthetic data](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Synthetic-test-data.md) · [KAN-51 evidence](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/KAN-51-Customer-Verification.md) · [Definition of Ready](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Definition-of-Ready.md)
