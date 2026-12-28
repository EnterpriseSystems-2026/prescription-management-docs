# KAN-36 · Staff authentication, authorisation and audit

[KAN-41 · Workspace selection and cross-store access](../../05-development-readiness/KAN-41-Workspace-Authorisation.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](../../05-development-readiness/KAN-40-Authentication.md)

[KAN-37 walkthrough](../contracts/README.md) · [OpenAPI 3.1](../contracts/openapi.yaml) · [Database conventions](../contracts/Database-conventions.md)

[Design task](https://enterprisesystems-2026.atlassian.net/browse/KAN-36) · [Four-role decision](../Decisions.md) · [Mermaid views](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-KAN-36)

Design for review using synthetic accounts. The case calls for verified customers, store inventory, fraud checks and reports. Staff sign-in and the four roles are team design choices. The customer is an external participant. There is no Guest role, public registration or customer login. No implementation or sprint commitment is implied.

## Walk through the design

[Login wireframes](KAN-36-Staff-Wireframes.drawio) · [UML sequences](KAN-36-Staff-Sequences.drawio) · [Logical data extension](KAN-36-Staff-Data.drawio) · [Existing admin assignment view](KAN-15-Access.drawio)

Open the wireframes in draw.io and follow the buttons between W1 and W5. W3 compares four alternatives. Real staff see one active role. The fictional S005 has multiple assignments for the switch test only. The separate S009 administrator reviews a denial.

| Preview | Review focus |
|---|---|
| [W1 · Staff sign-in](KAN-36-W1.png) | Generic rejection, retry and unavailable service |
| [W2 · Choose a workspace](KAN-36-W2.png) | Use one active role, limited to the current grants |
| [W3 · Role landing screens](KAN-36-W3.png) | Four alternative views shown side by side |
| [W4 · Sign-out and loss of access](KAN-36-W4.png) | Revoke, clear, reselect or lock the screen |
| [W5 · Audit review](KAN-36-W5.png) | Example E602 and a read-only audit view |
| [S1 · Authenticate a staff account](KAN-36-S1.png) | Verify credentials before listing grants |
| [S2 · Activate or change a workspace](KAN-36-S2.png) | Check and rotate the current context |
| [S3 · Verify a customer and confirm supply](KAN-36-S3.png) | Check customer, scope and atomic supply again |
| [S4 · Scope inventory and management reports](KAN-36-S4.png) | Filter inventory and reports before aggregation |
| [S5 · Review the audit trail](KAN-36-S5.png) | Audit the reviewer and deny prohibited actions |
| [S6 · End or invalidate a session](KAN-36-S6.png) | Separate logout, expiry and revocation |
| [D1 · Sessions, grants and events](KAN-36-D1.png) | Logical extension to KAN-21 |

## Authentication and session boundary

Propose ASP.NET Core Identity for preconfigured accounts in the .NET API. Link its stable local subject and issuer to Staff.identity_ref. Keep credentials in the identity store. Do not duplicate them in Staff or implement custom password handling. A managed identity provider is an alternative if the university requires single sign-on. It would add tenant registration and account mapping to the demo.

The browser uses the Next.js origin over HTTPS. Server-side Next.js forwards only approved requests to the API over HTTPS. Strip incoming identity headers. The API owns authentication and authorisation even when called directly. Never trust browser role, store or user claims. Identity API, Access API, Supply API, Query API, Admin API and Session API in the sequences are responsibilities of one service.

1. **Sign in.** Protect login and state changes with an antiforgery token and origin checks. Throttle repeated attempts. Use the same rejection for bad credentials, unknown or disabled accounts. Announce the message, keep visible labels and focus the error summary. Clear the password. No persistent sign-in on shared counters.
2. **Select scope.** After success, issue a new opaque server-backed cookie limited to workspace selection and logout. Use Secure, HttpOnly, SameSite=Lax, path / and no Domain. Forward only the intended session cookie. Keep no bearer token or customer record in browser storage. When no grant is active, offer support and logout. Bind a chosen grant to its owner and current dates. Rotate the session on activation and switching. Invalidate its previous handle and customer match.
3. **Operate.** On every call, verify the session, account status, context version, action, current grants and target ownership. A stale tab must supply the expected version and cannot act under a newly selected scope. Discard late replies for an earlier context. Return 401 for missing or expired authentication and 403 for denied scope. Do not return protected fields or counts. A denied operation alone does not revoke a valid role.
4. **Leave.** Configurable demo defaults are 15 minutes idle and eight hours absolute, with a warning two minutes before the earlier deadline. Server time controls both limits. Polling must not extend idle time. Revoke on logout, disablement or password reset. Recheck permissions after assignment changes. Clear screens, in-memory state and other tabs on exit. Use no-store responses and check access again on browser restore. If logout cannot be confirmed, lock locally and retry. Never replay a pending supply on sign-in.

A server-side session adds a lookup but lets a store revoke access before the next operation. A long-lived token carrying roles alone would leave stale authority until expiry. Test the extra lookup against N04. Confirm platform support, reset procedures and stronger administrator authentication before any use beyond the classroom.

## Authorisation by active context

| Role | Allowed operations and scope | Example denial |
|---|---|---|
| Counter Staff | One active store. Submit ID, name and DOB for an active customer. After server match, inspect that customer's shared history across stores. Read usable totals. Check product evidence, confirm Ready, cancel safely or recover at this store. | Reject an A receipt from B, an expired assignment, a stale revision or a missing product check. |
| Inventory Staff | One assigned store at a time. Read batches, expiry, usable stock and the below-ten warning. | S005 at B requests customer history. Return no profile and record E602. |
| Manager | Explicit subset of current Manager assignments. Read stock and completed reports. Apply scope before filters, counts and pagination. | A-only manager asks for A and B. Reject the whole request without B rows or totals. |
| System Administrator | Current organisation grant. Review audit, inventory and limited reports across stores. Account, grant, store, catalogue and settings management remain dashboard extensions. | No self-elevation, health profile, confirmation, ID override, audit edits or deletion. A separate Counter assignment and fresh match are necessary for supply. |

A person cannot combine permissions from inactive roles. Recheck current authority inside the write transaction. Serialize a concurrent revocation against that decision. If revocation wins, no supply occurs. If a supply committed first, keep its audit trail. After a lost reply, an authorised operator checks the original request and handover status. A retry returns the existing receipt. No second movement or confirmation event is created.

## Logical data and audit

D1 extends the [operational dictionary](../erd/Data-dictionary.md). These are proposed records, not migrations. Use UTC instants, inclusive starts and exclusive ends. Preserve historical references.

| Record | Constraints |
|---|---|
| Staff and Assignment | Existing staff identity and dated store role. Identity account must be enabled. Store roles exclude System Administrator. |
| OrganisationGrant | Unique grant ID, staff FK, System Administrator role, active_from and optional active_until. No store wildcard. End grants without rewriting history. Prevent overlapping grants of the same kind. |
| StaffSession | Internal ID separate from the cookie secret, staff FK, context_version, optional grant FK, expires_at, last_seen and optional revoked_at. Keep session credentials in the protected ticket store. Zero grants means selection only. |
| SessionAssignment | Composite session and assignment key. All selected assignments belong to the session owner and one role. One for Counter or Inventory, one or more for Manager. Mutually exclusive with an organisation grant. |
| AuditEvent | Unique event ID, UTC time, optional actor staff FK, scope snapshot including effective role and store or grant references, action, outcome, controlled reason, optional opaque target and independent correlation ID. No session FK. Unknown attempts have no actor. |

**Evidence example** · E602 at 09:12:43 UTC on 15 January 2027 records S005, Inventory Staff at B, HistoryRead, Denied, ROLE_DENIED and correlation C84. No customer fields are retained. S009 opening this page generates a separate AuditRead event. Recording the event does not trigger another audit read.

Record sign-in outcomes, grant selection and changes, access denials, profile reads, stock views, report searches, verification results, confirmation, recovery, cancellation, audit review, timeout and logout. Record administrative changes with target, scope and effective dates. Never record passwords, raw cookies, tokens, ID scans, document numbers, DOB, medication, diagnoses, free-text queries or request bodies. Derive actor and time on the server.

**Integrity and availability.** Give the application insert-only event writes and a separately restricted read path. No role can edit or delete events. Keep access to the audit view bounded by date and page size. Use a separate maintenance identity for any approved retention action. Agree retention and disposal with the project lead before using assessment evidence. An append-only application interface alone cannot prevent a database owner changing records.

- Commit a successful supply or grant change and its audit event together. On failure roll back both. Log a refusal or confirmed rollback in an independent transaction. For unknown commit status, reconcile before classifying failure.
- Before releasing protected data or a new session, require a durable event. If unavailable, withhold the result, return a temporary failure and send a minimal operational alert through an independent channel. Never grant access on logging failure.
- Deny invalid requests and honour session revocation even when audit storage fails. If revocation itself is unavailable, lock the UI, block unverified sessions at the API and retry. Track missing evidence for reconciliation.

## Walkthrough and future tests

| Trace | Expected evidence using fictional data |
|---|---|
| W1–W2, S1–S2 | Unknown and disabled accounts give the same visible response. A valid identity without grants cannot read business data. A forged grant fails. Old tabs fail after a switch. |
| KAN-4, KAN-5, S3 | Mismatch clears old history. A correct C001 match at B reveals permitted prior lines from A. Revoke the assignment and verify the next read returns nothing. |
| KAN-6, KAN-9, S4 | B stock excludes A. Ten gives no warning and nine does. History read by Inventory produces E602. |
| KAN-7, KAN-8, S3, S6 | Reject missing evidence, stale context and expired authority. Simulate event-write failure and check zero deductions. Lose the reply after commit and recover one receipt. |
| KAN-10, S4–S5 | Compare A-only, A+B and organisation reports. Confirm scope precedes aggregation and no clinical details appear. Only the administrator reads E602. |
| W4–W5, S5–S6 | Deny administrator supply and self-grant. Inspect a redacted review event. Try a revoked cookie, idle expiry, back navigation and audit outage. Verify keyboard navigation and screen-reader announcements. |

Capture actual outcomes, reviewer, date, revision and discrepancies in the [testing evidence](../../04-testing/Testing-Strategy.md). No software test or peer acceptance is claimed. Refine login, permission enforcement and audit delivery separately from the dashboard before estimating work.

Design references include OWASP guidance on [authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [session management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), [CSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) and [logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

## KAN-4 · Customer verification boundary

The browser submits ID, name and date of birth together. Only the API can establish authority. No profile lookup precedes the match. An authenticated Counter assignment and valid proof are required before changing a slot.

1. Lock the session and commit the next generation with its binding cleared. Count attempts in an atomic in-memory rolling window per staff ID shared by both match routes. A throttled attempt leaves the slot empty and performs no customer lookup. Return the remaining whole seconds rounded up. Do not queue, lock the account or extend the window for rejected requests. The single-process limit resets on restart. Multiple instances would require shared enforcement.
2. For an admitted attempt apply exact ID and birth date plus normalised full name. Recheck session, assignment, context, generation, active registration and identity version before committing. A new match writes draft, pass, binding and audit atomically. A recheck binds the current revision of the same request. A late result cannot create a draft or overwrite a newer binding.
3. Validate the binding again before profile, history and protected processing. Clear it on customer change, failed match, switch, revocation, logout, expiry or terminal outcome. Check version equality even before cleanup. Keep the generation and evidence. Session expiry governs the maximum lifetime. Receipt recovery remains separately authorised.

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification)
