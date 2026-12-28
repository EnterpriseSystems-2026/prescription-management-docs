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

Each schema finished with the KAN-53 fixture request plus three new drafts, zero live sessions and zero bound slots. No changes were applied to pms_dev.

**Remaining checks.** KAN-54 owns independent acceptance. A real network loss during commit and recovery from a complete database outage remain untested. The current flow supports empty drafts. Medication history, line selection, product-specific verification, confirmation and frontend work remain separate.
