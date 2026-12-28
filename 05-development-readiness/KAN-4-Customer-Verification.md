# KAN-4 · Verify a registered customer

**Sprint 1 · US01 · R01 · 3 points · In Refinement**

[Story](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) · [KAN-53 persistence](https://enterprisesystems-2026.atlassian.net/browse/KAN-53) · [KAN-51 API](https://enterprisesystems-2026.atlassian.net/browse/KAN-51) · [Contract](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/openapi.yaml) · [Data dictionary](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/erd/Data-dictionary.md) · [Fixtures](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Synthetic-test-data.md)

A Counter staff member confirms the registered ID, full name and date of birth before opening a prescription at the active store. A failed lookup must leave no usable previous match. This refinement defines planned behaviour. No customer endpoint, migration or test result is claimed.

## Delivery boundary

Chamara owns KAN-53 then KAN-51. Reuse KAN-45 sessions, KAN-43 browser proof, KAN-49 grant integrity and KAN-47 policies. KAN-41 remains a Jira dependency. Its backend is available but KAN-48 and KAN-50 are outstanding. Keep the parent in refinement until the lead records the dependency decision, reviewer, demonstration target and contract agreement. Check any assessment change under KAN-84 before implementation. The proposed comparison, throttling and concurrency rules below need team confirmation.

KAN-52 owns clearing the screen and ignoring late responses. KAN-54 independently checks AC1–3. KAN-5 owns medication history, KAN-7 product evidence and KAN-8 confirmation including AC6 after mismatch. Do not award points for a subtask or claim browser acceptance from an API test.

## KAN-51 · Backend responsibilities

- Keep the existing API project. Thin endpoints parse closed JSON objects, require the KAN-47 operation metadata and translate outcomes to the existing problem format. Use an application service for the use case and transaction, a pure comparison rule for the three fields and the existing EF context for persistence. Inject the clock. No additional service or duplicate identity store.
- Use OpenPrescription for initial matching at the selected Counter store. Derive the actual active assignment from the authenticated session. Use Customer for profile reads and ManagePrescription plus explicit ownership and revision checks for rechecks. Never require an existing successful match just to attempt the initial match.
- Read by exact case-sensitive ID only. Validate the 1–64 character Identifier pattern. Reject padding. For names use Unicode NFC, trim outer whitespace, collapse internal whitespace runs to one space and compare using ordinal case-insensitive equality. Preserve accents, punctuation and word order. Reject blank or over-150-character input. No phonetic or substring search. Compare the supplied ISO calendar date exactly to birth_date. Reject impossible dates and dates after the store business date.
- Release a profile only while registration is active and the server binding still matches session, context version, assignment, store, request, customer and current revision. Recheck the current customer details against the verified record version. Invalidate on identity edits, loss of permission, switch, sign-out, expiry or a superseding lookup. Never extend beyond session deadlines. Revalidate the first line change under the existing revision rule. Later edits need fresh evidence.

## HTTP contract under /api/v1

Use HTTPS, a protected staff cookie, X-Context-Version and Cache-Control no-store. Mutations also require the configured Origin, a current X-CSRF-Token and application/json. Reject caller-supplied staff, role, store, pass flags and extra fields. Do not expose a search or pre-match profile endpoint.

| Operation | Input and outcome |
| --- | --- |
| POST /prescriptions | Example `{"customerId":"C001","name":"Alex Example","birthDate":"2000-01-15"}`. A match returns 201, Location and the Request representation. Example `{"requestId":"R101","customerId":"C001","storeId":"A","revision":1,"state":"draft","line":null,"next":"selectItem","receipt":null}`. Generate the real ID on the server. |
| GET /customers/{customerId} | Require X-Request-Id from the matched request. Return 200 Customer with name, address, birth date, age in completed years at the store date, active flag, allergies and conditions. Preserve unknown, reviewedEmpty and recorded independently. Do not return medication history here. |
| POST /prescriptions/{requestId}/verifications | Only the customerMatch branch here. Example `{"expectedRevision":2,"type":"customerMatch","name":"Alex Example","birthDate":"2000-01-15"}`. Derive the customer from the existing request. On success append evidence and return 200 Request at the current revision under the lifecycle rules. Never substitute a different customer or create a second draft. Exercise edited-line transitions at integration. |

Use application/problem+json with type, title, status, code and correlationId. Never echo supplied answers. A well-formed unknown, inactive, wrong-name or wrong-date attempt returns the same 403 matchFailed. Conceal foreign or absent request targets consistently with 404 notFound after the role check. Missing proof or forbidden role returns 403 accessDenied, lost authority 403 contextRevoked and invalid session 401 unauthenticated. Use 400 invalidRequest for bad shape, 422 invalidInput for field constraints, 409 staleContext or staleRevision for obsolete versions and 409 terminalState for closed work.

Proposed local limit per staff identity across both match routes is five attempts per rolling minute. Reject the sixth with 429 rateLimited and Retry-After before customer lookup. Never key counters by submitted customer ID. A single-process counter resets on restart. Shared enforcement is a deployment decision.

## KAN-53 · Persistence design

Apply [database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md) and inspect the real parent column definitions before creating foreign keys. Use the API repository for EF mappings, migrations and snapshot. Keep fixture setup and reconciliation instructions in the database repository. Reuse the current staff, store, assignment, session and audit tables. No runtime DDL.

| Proposed table | Mapping and invariant |
| --- | --- |
| customers | customer_id exact binary-comparison PK, full_name VARCHAR(150), address VARCHAR(300), birth_date DATE, registration active or inactive, three nullable UTC review timestamps from the dictionary. Add a positive identity_version as a technical concurrency field. Increment on changes to matching details or registration. Keep inactive rows. Names may repeat. |
| allergies and customer_conditions | Stable allergy_id or condition_id PK, indexed customer_id FK and substance VARCHAR(160) or description VARCHAR(300). No fabricated placeholder rows. |
| prescription_requests | request_id PK, customer_id FK, opened_by FK to staff_assignments.assignment_id, state, positive revision, opened_at and updated_at UTC with updated_at at or after opening. Index (customer_id, state, request_id) and (opened_by, state). Derive ownership from the immutable opening assignment. |
| verifications | event_id PK, request_id and checked_by FKs, positive revision, check_type, outcome and checked_at UTC. Append only. Index (request_id, revision, check_type, checked_at, event_id). No unlinked verification for a failed initial match. Only applicable evidence for the current revision may authorise access. |
| session_encounters (proposed support table) | One row per staff_sessions.session_id PK/FK. Keep a monotonically increasing lookup generation and context version. An empty slot has no match. A bound slot references the request, revision, checking assignment, successful verification and customer identity version. Resolve customer and store through the request and assignment. Enforce all-or-none binding fields and validate referenced evidence against the locked request. Remove with session cleanup only. Historical requests and evidence survive. |

Use restrictive deletes for historical FKs. Use the existing session key type and collation exactly. Allow the runtime only required SELECTs, request INSERT, verification INSERT and encounter SELECT/INSERT/UPDATE. Retain audit INSERT only. Grant request UPDATE only when an implemented transition requires it. Use separate fixture and migration identities. Prove required row locks work under the restricted identity.

## Failure and concurrency decisions

1. Authenticate and check origin, proof, live Counter grant and context before altering an encounter. An unauthorised call cannot clear another session. For an authorised new match attempt, lock the session, advance the lookup generation and clear its binding in a short committed transaction before comparing answers. A valid-context failed input or throttled lookup must not restore the prior customer. Reject malformed transport before admission.
2. Lock and recheck session, live assignment, generation, customer and applicable request in a consistent order shared with grant maintenance. Recheck actual ownership within the transaction. A superseded attempt cannot attach a late result. For a new match, commit one draft, revision-one pass, current binding and success audit together. Write no item, allocation, stock movement or completion.
3. On mismatch leave the slot empty. Audit a generic denial. A failed recheck can append failed evidence to the existing authorised request. Preserve earlier evidence without using it for access. Do not silently cancel, reopen or transfer the old request. Never put answers, body content, credentials, session handles or clinical details in logs.
4. Audit the actual outcome in addition to the KAN-47 entry check. Withhold protected output on audit failure (503 auditUnavailable). Roll back any uncommitted draft, pass and binding without undoing the earlier clearance. If clearance itself cannot commit, fail closed and require session recovery before reuse. On ambiguous commit return 503 outcomeUnknown, stop automatic retries and reconcile before creating another draft. No exactly-once guarantee for separate POSTs.

## Planned verification and evidence

Use two fresh disposable MySQL 8.4 schemas, the synthetic counter fixture and a fixed store clock. Apply twice, compare migration history and model, then roll back and reapply only on a disposable target. Verify PK, FK, check and least-privilege failures. Never reset pms_dev. Capture revision, masked HTTP status and code, row deltas and audit correlation references.

| Case | Action | Required observation |
| --- | --- | --- |
| CV01 · AC1 | S001 at A matches C001 and reads the profile. | 201 then 200. One draft and pass, one binding and successful audit. Age 26 on 14 January 2027 and 27 on 15 January. No stock change. |
| CV02 · AC1 | Match C002 with its own date 1995-03-21. Try C001 with that date. | Same name never merges records. C002 has unknown sections. Wrong date fails. C004 has reviewed empty sections. |
| CV03 · AC2 | Match C001 then submit absent C999 and retry the old profile. | 403 matchFailed, old read denied, no new request or usable binding. |
| CV04 · AC3 | Try inactive C003, wrong name and wrong birth date separately. | Identical error shape, no answers, no new draft or pass. Denial recorded. |
| CV05 · Input | Check case and spacing variants, changed punctuation, blank, future date, malformed JSON and supplied role. | Only agreed normalisation succeeds. Invalid inputs return 400 or 422. |
| CV06 · Access | S002, S006 and S009 try opening. S004 at B tries A's request. Repeat after changing session or context. | No elevation, foreign rows or profile. S004 needs a fresh B match. Retest KAN-47 W06 on real routes. |
| CV07 · Evidence | Change identity version, deactivate customer, expire session, revoke grant or change revision. Try stale recheck. | Old evidence unusable. No second draft. Verify recheck and terminal-state rules with controlled request fixtures. |
| CV08 · Resilience | Fail audit after match, interrupt commit and overlap a slow valid attempt with a later mismatch. | No leaked data or resurrected match. Known rollback leaves zero new rows. Reconcile any uncertain commit separately. |
| CV09 · Abuse | Missing proof, wrong Origin, sixth attempt inside the window, then retry after expiry. | 403 before mutation, 429 with Retry-After, then normal checks. Verify redaction and no-store. |

Before implementation agree the generation and identity-version additions against the ERD, the name and throttle rules, and how session recovery blocks stale access after a failed clearance. KAN-54 records independent results. The tests above have not run.
