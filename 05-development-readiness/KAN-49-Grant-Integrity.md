# KAN-49 · Database grant integrity

[Database subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-49) · [API review](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/11) · [KAN-41 acceptance matrix](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-41-Workspace-Authorisation) · [Tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/5467a925be6865275a4bdd6903c1acd5a3a3af69/tests/PrescriptionManagement.Api.Tests/GrantIntegrityTests.cs)

**In Progress · Sprint 1 · US13.** Persistence work is on feature/KAN-49-grant-integrity for review. The five points stay on KAN-41. The application host has no new routes or service registrations. No changes to pms_dev or frontend.

## What is enforced where

| Boundary | Enforcement |
| --- | --- |
| Existing MySQL constraints | KAN-45 composite ownership keys, one role, valid date order, membership uniqueness, a single operational store except Manager, exclusive organisation scope and cascading selection cleanup. The migration chain remains SessionPersistence and StaffCredentials. |
| GrantMaintenance | A privileged provisioning transaction locks the staff row exclusively, checks both identifier sources and refuses overlapping periods for the same staff, role and store or organisation scope. Dates are UTC at MySQL microsecond precision. Adjacent periods are valid. Ending a grant can shorten its lifetime but cannot reopen it. |
| GrantSelectionStore | A dedicated context acquires a shared staff lock and an exclusive session lock. It checks the owner, stored digest, version, absolute expiry and revocation and resolves current dated grants. A successful replacement removes old links before changing role, rotates the digest, advances the version and commits the links and scoped event together. |
| Invalidation | If any selected grant is lost, clear the complete scope and advance its version. Persist that change before recording the clearing event. An audit failure returns an unavailable result and emits a reconciliation reference. A failed success event instead rolls back the proposed replacement. |

**Operational limits.** Privileged direct SQL can bypass cross-row period checks. All grant changes must use the staff-first locking protocol. The runtime account cannot administer assignments. Revalidate on the next operation after a grant change. Do not treat this check as a permanent authorisation. Recheck inside the transaction protecting future clinical writes. Database failures and uncertain commits require a state reload before retry.

## Evidence · 28 December 2026

Verified on two disposable local MySQL 8.4 targets. Tests used separate connections for privileged setup, restricted runtime operations and competing writes. No real staff or patient data. S049 is an isolated multi-role fixture. S010 receives a foreign assignment only after the KAN-43 no-grant test completes.

| KAN-41 case | Persistence observation |
| --- | --- |
| W01–W05 | Counter held one link, Administrator held only an organisation reference and Manager held two links. Duplicate IDs, two Counter stores, mixed roles, organisation plus store, future and foreign assignments were rejected. A previous digest and a stale version could not change the selection. |
| W07–W08 | The selection remained current one microsecond before expiry and cleared at the exact end. Adjacent intervals succeeded. Cross-table ID reuse and overlapping periods failed. Competing overlapping Inventory grants produced one row. |
| W09 | Two connections tried to replace version 6. Only one reached version 7, with one link and one committed change event for the race. |
| W10 | An injected audit failure preserved the original administrator selection during a failed switch. Ending one Manager grant cleared both links even when the audit sink failed. Four successful selection events survived deletion of the test session. |

**Reproduction.** Follow the [API README](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/5467a925be6865275a4bdd6903c1acd5a3a3af69/README.md) in a fresh disposable environment. Run ApplyToEmptySchemaTwice, VerifyRuntimeMappings, SessionHttpRoundTrip and GrantIntegrityRoundTrip in that order on each target. The workstation-only KAN49-local.ps1 harness prepares temporary identities, applies the restricted grants and checks cleanup. The runtime account was denied assignment updates and organisation grant deletion. Release build and nine offline tests passed. EF detected no pending model changes.

## Remaining work

KAN-47 owns endpoint integration, the server-authenticated session key, idle and account checks, Origin and CSRF, cookie issuance, encounter invalidation, resource policy and response mapping. The tests use synthetic digests. Browser cookie rotation requires separate verification. No encounter table exists to clear yet. W06 shared clinical history, actual report totals, browser switching and independent acceptance remain outside this database result.
