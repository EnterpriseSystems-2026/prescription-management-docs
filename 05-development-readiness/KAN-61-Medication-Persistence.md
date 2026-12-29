# KAN-61 · Medication history persistence

**29 December 2026 · Sprint 1 · Done**

[KAN-61](https://enterprisesystems-2026.atlassian.net/browse/KAN-61) · [KAN-5 story](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · [Migration](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/17509d90b9c489d1655efda56a4ea48bcb481fff/src/PrescriptionManagement.Api/Migrations/20261229003039_MedicationHistory.cs) · [Fixture tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/17509d90b9c489d1655efda56a4ea48bcb481fff/tests/PrescriptionManagement.Api.Tests/MedicationPersistenceTests.cs) · [Runbook](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/17509d90b9c489d1655efda56a4ea48bcb481fff/README.md) · [Database guide](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/ee6cbb0ab9edb7408c49d3b996dd077d947dd715/KAN-61-Medication-Fixtures.md)

[API PR #19](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/19) · [Database PR #7](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/7)

The agreed backend-only handoff uses KAN-51 and KAN-53 as the baseline. KAN-4 remains open for KAN-52 and KAN-54. KAN-5 remains in refinement at three points. No estimate or sprint dates changed. KAN-59 remains To Do.

## Review and release

[API promotion](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/20) and [database guide promotion](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/8) delivered the reviewed changes through dev to main. [Documentation review](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/105) records the outcome. Both promoted trees matched their reviewed feature contents. No blocking issue was found for the persistence scope.

The rerun passed 19 offline checks in each build and all eight ordered checks on each of two fresh MySQL targets. Each rejected all 12 runtime write attempts on the four new tables. Cleanup was verified. EF reported no pending model changes. The forward SQL includes seven checks and five restrictive foreign keys, with no table drops or alterations. The rollback test used empty tables only.

The team retained 29 points in Sprint 1 and 36 in Sprint 2. KAN-61 is included in KAN-5. No development database upgrade or permission change was performed.

## What the fourth migration adds

| Table | Enforced in MySQL |
| --- | --- |
| prior_medications | Customer FK, unique external source reference, original medicine name and nullable calendar date. The external medicine needs no catalogue match. |
| medicines | Shared catalogue key, display name and required DOB flag constrained to zero or one. |
| request_items | Request and medicine FKs, one line per request and medicine, positive units. The balance and name must both be null or both present with nonnegative balance and nonblank snapshot. |
| completions | The request FK is the primary key. A unique receipt reference and a confirming assignment FK identify the supply. The EF mapping requires UTC and reads DATETIME(6) as UTC. |

All five new foreign keys restrict deletion. The provider needs explicit binary collation in the migration for ten ID and source columns. The existing request index on customer, state and request ID is reused. The SQL review found four new tables and no alterations to existing tables. The new runtime grants on disposable targets are SELECT only.

## Evidence from disposable MySQL 8.4

Follow the eight ordered filters in the API runbook on two new isolated targets. The runs below use synthetic data and a separate fixture writer. Partial supplies have no stock movements and must never be loaded into pms_dev.

| Check | Observed result |
| --- | --- |
| Model and build | 19 offline tests passed in Debug and Release. Formatting passed. EF reported no pending model changes. |
| Migration and cleanup | All eight ordered checks passed on each fresh target. Both reached four applied migrations and 19 tables including migration history. Target A also rolled back the empty schema through KAN-53 and reapplied all migrations. Cleanup verified for both targets and their temporary accounts. |
| Access | SELECT succeeded. The runtime could not insert, update or delete on any new table. All 12 negative permission checks passed per target. |
| MH01, MH04 and MH08 persistence | Two prior entries, two medicines, six items and three completions. C001 returned prior keys H02 and H01 plus IR61A and IR61B at A and B. Same-name C002 had a separate completion. The draft, refused and cancelled lines had no completion. Both legitimate supplies of M101 remained distinct. |
| Integrity | MySQL rejected duplicate source, receipt, request completion and request/medicine pairs, missing parents, nonpositive units, negative balances and incomplete or blank snapshot pairs. |
| MH10 and MH12 persistence | Renaming M101 preserved both C001 snapshots. A temporary undated prior round-tripped as null and was rolled back. The first run exposed a provider DATE conversion mismatch. Applying the KAN-53 calendar conversion fixed it without changing the SQL. UTC microseconds survived the completion round trip. |

**Query plan check.** A separate disposable schema held 1,000 priors and 1,001 completions across two customers. EXPLAIN used the customer/date/prior index for the C001 branch and an additional filesort for mixed date and ID directions. The completed branch used the customer/state/request index, completion primary key and item request/medicine index. These plans show access paths only. This was not the PT01–07 HTTP performance evaluation.

**Remaining boundaries.** KAN-59 owns the authorised endpoint, complete ordering and supplying-store date conversion. KAN-62 owns independent acceptance. KAN-57 adds batches. KAN-69 must enforce same-store authority, completed state, immutable snapshots, receipt replay and movement reconciliation in one transaction. Keys and row checks alone cannot enforce those cross-table rules. No migration or permission change was applied to pms_dev.
