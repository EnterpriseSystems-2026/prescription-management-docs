# KAN-41 · Workspace selection and cross-store access

[KAN-4 · Customer verification, persistence and planned checks](KAN-4-Customer-Verification.md)

[KAN-47 · Live workspace checks on pms_dev and four-role policy tests](KAN-47-Workspace-Authorisation.md)

[KAN-49 · Grant integrity and database evidence](KAN-49-Grant-Integrity.md)

[Sprint 1 story](https://enterprisesystems-2026.atlassian.net/browse/KAN-41) · US13 · N01 and N05 · 5 points including all four subtasks

**Workspace design.** Authentication establishes who signed in. Selecting a workspace determines the role and stores for this session. The server must check both on every protected call. KAN-47 adds workspace activation to the KAN-43 baseline. See the backend evidence above. End-to-end browser and clinical acceptance remain open.

[Access design](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/access/README.md) · [OpenAPI](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/openapi.yaml) · [Synthetic fixtures](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Synthetic-test-data.md) · [KAN-43 evidence](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-43-Backend-Sessions)

## AC1 and AC3 · Permission matrix

| Active role | Selection | Permitted within scope | Refusal to demonstrate |
| --- | --- | --- | --- |
| Counter | Exactly one current Counter grant | Availability without batches. Match a customer, open or edit a request, verify ID, confirm, cancel or recover at the active store subject to encounter, evidence and state checks. | No batch inventory, reports, audit or another store's requests and receipts. No clinical read without a current match. |
| Inventory | Exactly one current Inventory grant | Availability, batches, expiry and low-stock view for that store. | No second store, customer profile, history, supply, prescription reports, audit or manual stock changes. |
| Manager | One or more current Manager grants for distinct selected stores | Availability, inventory and limited prescription reports for the selected subset. | No unselected totals, clinical detail, supply, audit or grant changes. |
| System Administrator | Exactly one current organisation grant, no store assignments | Organisation-wide availability, inventory, limited prescription reports and read-only audit review. | No profile, history, supply, ID override, self-elevation, audit modification or account administration in this scope. |

A person with two roles uses one at a time. Administrator authority never substitutes for a Counter assignment. An enabled staff member without grants may inspect the session, seek support and log out. No guest or customer login.

**Store boundary.** Resolve the actual owner from storage for each resource and nested reference. Validate every requested store against the current selection before querying. Reject the entire request if one store falls outside it. Scope rows before filtering, counting, grouping and pagination. Omitted filters must never widen access. A denial reveals no row, existence hint, count or summary.

**Shared history exception.** A new match at B can reveal C001's permitted prior medication lines from A. Bind X-Request-Id to the active Counter session, context version, store, customer and current request revision. A mismatch, switch, invalidated match or stale request blocks reuse. Shared history never authorises editing, cancelling, confirming or recovering A's transaction from B.

## KAN-47 · Backend workflow

[Backend subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-47) · Chamara

1. Reuse the KAN-43 session verifier, grant lookup, antiforgery binding and minimal event writer. Replace the temporary endpoint-name guard with explicit operation policies. Fail closed for any unclassified operation. Keep host readiness, bootstrap, login, session recovery and logout available under their existing rules.
2. After login, GET /api/v1/session returns available grants, active IDs and contextVersion. Send PUT /api/v1/session/workspace with the trusted Origin, fresh X-CSRF-Token, X-Context-Version from the response body and only a grantIds array. Accept 1–100 distinct contract identifiers. For S001 the example body is `{"grantIds":["G1"]}` with version 1. Never accept a caller-supplied staff ID, role or store list as authority.
3. Verify the live cookie, enabled account, stamp, idle and absolute deadlines. Compare the version against the locked session. Resolve every requested grant by owner, current UTC interval and role. Validate all grants before replacing any selection. Reject unknown, ambiguous, foreign, mixed or out-of-date choices.
4. Commit the new scope, incremented version, replacement handle digest, match invalidation and change event together. Only after commit send the new Secure HttpOnly cookie and a no-store 200 Session. S001 receives active G1 and version 2. The hard expiry stays fixed. Refresh antiforgery proof. Each accepted selection is a fresh context, including explicit reselection.
5. GET /session must now support a valid active scope without renewing idle time. Recheck current authority on every scoped request, including reads. Revalidate before protected writes commit. A valid but forbidden action leaves the selection intact. If any active grant is lost, invalidate the whole selection and match, advance the version and require a fresh selection. Never silently reduce a manager's scope.
6. Use the shared writer for selection, switching, denials, revocation and protected reads. Record UTC, actor if known, effective role and scope, controlled reason, opaque target where needed and correlation ID. Never record cookies, credentials, tokens or clinical payloads. Withhold sensitive output on audit failure. Invalidation must remain effective during an outage. Alert for reconciliation without exposing data.

| Condition | Expected result |
| --- | --- |
| Malformed JSON, extra fields or missing/invalid version header | 400 invalidRequest |
| Empty, repeated, malformed or more than 100 grant IDs in an otherwise valid choice | 422 invalidInput |
| Missing, expired or replaced session with otherwise valid request proof | 401 unauthenticated |
| Bad origin or antiforgery proof, forbidden action, mixed roles or foreign selection | 403 accessDenied |
| Previously active grant expired or revoked | 403 contextRevoked, clear scope and reload |
| Current cookie and valid proof but stale version | 409 staleContext, reload session and discard late results |
| Required audit write fails or storage is unavailable | 503 auditUnavailable or unavailable, no protected output or new authority |

Use the existing Problem shape with correlationId. Test each error with other preconditions valid. After an uncertain switch, reload the session. A lost replacement cookie may require sign-in. Never automatically replay a clinical action.

## KAN-49 · Persistence and concurrency

[Database subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-49) · Chamara

- Inspect the existing KAN-45 composite ownership keys, selection constraints, unique single-store index and KAN-43 staff_accounts link first. Session assignments reference store grants. An administrator uses only staff_sessions.grant_id. An unselected session has selected_role none, no grant and no links. Keep grant IDs unambiguous across both sources. Preserve one API migration chain and add a migration only for a demonstrated gap.
- Validate active_from ≤ server UTC now and either no active_until or now < active_until. Reject overlapping intervals for the same staff, role and store or organisation scope. Adjacent intervals are valid. Grant provisioning and termination must serialise on the staff row. Exercise this with privileged disposable fixtures, without granting runtime permission to manage assignments.
- Use a consistent lock order for changes, starting with staff, then the session and relevant grants in stable ID order. Recheck the presented digest and version after acquiring locks. Delete old links before changing selected_role, then write the valid new links or organisation reference. Preserve the absolute expiry and prior evidence. Roll back partial selections and failed success events. On concurrent switches only one request can commit against the original version.
- Maintain runtime SELECT on staff, accounts, stores and grant tables, CRUD on sessions, SELECT/INSERT/DELETE on selection links and INSERT only on events. Prove the chosen locking approach under those permissions. Never use the migration account for HTTP. Use isolated MySQL 8.4 with independent verification reads. Do not modify pms_dev for denial or race tests.

## Planned acceptance and evidence

| Case | AC | Setup and expected observation |
| --- | --- | --- |
| W01 | 1 | S001 selects G1 at A. Assert version 2, one link, no organisation grant and a new cookie. S010 cannot activate any workspace. |
| W02 | 1, 3 | S011 can select A or B separately. Both together fail. S005 at B can read B inventory. A stock and customer history fail with no data. Reconcile the history denial with E602. |
| W03 | 1, 3 | S003 cannot request A+B. S006 assigned A+B but selecting A gets the same denial for B. After explicit A+B selection, reconcile both stores against report fixtures including totals across pages. |
| W04 | 1, 3 | S009 has a single organisation grant and no links. Allow limited reports and audit read by policy. Deny supply, customer history, self-grant and audit mutation. |
| W05 | 2, 3 | Use the isolated S005 W2 override only. Switch Counter A to Inventory B. Old match and handle no longer work. With current proof and old version expect 409. Reject mixed-role choices without overwriting the valid selection. |
| W06 | 2, 3 | S004 at B must match C001 freshly. Permit shared history including prior A lines. Reject S001's A receipt and mismatched request/customer pairs. |
| W07 | 1, 2 | Test future, exact start, just before end and exact end. End one selected S006 grant mid-session. Reject the next protected request, clear both stores and retain revocation evidence. |
| W08 | 1, 2 | Reject duplicate IDs, foreign ownership, ambiguous IDs, administrator plus store, overlapping grants and two simultaneous overlapping writes. Accept adjacent periods. Verify rows and constraints after each case. |
| W09 | 2, 4 | Race two switches from version 1. Expect one version 2, one committed change event and no merged scope. Reject the losing request with stale version or invalid handle as applicable. |
| W10 | 4 | Force event-write failure on selection and protected read. Verify no new cookie, no partial links or leaked counts. Repeat during revocation and prove the lost grant stays unusable. |

**Handoff.** KAN-40 remains the Jira dependency. KAN-43 and KAN-45 supply the backend baseline. KAN-47 reuses the KAN-49 grant checks. KAN-48 owns W2/W3 client behaviour and KAN-50 independently verifies the four-role matrix. Keep S005 overrides separate from the baseline. Record revision, fixture, UTC boundary, redacted response, before/after rows and event references. Use policy fixtures for unavailable routes and repeat on each real endpoint in its owning story. No partial story points or browser acceptance are claimed.

The access review follows [OWASP authorisation guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). The role matrix and test cases are project decisions.

## Backend handoff · 29 December 2026

KAN-47 and KAN-49 permit KAN-6 backend work. [KAN-57 · Stock batch mappings and disposable MySQL evidence](KAN-57-Stock-Persistence.md). Keep the integrated dependency open for KAN-48 and KAN-50. No change to the parent status or points.
