# KAN-47 · Backend workspace authorisation

[Backend subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-47) · [API review](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/13) · [US13 scope and cases](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-41-Workspace-Authorisation) · [Test source](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/2117628ecd667baebccb327105ad4805ed9cef58/tests/PrescriptionManagement.Api.Tests/WorkspaceTests.cs)

**Done · Sprint 1 · 28 December 2026.** [API #13](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/13) merged into dev and [API promotion](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/14) merged into main. [Docs #85](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/85) records the review. The source branch was `feature/KAN-47-workspace-authorisation`. KAN-41 retains its five points. All verification below used a test host and disposable local MySQL. No frontend, live pms_dev upgrade or deployment.

## Selection and session recovery

1. Sign in and refresh antiforgery proof. Use the latest session response to obtain grant IDs and contextVersion. Available grants are choices, never an implicit workspace.
2. PUT /api/v1/session/workspace requires HTTPS, the configured Origin, X-CSRF-Token, X-Context-Version and an application/json object containing only grantIds. For S001 with the documented G1 assignment, send `{"grantIds":["G1"]}` at version 1. Accept 1–100 distinct identifiers.
3. A successful choice returns 200, a replacement cookie, active IDs and the next version. The original absolute deadline remains fixed. Refresh proof before the next mutation. GET /api/v1/session reports the current selection without refreshing the idle timeout.
4. Any switch invalidates previously bound encounters by changing the version. The server checks the protected ticket, account stamp, session and dated grants again. Loss of one active grant clears the entire selection, including a Manager's other stores. No automatic fallback.
5. For a staleContext response reload the session. For contextRevoked clear cached results before reselecting. On authentication loss sign in again. Never replay an uncertain business write. These are handoff requirements for KAN-48.

## Policy boundary

The session group has explicit metadata. Other /api/v1 routes require a WorkspacePolicy and current context version. An unclassified route is denied. The guard checks the role before resolving targets, checks the actual resource owner against the selected stores and supplies AuthorisedScope to the handler only after the required audit succeeds. Invalid input gives 400 or 422. Denied scope returns 403 without rows or totals. Invalid authentication, stale version and audit failure return 401, 409 and 503 respectively.

| Role | Verified policy fixture | Rejection |
| --- | --- | --- |
| Counter | S004 selected B. A request owned by B passed the store and role check. A separate policy test accepted an exact encounter binding. | A-owned request, batches and unmatched history were denied. Changing the customer, request, revision, session, store or version invalidated the match. |
| Inventory | S005 read B inventory. In a separate W2 override the same identity switched Counter A to Inventory B. S011 switched between assigned stores. | Mixed roles, two simultaneous inventory stores, old proof, old handle, stale version, history and supply failed. |
| Manager | S006 selected A, then explicitly selected A+B. An omitted filter initially resolved to A alone. | S003 and A-only S006 could not obtain A+B. Ending B cleared both S006 selections and advanced the version. |
| System Administrator | S009 selected only the organisation grant. Audit and limited report checks passed. | Supply and medication history failed. A foreign organisation grant and caller-supplied role were rejected. |

## Reproduction and results · 28 December 2026

Follow the [API README](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/2117628ecd667baebccb327105ad4805ed9cef58/README.md) using isolated MySQL 8.4 schemas. Run the migration, persistence, session HTTP, grant integrity and workspace HTTP checks in that order on each target. This workstation uses KAN47-local.ps1 outside Git. The production host contains no fixture handlers. The tests use the actual session routes through ASP.NET Core TestServer and synthetic targets for business operations.

- Release build with warnings as errors, formatting and EF drift checks passed. Fifteen offline tests passed. All five gated checks ran separately on each of two fresh databases.
- The workspace HTTP suite added ten committed selection events on each target after the four persistence changes. A failed audit save withheld protected output and rolled back selection. The previously valid version could be used again. The S005 denied history event was found. Zero live sessions remained. Cleanup verified removal of the temporary schemas and users.
- No new migration was needed. Test results cover role decisions and permitted store sets. Actual report totals, inventory rows, prescription transitions, identity evidence and clinical retrieval belong to their own stories.

## Merge review

The review checked that the live grants bound the requested stores, the prior cookie stopped working after a switch, and a failed audit write withheld the response. The rerun passed all 15 offline tests and all five checks on each of two disposable databases. Both were removed.

| Synthetic request | Expected and observed result |
| --- | --- |
| S006 with A selected asks for A+B | 403 without report data |
| S006 loses B while A+B is active | 403 contextRevoked, then an empty selection at version 4 |
| S005 replays the cookie from before the role switch | 401 |
| S009 attempts supply | 403 |

The workspace HTTP test checks the persisted denial for S005 medication history. The test databases are disposable. No live clinical evidence or browser acceptance is claimed.

## Integration obligations

Real handlers must derive owner, customer and encounter evidence from trusted stored data. Apply AuthorisedScope.Stores before counts, filtering and pagination. For organisation requests resolve actual catalogue stores explicitly. Do not treat an empty set as a wildcard. Keep authorisation and clinical eligibility separate. Revalidate protected writes within their transaction and record the committed outcome. The current guard records entry checks and cannot guarantee a later write succeeds.

There is no persisted customer encounter to delete yet. A future encounter must match the session, context version, store, request, customer and revision. Repeat W06 on the real customer endpoints. KAN-48 and KAN-50 retain browser and independent acceptance work.
