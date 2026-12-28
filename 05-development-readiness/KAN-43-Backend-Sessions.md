# KAN-43 · Backend authentication and session checks

28 December 2026 · [Jira KAN-43](https://enterprisesystems-2026.atlassian.net/browse/KAN-43) · [API review](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/9) · [Session acceptance plan](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-40-Authentication)

**Done · Backend only.** [PR #9](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/9) merged into dev and [API promotion](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/10) published the same files on main. KAN-40 retains its three points. These results cover the .NET backend on disposable MySQL only. No frontend work, workspace activation, production deployment or pms_dev upgrade is included.

## What the browser will need

| Request under /api/v1 | Result |
| --- | --- |
| GET /session/csrf | Save the token in memory. Retain the antiforgery cookie. Refresh after sign-in and sign-out. |
| POST /session | Supply JSON username and password, the exact trusted Origin and X-CSRF-Token. A 200 returns current grants, empty active scope, version 1 and UTC absolute expiry. The opaque __Host-pms cookie is Secure, HttpOnly, SameSite=Lax and scoped to /. |
| GET /session | Read grants again without extending idle time. On 401 clear protected state. The default 15-minute idle limit and eight-hour ceiling are server enforced. |
| POST /session/logout | Send current proof. On 204 discard local state. If the outcome is uncertain, stay locked and reconcile with GET before retrying. |

For the direct API the development origin is https://localhost:7100. Configure the actual public origin at integration. Use one generic 401 for invalid, unknown, unmapped or disabled accounts. Display the Retry-After seconds on 429. Five unsuccessful checks for the same normalised login within 15 minutes block the sixth. The independent source limit is 30 per minute. A 403 requires checking origin, proof or scope. A 503 withholds access. Use the correlation ID for investigation. Never include passwords, tokens or cookie values in evidence.

## Data and security decisions

The additive migration `20261228082626_StaffCredentials` creates staff_accounts with an issuer-qualified identity reference, unique normalised name, password hash, security stamp and enabled flag. The service uses the ASP.NET Core Identity password hasher and name normaliser over a dedicated EF table. It does not implement registration or a password reset interface. When administering accounts rotate the stamp and revoke sessions on security changes. Each session read checks the live enabled state and stamp. The server stores a digest of the protected cookie in staff_sessions. No default role or store is activated.

The HTTP test account receives SELECT only on staff_accounts alongside the published KAN-45 runtime grants. The migration identity prepares synthetic fixtures. A valid login commits session and event before issuing the cookie. Logout persists revocation independently so loss of audit storage cannot restore the session. An audit error emits a reference for reconciliation.

## Backend evidence for KAN-46

[Tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/a1b45ce8ffe7d17bf2c80b5306e667623a045f00/tests/PrescriptionManagement.Api.Tests/SessionApiTests.cs) · [Run order and isolation](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/a1b45ce8ffe7d17bf2c80b5306e667623a045f00/README.md)

| Scope | Observed result |
| --- | --- |
| T01–T02 | Restricted session with current synthetic grants. S010 received an empty grant list. A business path returned 403 at the guard. Real business routes remain pending. |
| T03–T05 | Wrong, unknown, disabled and unmapped accounts returned the same rejection. The sixth attempt returned 429 with a 900-second delay on a frozen clock. Missing proof, wrong port and pre-rotation proof failed. Unexpected fields and blank username failed. Source quota checked separately with a controlled clock. |
| T06–T08 | Polling at minute 14 did not prevent expiry at 15. An artificially recent activity timestamp did not bypass the eight-hour ceiling. Replaced and revoked cookie replays failed. Stamp change and disabled account invalidated access. Browser tabs, network interruption and UI warnings remain untested. |
| T09–T10 | A test interceptor simulated failed audit saves during login, read and logout. No new session survived the failed login and logout still revoked access. Checked persisted audit data for synthetic password and cookie values. This does not simulate a full server outage. |

Revision `a1b45ce8ff` passed locked restore, Release build with warnings as errors, formatting and migration drift checks. Nine offline tests passed. All three gated checks passed separately on both databases. All temporary schemas and users were removed and cleanup was verified.

The test host uses HTTPS semantics in process and real MySQL 8.4 on loopback with CA verification. Each target upgraded the KAN-45 schema, applied migrations again and ran persistence and HTTP checks with separate accounts. Target A also rolled back and rebuilt before seeding. Use the local KAN43-local.ps1 harness only on the prepared workstation. No admin credential belongs in API configuration.

## Merge review

The original throttle cleared later reservations if they shared the timestamp of an earlier successful attempt. The fix orders attempts under the existing lock. A regression test verifies that four later failures survive the earlier success and that the next failure reaches the cap.

One verification run stopped when a temporary account ownership check returned no value. Cleanup was confirmed before a fresh run passed on both targets with the ownership checks intact. No separate teammate approval is recorded.

## Before broader use

The second migration is pending on pms_dev. Review the pending SQL before applying it. Supply the runtime account with SELECT only on the new table and provision synthetic credentials separately. The host never migrates or seeds automatically. Rate counters reset on restart and use the connection address. Plan trusted proxy handling, shared counters and protected shared keys before multi-instance hosting. KAN-41 owns workspace policy. KAN-44 and KAN-46 retain client and independent acceptance work.
