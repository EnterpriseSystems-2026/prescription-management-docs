# KAN-53 · Customer persistence and migration evidence

[Database subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-53) · [API review](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/15) · [Fixture guide](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/3) · [Tests](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/7365fca6f2e8a83d388c04d5d4d81d0d0aa7a15f/tests/PrescriptionManagement.Api.Tests/CustomerPersistenceTests.cs) · [Migration](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/7365fca6f2e8a83d388c04d5d4d81d0d0aa7a15f/src/PrescriptionManagement.Api/Migrations/20261228222823_CustomerPersistence.cs)

**28 December 2026 · Done · Persistence review complete.** Sprint 1, US01, R01. KAN-4 stays in refinement at three points. Backend matching and throttling remain KAN-51 work. Local installation followed the disposable database review. The two sets of row counts are recorded separately.

## What the migration supports

| Decision | Persistence coverage | Remaining enforcement |
| --- | --- | --- |
| Active registration and three-field match | Exact binary customer key, nonunique full name, calendar birth date and active or inactive registration. Nullable review timestamps plus allergies and customer_conditions preserve the distinction between unknown and reviewed empty. | KAN-51 normalises the name and checks all answers. An FK alone cannot check registration. |
| Five attempts in a rolling minute | No persistent counter or customer-specific limit. | KAN-51 must share the staff window across initial checks and rechecks and clear the old binding before a throttled response. |
| Identity version | Positive BIGINT starts at 1. Tracked EF changes to name, birth date or registration increment the concurrency token. Save all changes to one customer together in a single SaveChanges call per transaction. The runtime identity cannot edit customer rows. | Bulk writes and raw SQL bypass EF stamping. Any future writer must enforce the same rule. Revalidate version at access time. |
| Session-bound encounter | One slot per staff session. A binding is empty or complete. A composite FK ties evidence to the request, revision and checking assignment. Generation and context are concurrency tokens. Deleting the parent session cascades to the slot and leaves the request and verification. | KAN-51 must authorise the live scope and successful outcome, commit clearance, advance generation and atomically commit a valid draft with the audit event. |

## Review and merge

[API #15](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/15) and [database #3](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/3) merged into dev. The [API promotion](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/16) and [database promotion](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/4) brought those changes to main. [Docs #93](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/93) records this review.

The incremental script adds six tables and leaves the existing tables unchanged. The review rerun passed 16 offline tests and six integration checks on each of two fresh MySQL targets. Cleanup was verified. The reverse migration drops the six tables and their data. Use it only on an isolated disposable target.

## Local pms_dev installation · 28 December 2026

At the KAN-53 baseline MySQL had 15 InnoDB tables and three EF migrations. [KAN-61](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-61-Medication-Persistence) subsequently added four tables. The incremental SQL from [API main ac7ebe0](https://github.com/EnterpriseSystems-2026/prescription-management-api/commit/ac7ebe065d6e9241b0340001b81cbeadae5f9a40) matched the reviewed script byte for byte. The separate migration account applied 20261228222823_CustomerPersistence after StaffCredentials. No application migration runs at startup.

Before the change, the local operator saved a restricted logical dump of all nine existing tables, its SHA-256 digest and the runtime grants outside Git. The dump was checked for completion and table count. No restore drill was run. Checksums for the eight existing application tables matched before and after. Only migration history gained a record among the original tables. Back up the current database before any later change. Do not run the reverse migration on populated data.

### Runtime grants and checks

| Tables | Allowed operations |
| --- | --- |
| customers, allergies, customer_conditions | SELECT |
| prescription_requests, verifications | SELECT and INSERT |
| session_encounters | SELECT, INSERT and UPDATE |

Existing staff and session grants were preserved. With the runtime account over verified-CA TLS 1.3, a shared-lock read succeeded. Zero-row inserts for requests, evidence and encounters and a zero-row encounter update were accepted in a rolled-back transaction. Nine forbidden probes returned MySQL 1142. They covered customer update and delete, allergy and condition updates, request update, verification update and delete, encounter delete and audit reads. These are permission checks only.

### Synthetic baseline

The four rows match the [fictional cases](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/data/fictional-cases.json) and start at identity version 1. The review timestamp is the fixture clock of 15 January 2027 at 09:12:43 UTC, independent of the installation date.

| Customer | Registration | Expected distinction |
| --- | --- | --- |
| C001 | Active | Alex Example, born 2000-01-15. One allergy Example A and one condition Example B. |
| C002 | Active | Same full name, born 1995-03-21. Review timestamps are null. |
| C003 | Inactive | Retained for refusal testing. |
| C004 | Active | Review timestamps set with no clinical entries. |

C999 and lowercase c001 were absent. The installation left zero requests, verification events, encounters and live sessions. No medication history, draft or successful match was fabricated. KAN-51 still owns matching, throttling and HTTP authorisation. No frontend work or acceptance result is implied.

## Disposable schemas · Reproduction and observations

Follow the [API README](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/7365fca6f2e8a83d388c04d5d4d81d0d0aa7a15f/README.md) with isolated accounts and two fresh schemas. The local provisioning helper is outside Git. Run the six filters separately in order. The normal offline run intentionally skips all six gated tests.

- Locked restore, warnings-as-errors Release build, 16 offline tests, formatting of changed handwritten C# and the EF pending-model check passed. Reviewed the incremental SQL. The provider required explicit binary collation clauses to match KAN-45 keys and a conversion between the MySQL DATE reader and DateOnly. The evidence index has a short name within MySQL's identifier limit.
- Two targets each passed migration, restricted persistence, session HTTP, grant integrity, workspace HTTP and customer persistence tests. Three migrations produced 15 InnoDB tables including history. Reapplication made no changes. Target A also reversed to StaffCredentials, verified nine tables, rolled back to baseline and reapplied. Target B had no DROP grant.
- C001 and C002 retained distinct identities despite sharing a name. Inactive C003 remained stored. C004 preserved its review timestamp. Duplicate keys, C999 draft FK, zero revision, partial binding, wrong checking assignment and wrong revision were rejected. An explicit rollback left no draft.
- On C004 a contact and review edit kept version 1. Changing two identity fields together advanced to 2. A stale writer failed. Restoring the originals gave 3. Rolling back deactivation preserved 3. A late binding using generation 2 could not overwrite empty generation 3.
- Both runtimes were denied customer and request updates, verification updates and deletes, and direct slot deletion. Each run finished with four customers, one fixture request and its pass, zero slots and no unrevoked sessions. Both schemas and their temporary accounts were removed.

**Acceptance boundary.** These checks provide database evidence for CV01–08 only. No HTTP customer verification, live encounter authorisation, throttling, clinical history or browser acceptance was executed. KAN-54 retains independent acceptance testing. No frontend or KAN-51 implementation is included.
