# KAN-55 · Stock availability and inventory

[Backend subtask](https://enterprisesystems-2026.atlassian.net/browse/KAN-55) · [Store stock story](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) · [API review](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/25) · [Stock design](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability)

**29 December 2026 · KAN-55 Done · Backend only**

[API #25](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/25) merged to dev. [API #26](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/26) promoted the same contents to main at cedc39f. [Docs #121](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/121) tracks this review.

The review checked store authorisation before product disclosure, summary and lot separation, expiry and warning boundaries, and the audit commit before release. No blocking findings. The Release build, 24 offline tests, formatting of changed C# files and EF model check passed again. The two disposable runs below cover the same API revision, 4bc03cc. The next backend check is a running API smoke test with synthetic pms_dev data.

US03 / R03 covers the store balance. The response supplies the threshold signal for R06. KAN-56 owns the display and KAN-58 owns independent acceptance. The KAN-41 backend handoff permits these checks while integrated acceptance stays open. KAN-55 shares the three points on KAN-6.

## How to read stock

Send the staff session cookie and a positive `X-Context-Version` from the selected workspace. Use one medicine ID. Neither call needs a customer encounter.

| GET under /api/v1 | Who can read | Response |
| --- | --- | --- |
| /stores/A/availability?medicineId=M101 | All four roles with access to A | Store, medicine ID and name, DOB check flag, business date, usable units, availability, lowStock and warningText |
| /stores/A/inventory?medicineId=M101 | Inventory and Manager within scope, Administrator at any one existing store | Same summary plus physical units and batches with ID, lot, expiry, on-hand and eligible units |

The [read policy](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/4bc03ccad1033e909243f74d1bd24da40d36c931/src/PrescriptionManagement.Api/Authentication/StockEndpoints.cs) joins one store, its requested catalogue entry and matching batches in a single statement under the [workspace transaction](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/4bc03ccad1033e909243f74d1bd24da40d36c931/src/PrescriptionManagement.Api/Persistence/GrantSelectionStore.cs). The session and grant locks remain held through the audit. The existing KAN-57 schema and SELECT-only runtime stock grant suffice.

Use the store calendar at the server instant. Count positive units through the expiry day. Include expired units in the physical sum only. Compute both sums on demand and withhold the result if it cannot fit the contract. Warn below ten usable units, including zero. A lookup makes no reservation. Confirmation must recheck stock separately.

## Test results

| Cases | Synthetic action and expected outcome | Observed |
| --- | --- | --- |
| ST01–02 | Read A/M101, switch to B, then A. Reject the old version. | Passed. A0, A1 and A2 contributed 0, 4 and 6. A had 15 physical, 10 usable and no warning. B1 alone supplied 24 of 24. A was unchanged on return. Stale version returned 409. |
| ST03, ST07 | Check both routes for four roles and try forbidden stores. | Passed. Counter received nine summary fields and 403 for lots. Out-of-scope known and unknown products both returned 403. Manager stayed within scope. Administrator could read A and B individually. Missing or expired session returned 401, revoked grant 403, malformed or duplicate inputs 400. |
| ST04 | Compare A/M104, M105, M103 and M999. | Passed. Expired-only stock, zero balance, empty local list and unknown product were distinct. Only the last returned 404. All three known zero-usable results warned. |
| ST05–06 | Test expiry yesterday, today and tomorrow, local midnight and warning recovery. | Passed. Policy totals were 6, 10 and 10. At midnight the expiring units stopped counting. 11 and 10 produced no warning, 9 and 0 warned. Recovery to 10 cleared the warning. HTTP returned 15 January in London and 14 January in New York at the same instant. |
| ST08–09, ST11 | Rerun KAN-57 constraints, migration repeat and write refusals. Add equal-expiry M103 rows, then compare M101 and all original batches. | Passed. Runtime INSERT, UPDATE and DELETE were denied. Equal dates sorted by batch ID. All eight original records matched after fixture cleanup. No live sessions or bound encounters remained. |
| ST10 | Inject failures in stock retrieval and audit persistence. Exercise invalid zones and overflow separately. | Passed. Both simulated outages returned 503 with a redacted problem, correlation ID and no-store. Policy tests withheld both views for invalid zones, negative data and overflow. |

## Query and payload measurements

Twenty sequential TestServer calls per size against local MySQL 8.4. Each p95 is the 19th sorted elapsed time, including HTTP processing and JSON reading. Reader counts include session and grant checks. The fixture writer alone changed the M103 sample size. These measurements describe the local test host, with no browser or network load.

| Batches | UTF-8 bytes | Async reader calls | Run A p95 (ms) | Run B p95 (ms) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 377 | 11 | 110.6 | 108.1 |
| 10 | 1,197 | 11 | 104.4 | 112.5 |
| 100 | 9,839 | 11 | 103.7 | 117.2 |
| 1,000 | 96,241 | 11 | 123.0 | 127.2 |

The baseline EXPLAIN for the A/M101 batch lookup selected the store, medicine, expiry and batch ID index. The number of readers stayed constant while the payload grew with the number of lots. Revisit pagination if larger store volumes make the response impractical.

## Reproduction and limits

Run `dotnet build -c Release --no-restore -warnaserror` and `dotnet test -c Release --no-build` after the locked restore. Debug and Release each passed 24 offline tests. Eleven database tests skip by design without the disposable environment. Run each filter in the [API README](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/4bc03ccad1033e909243f74d1bd24da40d36c931/README.md) in order on a fresh owned schema using Release throughout. The final command is `dotnet test -c Release --no-build --filter FullyQualifiedName~StockHttpRoundTrip --logger "console;verbosity=detailed"`.

All 11 integration tests passed on each of two disposable databases. The second migration account lacked DROP. Both runs verified cleanup. EF reported no pending model changes. See [policy assertions](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/4bc03ccad1033e909243f74d1bd24da40d36c931/tests/PrescriptionManagement.Api.Tests/StockPolicyTests.cs) and [HTTP checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/4bc03ccad1033e909243f74d1bd24da40d36c931/tests/PrescriptionManagement.Api.Tests/StockApiTests.cs). No running-server check against pms_dev, frontend work, sprint start or deployment was included.
