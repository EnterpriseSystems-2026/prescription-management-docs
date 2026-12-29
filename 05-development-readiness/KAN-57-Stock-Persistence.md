# KAN-57 · Stock batch persistence

**29 December 2026 · Sprint 1 plan · R03 / US03 · Done**

[Jira](https://enterprisesystems-2026.atlassian.net/browse/KAN-57) · [API PR #23](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/23) · [Database PR #11](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/11) · [Fixture guide](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/9e024154c05d99c06dd2faadae499b626b2ce7ce/KAN-57-Stock-Fixtures.md)

The KAN-41 backend-only handoff is agreed. KAN-47 and KAN-49 supply the access foundation. Retain the KAN-41 dependency for integrated acceptance with KAN-48 and KAN-50. KAN-6 remains In Refinement at three points. This work adds no separate points.

## Migration review

[StockBatches](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/734f9bcf9c05e3f88c0ede2fb9f204768dd6830e/src/PrescriptionManagement.Api/Migrations/20261229093848_StockBatches.cs) is the fifth EF migration. Its incremental script creates one table and three secondary indexes. It references existing stores and medicines, preserving the shared catalogue. All four text columns explicitly match the binary collation in MySQL. The account used for reads received SELECT on stock_batches. Only the fixture writer populated it.

The batch ID is the primary key. A lot is unique within one store and medicine. The two parent keys restrict deletion. MySQL checks reject negative balances and blank lots. A DATE conversion preserves the printed expiry day without time zone conversion. The six required columns include on_hand as the only current balance. No totals, warning flags, movements or automatic seed were added.

## Reproduction

From the API repository build with `dotnet build --no-restore -warnaserror` and repeat with `-c Release`. Run `dotnet test --no-build` in each configuration. Inspect `dotnet tool run dotnet-ef migrations script MedicationHistory StockBatches -p src/PrescriptionManagement.Api --no-build` and run the same tool with `migrations has-pending-model-changes`.

Follow the ordered [API setup](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/734f9bcf9c05e3f88c0ede2fb9f204768dd6830e/README.md) on fresh disposable schemas. Use Release throughout the ordered run. The last filter is `dotnet test -c Release --no-build --filter FullyQualifiedName~StockBatchRoundTrip`. See the [test source](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/734f9bcf9c05e3f88c0ede2fb9f204768dd6830e/tests/PrescriptionManagement.Api.Tests/StockBatchPersistenceTests.cs). Never run this fixture sequence against pms_dev.

## Observed evidence

| Check | Result |
| --- | --- |
| Build and model | Debug and Release passed with warnings treated as errors. Each passed 21 offline tests. Ten conditional database checks ran separately on each of two fresh schemas. Changed handwritten files passed formatting. No pending EF model changes. |
| ST11 · Migration | Both runs passed all ten checks. Five migrations, 20 InnoDB tables including history. Replay added no schema changes. Target A rolled back through MedicationHistory and then to an empty application schema before rebuilding. Target B used no DROP grant. |
| ST08 · Integrity | Duplicate keys and same-scope lots failed with 1062. Orphans failed with 1452. Negative units and whitespace-only lots failed with 3819. Deleting referenced M104 failed with 1451. The temporary same-day rows showed stable ID ordering and allowed lot reuse across stores or medicines. They rolled back. |
| ST01–05 · Fixtures | At 15 January 2027 the eight synthetic rows reconciled to A/M101 15 physical and 10 eligible, B/M101 24 and 24, A/M102 12 and 12, B/M102 14 and 14, A/M104 3 and 0, A/M105 0 and 0. M103 had no batch. M999 was absent. |
| ST09 · Scope | Case-altered store and medicine IDs returned no rows. Both EXPLAIN runs used ix_stock_batches_store_id_medicine_id_expires_on_batch_id and estimated three A/M101 rows. This small sample cannot predict production performance. |
| Privileges and cleanup | Runtime INSERT, UPDATE and DELETE failed on both targets. No live sessions or bound encounters remained. Verified removal of owned schemas and accounts. MySQL returned to its original stopped state. |

Two earlier local checks stopped on empty command output during count verification. Fresh runs with the full shared fixture produced the results above. Only read-only probes were eligible for retry. No application assertion was bypassed.

## Review and release · 29 December 2026

Reviewed the generated MySQL migration script, EF snapshot, test order and fixture guide against R03 and US03. No blocking findings. [API #23](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/23) and [database #11](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/11) merged into dev. [API promotion](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/24) and [database promotion](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/12) delivered identical file trees to main. [Docs #117](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/117) records the check.

The review rerun passed 21 offline tests in each configuration and ten integration tests on each of two fresh MySQL schemas. The Release migration script contains one new table and three secondary indexes. The forward-only target matched all six columns of all eight [opening batches](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/data/fictional-cases.json) and both parent deletion rules were RESTRICT. Both targets returned A/M101 15 physical and 10 eligible and B/M101 24 physical and 24 eligible. The runtime could read the balances and all three stock write checks were denied. The temporary databases and users were removed.

Merging the migration does not install it locally. The review left pms_dev untouched. No stock endpoint or browser test ran.

## Remaining scope

This evidence covers persistence and a fixed-date reconciliation only. KAN-55 still owns runtime stock calculation, role filtering and HTTP responses. KAN-56 and KAN-58 retain the frontend and independent acceptance work. KAN-69 owns movements and atomic confirmation. The later local installation is recorded below. No sprint change occurred.

## Installed on local pms_dev · 29 December 2026

The separate migration account applied [20261229093848_StockBatches](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/c6c38323f6b58c2fac50444b2622ee1c8eacfd60/src/PrescriptionManagement.Api/Migrations/20261229093848_StockBatches.cs) to MySQL 8.4.13 using the reviewed Release script from MedicationHistory. The database has five EF migrations and 20 InnoDB tables including migration history. Both parent foreign keys restrict deletion. The table has four binary-collated text columns, two checks and a unique lot key within each store and medicine.

**Recovery and preservation.** Before migration, a restricted local backup captured the 19 original tables, runtime grants and application table checksums outside Git. The dump table count, completion marker and SHA-256 digest were checked. No restore rehearsal was performed. All 18 previous application table checksums matched afterwards, preserving three drafts, ten verification events, two prior medications and 157 audit events. No live sessions or bound encounters remained.

**Permissions.** The only runtime grant added was SELECT on stock_batches. The restricted runtime account read all eight rows over CA-verified TLS 1.3. MySQL denied zero-row INSERT, UPDATE and DELETE probes with error 1142. EXPLAIN selected the store, medicine, expiry and batch index for A/M101.

### Opening balances at the synthetic business date

The migration account inserted [eight synthetic batches](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/a3efd58a98cf3f44d41aabc94829997786aa123e/05-development-readiness/data/fictional-cases.json) in one transaction after checking that stock_batches was empty. The restricted reader matched all 48 stored values to the source. The independent SQL check used **15 January 2027**, including expiry day. On the installation date the January expiries were still in the future. Use the fixed fixture date when reproducing these results.

| Store | Medicine | Batches | Physical | Eligible |
| --- | --- | --- | ---: | ---: |
| A | M101 | A0, A1, A2 | 15 | 10 |
| A | M102 | A3 | 12 | 12 |
| A | M104 | A4 | 3 | 0 |
| A | M105 | A5 | 0 | 0 |
| B | M101 | B1 | 24 | 24 |
| B | M102 | B2 | 14 | 14 |
| **Total** | | **8** | **68** | **60** |

M103 remains in the catalogue without a batch. M999 remains absent. These totals are reconciliation results only. No live quantity, warning or expiry flag was persisted. The local server returned to its original stopped state. Do not rerun the initial inserts against a populated database or import the disposable completion fixtures.
