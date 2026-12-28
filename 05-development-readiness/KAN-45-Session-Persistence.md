# KAN-45 · Session persistence evidence

28 December 2026 · [KAN-45](https://enterprisesystems-2026.atlassian.net/browse/KAN-45) · [API PR #7](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/7) · [Reproduction guide](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/e644d6b7efa59fa8a423c501e3dc50487e406ff2/README.md) · [Integration tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/e644d6b7efa59fa8a423c501e3dc50487e406ff2/tests/PrescriptionManagement.Api.Tests/SessionPersistenceTests.cs)

**Done · Database subtask only.** [API PR #7](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/7) merged into dev and [PR #8](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/8) promoted dev to main. The published revision `d3bf3e06af` matches the tested files. [Docs PR #73](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/73) records the evidence. The host still performs no database work. US12 retains all three points until integrated acceptance.

The merge review repeated the locked build, drift check, seven offline tests and both database tests on each of two fresh targets. All passed. Eight prohibited operations failed as expected and cleanup was verified. No separate teammate sign-off is recorded.

## What changed

Migration `20261228081102_SessionPersistence` creates staff, stores, staff_assignments, organisation_grants, staff_sessions, session_assignments and audit_events. A unique identity reference links a future Identity account. The staff session stores only a 32-byte ticket digest as the lookup value. Selection starts empty. Composite keys tie selections to the session owner and grant. Revocation, context version and last activity participate in optimistic concurrency. Session deletion removes selections and preserves audit evidence.

**Review notes.** Oracle MySql.EntityFrameworkCore 10.0.12 omitted collation annotations in generated SQL. Explicit utf8mb4_0900_bin types preserve case and trailing-space distinctions. This replaces proposed ASCII storage for identifiers. Keep the API identifier format restricted when input validation is added. The migration adds a composite role foreign key and a unique virtual column for single-store selection. Review those SQL additions manually on future changes because EF model drift checks cannot inspect them.

## Checks performed

.NET SDK 10.0.405, EF Core and tooling 10.0.16, MySql.Data 26.10.0 and local MySQL 8.4 over CA-verified TLS 1.3. Locked restore, Release build with warnings as errors, formatting of handwritten persistence and test files, migration SQL review and model drift checks passed. Seven offline tests passed. The two gated integration tests ran separately on each fresh schema.

| Coverage | Observed result |
| --- | --- |
| Installation and recovery | Both A and B reached seven InnoDB tables plus one history table. Applying twice retained one migration. A reverted to history only and reapplied successfully before fixtures. |
| T01–T03 persistence | Synthetic S001 and S007 with case-distinct subjects coexisted. An exact duplicate failed. S010 had no assignments. Inclusive start and exclusive end queries passed. Invalid dates, another owner, mixed roles and a second counter selection failed. Two manager selections succeeded. |
| T06–T08 persistence | At 15 minutes idle and eight hours absolute the synthetic query excluded the session. One microsecond earlier it was live. A stale activity write after revocation raised a concurrency exception. |
| T09–T10 persistence | Duplicate event failure rolled back the session insert. Cleanup left zero sessions and selections and two events including a null actor. Runtime audit SELECT, UPDATE, DELETE and staff ALTER each failed with 1142 on both schemas. |

The local runner `%LOCALAPPDATA%\EnterpriseSystems-2026\MySQL84\KAN45-local.ps1` runs from the API root in PowerShell 7 after a Debug build. It uses workstation-only provisioning credentials outside Git. Verify the local server and review the runner before reuse. Each test run generates new names and temporary accounts. Cleanup verified both schemas and all four users absent. The isolated test run did not touch pms_dev.

## Local development installation · 28 December 2026

Verified the local server UUID and empty pms_dev on MySQL 8.4.13. Regenerated the EF script from the released API and compared it with the tested script after normalising line endings. Removed schema-wide runtime CRUD and closed two idle connections without active InnoDB transactions. The separate pms_migrate account applied `20261228081102_SessionPersistence` once over CA-verified TLS. No host startup migration was enabled.

- Eight InnoDB tables including one EF history row, nine foreign keys, seven checks and nine unique constraints. All seven application tables remained empty.
- A fresh pms_dev connection negotiated TLS 1.3. Verified the [permission matrix](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-87-Local-MySQL), reference reads and zero-row session operations. A synthetic audit insert affected one row and was rolled back.
- Nine probes returned MySQL 1142 as expected. These covered audit read, update and delete, history read, writes to four reference tables and updates to selection links. Schema administration is absent from SHOW GRANTS.
- Reconnect Workbench before use. Do not run the disposable suite here. For the next migration, check the history with the migration account, review only the pending SQL, back up populated data and reassess permissions for new tables.

## Remaining boundaries

The disposable runtime had table-level fixture privileges and only INSERT on audit_events. Development now has narrower reference-table access than the fixture account. KAN-49 still needs overlapping grant intervals, current scope and revocation rules. KAN-43 has not started. Account enablement, protected tickets, cookie handling, real idle enforcement, error redaction, two-tab logout and integrated audit outage behaviour remain unverified. These tests do not accept KAN-40.
