# KAN-51 · Customer verification and encounter management

[Work item](https://enterprisesystems-2026.atlassian.net/browse/KAN-51) · [API PR #17](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/17) · [HTTP tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/239a6c89e4076727e4b564079bf038bb7143fe59/tests/PrescriptionManagement.Api.Tests/CustomerApiTests.cs) · [Setup and grants](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/239a6c89e4076727e4b564079bf038bb7143fe59/README.md)

**28 December 2026 · Sprint 1 · Done.** KAN-51 covers the backend for US01 and R01. KAN-4 remains in refinement at three points. KAN-52 and KAN-54 remain open. Completing this subtask leaves 29 points in Sprint 1 and 36 in Sprint 2.

**Review outcome.** API PR #17 merged into dev and [API PR #18](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/18) promoted the same tree to main. [Docs PR #97](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/97) records the review. No blocking issue was found in the three routes. The Debug rerun passed all 18 offline checks and all seven integration checks on each of two fresh schemas. Cleanup was verified. The single-process limit and untested recovery scenarios below remain constraints.

## What gives a Counter permission to read a profile?

1. **Match the registration.** POST `/api/v1/prescriptions` requires an active customer, exact case-sensitive ID and birth date, and matching full name. Use NFC, trim and collapse whitespace, then compare ignoring case ordinally. Retain accents, punctuation and name order. A pass creates a revision-one draft (201 with Location). Unknown, inactive and wrong answers share 403 matchFailed.
2. **Limit attempts by staff ID.** Five attempts in a rolling 60 seconds cover opening and rechecking, including failures. Switching stores or signing back in keeps the count. Attempt six returns 429 and Retry-After. The window is in memory on one API instance. Restarting resets it. Multiple instances would need a shared limiter.
3. **Check identity version.** GET `/api/v1/customers/{customerId}` requires X-Request-Id and the current X-Context-Version. Check the active registration and stored identity_version against the snapshot. Editing and restoring the name still invalidates the earlier pass.
4. **Bind one encounter per session.** After transport validation and authorisation, commit an empty session_encounters slot with a new lookup_generation before comparison or throttle refusal. Recheck session, grant, assignment and generation before binding. Persist the outcome audit, successful verification, binding and any new draft together. POST `/api/v1/prescriptions/{requestId}/verifications` accepts customerMatch with expectedRevision, name and birthDate for the assigned draft. A successful recheck restores access without creating another draft.

Both writes require session proof and trusted Origin. The server selects the assignment. A workspace change, logout or superseding session invalidates the binding. On clearance failure, expire the browser cookie and attempt independent server revocation. An unavailable database can prevent revocation. Verify session state after recovery and reconcile ambiguous commits using the audit reference before retrying.

## Backend evidence

The Release run passed 18 offline checks. The seven database tests ran separately in order on each of two disposable local MySQL 8.4 schemas. Both passed and were removed. Use the KAN-53 runtime grants on session_encounters before the first session HTTP test because logout now clears encounters. EF reported no pending model change.

| Cases | Observed with synthetic fixtures and the HTTPS test host |
| --- | --- |
| CV01–02 | C001 opened a draft. Age changed from 26 to 27 on the store birthday. C002 with the same name remained distinct. Profile sections distinguished recorded, unknown and reviewed empty. |
| CV03–05 | Missing, inactive, wrong-case ID and incorrect answers failed without a new draft. The old profile was denied. Invalid dates and blank names returned 422. A client-supplied role returned 400. |
| CV06–07 | Inventory, manager and administrator could not open a draft. Switching to B prevented reading or rechecking A’s request. Stale revision returned 409. Restoring a changed identity required fresh verification. |
| CV08 | A delayed successful match lost to a newer mismatch and returned 409 without adding a draft. Injected audit failures withheld the profile and rolled back draft creation. Failed clearance returned 503 and the following read returned 401. |
| CV09 | Missing Origin or CSRF proof returned 403. The sixth admission attempt returned 429. The limiter test admitted five of six concurrent attempts and checked independent staff and expiry. |

Each schema finished with the KAN-53 fixture request plus three new drafts, zero live sessions and zero bound slots. Those disposable runs left pms_dev untouched. The later local run is recorded below.

**Remaining checks.** KAN-54 owns independent acceptance. A real network loss during commit and recovery from a complete database outage remain untested. The current flow supports empty drafts. Medication history, line selection, product-specific verification, confirmation and frontend work remain separate.

## Live HTTPS checks on pms_dev

**28 December 2026 · Passed for the tested backend paths.** We built [API main at c5693ea](https://github.com/EnterpriseSystems-2026/prescription-management-api/commit/c5693eab74480c441bd5796526b26093ed91dadb) in Release and started the local host with its restricted runtime account. MySQL 8.4.13 and the API were initially stopped. Both were stopped again after reconciliation. No schema, permissions or fixture identities were changed.

### Reproduction and observed results

Run `dotnet build src/PrescriptionManagement.Api -c Release --no-restore -warnaserror` from the API repository. Start the configured local MySQL service and HTTPS host. Check `GET https://localhost:7100/health/ready` (200) and the three routes in OpenAPI. Record starting counts before repeating. A successful opening **persists another draft**. Use a disposable target for repeated regression runs.

Use separate cookie jars, fetch fresh CSRF proof for writes and send the configured Origin. Sign in, select the account's own workspace at version 1 and send version 2 for business calls unless testing a stale context. Use the returned request ID on profile reads. The test client checked no-store on the business responses and the five-field problem shape on refusals.

| Check | Observed over HTTPS |
| --- | --- |
| Role boundary | S002 Inventory, S006 Manager and S009 Administrator received 403 accessDenied on opening. The S002 test was repeated after correcting the client’s decoding of problem responses. Both calls were denied. |
| S001 Counter at A | Missing proof returned 403, an extra role field 400 and stale context 409. C001 with mixed case and extra spaces returned 201 with Location and revision 1. The profile returned 200, age 26 and the expected allergy and condition. Substituting C002 in the URL returned 404. |
| Clear on failure | C999, inactive C003 and C002 with the wrong birth date all returned 403 matchFailed. After C999 the slot was empty at generation 2 and reading C001 returned 403. |
| Limit across routes and sessions | Rechecking C001 passed at generation 5 on the same request. Attempt six returned 429 with Retry-After 60 and generation 6 was empty. The old read returned 403. Signing in again still returned 429 with 59 seconds remaining. |
| Recovery after expiry | A fresh session could not read C001 before rechecking. Revision 2 returned 409 staleRevision. A wrong name returned 403 and recorded a failed check. Correct answers at revision 1 returned 200 on the original request and restored the profile. |
| Replace and invalidate | Same-name C002 opened separately and denied the old C001 read. Both C002 sections were unknown. C004 had two reviewedEmpty sections. Reselecting A cleared the slot. The old context returned 409 and the current context without a binding returned 403. |

### Retained synthetic evidence

| MySQL measure | Before | After |
| --- | ---: | ---: |
| Drafts | 0 | 3 |
| Verification events | 0 | 6 |
| Encounter rows / bound | 0 / 0 | 3 / 0 |
| Staff sessions / live | 10 / 0 | 17 / 0 |
| Audit events | 55 | 115 |

C001 has three passes and one failed recheck. C002 and C004 have one pass each. All three requests remain revision-one drafts under the Counter assignment at A. No C003 or C999 draft was created. All seven logouts returned 204. All four identity versions remained 1.

Audit correlation prefixes include `30884dac` for the first opening, `815bf271` for throttling and `b0db8d11` for stale revision. No tested fixture name or birth date was found in the new audit reason, target, scope, action or outcome fields. These are backend observations only. S001 has no second store grant, so the cross-store case remains covered by the disposable suite. KAN-54 retains independent acceptance.
