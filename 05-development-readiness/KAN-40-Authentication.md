# Staff sign-in at a shared counter

[KAN-43 · Backend session checks and handover](KAN-43-Backend-Sessions.md)

[KAN-45 · Session mappings and disposable MySQL results](KAN-45-Session-Persistence.md)

[Sprint 1 story KAN-40](https://enterprisesystems-2026.atlassian.net/browse/KAN-40) · US12 · N01 and N05 · 3 points including all four subtasks

**US12 remains in refinement.** KAN-45 persistence and KAN-43 backend checks passed on disposable databases. KAN-44 and KAN-46 remain open. The cases below still require integrated acceptance. A staff member who leaves the counter must be able to end access for every tab in that browser session. The next person must authenticate and select their own workspace.

[Access design and W1/W4](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/access/README.md) · [OpenAPI](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/openapi.yaml) · [Database conventions](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/03-system-design/contracts/Database-conventions.md) · [Fixtures](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/Synthetic-test-data.md)

## Delivery order and boundaries

1. Chamara completed [KAN-45](https://enterprisesystems-2026.atlassian.net/browse/KAN-45). Agree the grant references with KAN-41, inspect existing mappings and rehearse the schema on disposable MySQL 8.4. Keep EF Core 10 migration history in the API alone. The database repository owns reset and reconciliation guidance.
2. Chamara uses those mappings in [KAN-43](https://enterprisesystems-2026.atlassian.net/browse/KAN-43). The .NET 10 host handles HTTPS, request validation, antiforgery and cookie transport. A session service coordinates a clock, throttle, Identity verifier, grant reader, ticket store and event writer. EF Core owns the transaction. Keep policy decisions out of HTTP handlers. Use the existing host without introducing a separate identity service.
3. The frontend lead owns W1/W4 in KAN-44. The project lead independently exercises KAN-46 with both developers. Agree the warning clock, retry display and failure examples before moving to Ready for Dev. Use policy tests until real business routes exist. Repeat against integrated routes before claiming end-to-end coverage.
4. KAN-41 owns workspace activation, version checks and scope changes. It and KAN-42 reuse the writer. Audit browsing belongs to KAN-42. Guest access, customer accounts, registration, password recovery UI and clinical operations are outside this story.

## KAN-43 · Browser and API agreement

Use the existing /api/v1 prefix. Expose one HTTPS browser origin through the frontend proxy. Validate the configured public scheme, host and port on every mutation, including login and logout. Trust forwarded headers only from configured proxies. Reject missing or mismatched Origin and invalid X-CSRF-Token before changing state. Never allow a wildcard credentialed origin.

| Request | Outcome and invariant |
| --- | --- |
| GET /session/csrf | 200 with browser-bound token. Anonymous bootstrap conveys no staff authority. Refresh after rotation. |
| POST /session | Accept username and password only. Verify through ASP.NET Core Identity, check enabled staff and current grants. Rotate the anonymous handle. Return 200 with staffId, displayName, grants, empty active, contextVersion 1 and expiresAt. Never select a default role. |
| GET /session | Recheck ticket, security stamp, expiry, revocation and grants. Return 200 for a live session. Polling and token refresh never extend idle time. Deny operational access before selection even when there is only one grant. |
| POST /session/logout | Revoke the current session server-side, invalidate the ticket and expire the browser cookie. Return 204 with no body on confirmed success. Reject replay. |

Use one nonpersistent opaque `__Host-pms` cookie with Secure, HttpOnly, SameSite=Lax, Path=/ and no Domain. No second Identity login cookie. Keep the protected ticket server-side and its lookup handle separate from the internal row ID. Never expose credentials to browser storage. Send Cache-Control no-store on session and protected responses. Return only the contract Problem fields type, title, status, code and correlationId on failure.

**Project defaults for the local demonstration**

- Use server UTC. Set expiresAt to the fixed eight-hour ceiling. Expire at or after the earlier of that ceiling and last_seen plus 15 minutes. Only successful, deliberate protected activity advances last_seen. Guard updates against concurrent revocation and stale timestamps. Never revive an expired row. Disablement and password reset invalidate all affected sessions.
- W4 warns two minutes before the earlier deadline. Track acknowledged activity across tabs without storing secrets. With no reliable activity timestamp after restore, lock conservatively and revalidate. On logout or expiry clear protected views and cached data in every tab, including back navigation. If logout times out, stay locked. Check GET /session, retry logout with fresh proof if live and require fresh sign-in after invalidation. Never replay pending work.
- After five failed credential checks in a rolling 15 minutes per normalised login, block the sixth, including for unknown names. Clear that failure window on success. Independently allow 30 login attempts per trusted source per rolling minute. Return 429 rateLimited with Retry-After in whole seconds rounded up until both limits permit a retry. Use bounded, expiring, keyed pseudonymous counters with atomic admission for this single instance. No permanent account lockout. Restart clears counters. Require shared enforcement before scaling out.

## KAN-45 · Persistence and failure handling

Use InnoDB, UTC DATETIME(6), explicit foreign keys and the existing ID conventions. These are logical mappings for review. Create no second copy of an existing entity.

| Mapping | Constraints and access path |
| --- | --- |
| Identity account → staff | Unique staff.identity_ref maps an immutable provider subject within its issuer to one staff ID. Password hashes and security stamps stay in Identity. Fail closed for missing or disabled mappings. |
| staff_assignments and organisation_grants | Staff FK, role, inclusive active_from and exclusive nullable active_until. Index by staff, role, store where applicable and start. Serialise conflicting writes per staff and reject overlaps for the same scope. System Administrator uses an explicit organisation grant, never a store wildcard. |
| staff_sessions | Internal PK, staff FK, context_version starting at 1, optional organisation grant FK, expires_at, last_seen, nullable revoked_at and unique protected ticket lookup digest. Index staff and revocation for invalidation, expiry for cleanup. Invalidate on stamp change. |
| session_assignments | Composite PK of session_id and assignment_id, both FKs. Start empty. On activation check ownership, dates and one role in the same transaction. Counter or Inventory selects one store, Manager a granted subset. No selection alongside an organisation grant. Remove links on session cleanup only. |
| audit_events | Independent event PK, at_utc, nullable actor staff FK, effective scope snapshot, action, outcome, controlled reason, optional opaque target and correlation_id. Unknown actor stays null. No session FK or cascading evidence deletion. Index (at_utc, event_id), (action, at_utc, event_id) and correlation_id. |

Commit the new session, protected ticket and success event together before issuing a cookie. On failure roll back and return 503 auditUnavailable or unavailable as appropriate. Record denials separately from rolled-back work. If evidence storage fails, deny access, alert and reconcile missing evidence. Never undo revocation to preserve an audit insert. If revocation cannot be verified, withhold protected output and keep the client locked.

The runtime writer needs INSERT only on audit_events. KAN-45 verified this on local pms_dev with table-specific permissions. Repeat verification for each new environment. Reserve reads for an authorised audit reader. Exclude credentials, tokens, cookies, request bodies, patient data and raw login identifiers from events, errors and diagnostic logs.

## Planned acceptance checks

Freeze 15 January 2027 at 09:12:43 UTC. Reset synthetic data, clock, counters and browser state between cases. Use the KAN-87 disposable test target only, never pms_dev. KAN-43 owns HTTP and policy checks, KAN-45 owns persistence assertions. KAN-44 and KAN-46 verify the browser outcomes together.

| Case | Exercise | Expected evidence |
| --- | --- | --- |
| T01 · AC1 | Bootstrap and sign in S001, then read session and try business access | 200, rotated cookie and one success event. Counter A available, active empty, version 1. Old handle fails. Business access returns 403 accessDenied. |
| T02 · AC1 | Sign in S010 and test grants at both date boundaries | 200 with no grants for S010, support and sign-out only. Include grants at start and exclude at end. Reject foreign, mixed and overlapping selections in mapping tests. |
| T03 · AC2 | Compare unknown name, wrong password, S008 and unmapped account | Same 401 unauthenticated shape and message, comparable verification work, no new staff session. Unknown event has no actor. |
| T04 · AC2 | Try failures 1–5, attempt 6, then retry at window end. Repeat with 31 distinct names from one source | 401 then 429 with delay, admission at expiry. Source limit also returns 429. Concurrent requests cannot bypass caps. |
| T05 · AC4 | Missing, foreign or wrong-port Origin, missing or stale token on login and logout | 403 accessDenied, no session change. Valid proof with malformed JSON gives 400 invalidRequest and well-formed invalid login fields give 422 invalidInput. |
| T06 · AC3 | Poll while idle, then repeat with qualifying activity every ten minutes | Idle warning 09:25:43, rejected at 09:27:43 with 401. Active run warns 17:10:43 and ends 17:12:43 even after renewal. Check just before and exactly at each deadline. |
| T07 · AC3 | Two tabs for S001, independent S007 browser. Log out, restore history and replay old cookie | 204, expired cookie and revoked row. Both S001 tabs clear, replay gives 401. S007 stays live. Disablement and stamp change separately invalidate existing access. |
| T08 · AC3 | Drop logout response before and after commit, race a late activity update | Stay locked during uncertainty. Reconcile live versus revoked session, never restore protected data. A late write cannot undo revocation. |
| T09 · AC4 | Fail success-event persistence, then fail logging during logout and simulate unavailable revocation storage | Login returns 503 auditUnavailable with no issued session. Durable revocation survives logging failure. Unverified state gives 503 unavailable and a locked screen. Verify operational alert. |
| T10 · AC2/4 | Rebuild schema twice from clean databases, remove expired sessions, inspect grants and captured diagnostics | Same constraints and fixture counts. Session links cleared, events retained. Runtime audit update and delete denied. No secrets or clinical values in captured output. |

Attach redacted HTTP outcomes, test run reference, fixture counts, negative permission checks and two-tab evidence to the relevant subtasks. Record actual results and defects separately. A passing API check alone cannot close the parent story.

## Decision references

The timeout and throttle numbers are configurable project choices. Review the [OWASP authentication guidance](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html), [session guidance](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), [ASP.NET Core antiforgery guidance](https://learn.microsoft.com/en-us/aspnet/core/security/anti-request-forgery?view=aspnetcore-10.0) and [rate limiting guidance](https://learn.microsoft.com/en-us/aspnet/core/performance/rate-limit?view=aspnetcore-10.0) when implementing.
