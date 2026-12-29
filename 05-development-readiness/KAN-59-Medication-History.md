# KAN-59 · Read a verified customer’s medication history

**29 December 2026 · Sprint 1 plan · US02 / R02 · Done**

[Backend task](https://enterprisesystems-2026.atlassian.net/browse/KAN-59) · [Four decisions and acceptance cases](https://github.com/EnterpriseSystems-2026/prescription-management-docs/blob/main/05-development-readiness/KAN-5-Medication-History.md) · [API pull request](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/21) · [Executable checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/10c1b4cf88406256fdc67e2cc1134d24e9fb2e3d/tests/PrescriptionManagement.Api.Tests/HistoryApiTests.cs)

## What a Counter user can read

After login, workspace selection and a successful KAN-51 customer match, send `GET /api/v1/customers/{customerId}/medication-history` with the session cookie, current `X-Context-Version` and the matched `X-Request-Id`. Profile, age and allergy details stay on the separate customer route. A new workspace needs a fresh match.

The route shares the profile transaction and checks the session, stamp, single Counter grant, encounter, assignment, customer, active registration, identity version, open request revision and passing verification. It checks these on every read. The API releases the result only after audit and commit succeed. Responses carry `Cache-Control: no-store`. Audit records use HistoryRead for this operation. The earlier generic workspace permission check retains its own action.

| Decision | Implementation and reason |
| --- | --- |
| 1 · Origin | One parameterised UNION ALL selects both sources for the verified customer. The key is (prior, prior_id) or (completed, item_id). Distinct supplies survive even when names match. The import reference stays internal. |
| 2 · Shared tables | Use the KAN-61 mappings and existing read permissions. Filter completed requests before projecting lines across stores. Avoid joins to batches or current catalogue names. No migration or stock write. |
| 3 · Historical accuracy | Preserve external names and nullable dates. Use the name captured on the line and convert the UTC completion to the opening assignment’s store calendar date. Missing completion evidence or a missing snapshot withholds the result. KAN-69 must enforce the same-store and immutable snapshot rules when writing. |
| 4 · Response | Return the complete set ordered by date descending, null last, then ordinal source and reference ascending. The status is recorded when rows exist. With no rows, a review timestamp means reviewedEmpty and no timestamp means unknown. |

A recorded supply alone cannot establish medicine consumption. A history read gives no authority to update a previous supply.

## Disposable MySQL checks

Use the [API test order](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/10c1b4cf88406256fdc67e2cc1134d24e9fb2e3d/README.md) on fresh local MySQL 8.4 schemas. Apply migrations twice and use separate fixture and runtime accounts. Only fixtures use the privileged writer. The runtime has SELECT on the four medication tables. All twelve attempts to insert, update or delete through that account were denied.

| Cases | Evidence |
| --- | --- |
| MH01–03 | Same-name customers C001 and C002 have distinct histories. KAN-51 profile tests check age 26 then 27 across the birthday. C004 changes from reviewedEmpty to unknown when the fixture removes the review. C002 has a completed entry without a review. |
| MH04–07 | C001 returns IR61A, IR61B, H02 and H01. C002 alone returns IR61C. Repeated reads preserve request, verification and medication counts. The test switches stores, rematches and compares the whole result. Inventory, Manager and Administrator are denied. |
| Denials | Missing headers give 400, no session or expiry 401, wrong role or invalid binding 403, substituted existing or missing customer 404, stale context 409 and injected audit failure 503. Changed identity, changed revision and grant revocation invalidate access. Error checks cover redaction and no-store. |
| MH08–14 and MH17–24 | KAN-61 checks keys and invalid writes. The endpoint excludes draft, refused and cancelled lines, retains two Original M101 snapshots after a rename and returns 11 July in London and 10 July in New York for the same 23:30 UTC instant. The reader’s store does not change either date. Sorting tests include ties and undated records. |
| Deferred | MH11 and MH15–16 require the real confirmation writer. Split allocations, screen clearance and independent acceptance remain with their respective stories. |

## PT01–07 · Retrieval cost

AMD Ryzen 5 4500U, six logical processors, approximately 15 GiB usable RAM. ASP.NET Core TestServer uses loopback MySQL. The synthetic C004 series has equal numbers of dated and undated prior rows. The mixed-source checks above use separate fixtures. Each size has one warm-up with a full ordered reference comparison followed by 20 serial reads. The p95 is observation 19 in ascending order including response parsing. Reader time sums EF asynchronous reader execution durations per request and excludes subsequent row materialisation. Allocations are approximate process-wide bytes per read, including test code.

| Entries | p95 ms | Mean reader ms | JSON bytes | Allocated bytes per read |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 101.3 | 9.31 | 51 | 4,917,006 |
| 2 | 97.7 | 8.70 | 217 | 4,935,002 |
| 10 | 90.5 | 8.44 | 881 | 4,949,382 |
| 50 | 89.6 | 8.31 | 4,201 | 5,051,793 |
| 100 | 99.1 | 8.64 | 8,351 | 5,189,389 |
| 500 | 94.8 | 8.20 | 41,551 | 6,349,825 |
| 1,000 | 92.6 | 7.61 | 83,051 | 7,797,826 |

These are the first successful run’s figures. The request used 15 asynchronous EF reader executions at every size, including session and access checks. One statement returned both history sources. The 100 and 1,000 entry cases met the proposed local p95 targets of 500 and 1,000 ms. Variations between adjacent sizes reflect local measurement noise. Payload and memory costs increase with length. Revisit full retrieval before larger datasets or concurrent production use.

Two fresh runs after adding revision, identity and expiry checks recorded p95 of 96.7 and 96.8 ms at 100 entries, and 135.2 and 114.8 ms at 1,000. The runs included other local activity. Neither is a production benchmark.

With the runtime account, EXPLAIN ANALYZE used the customer/date index and customer/state index for C001. It returned two prior records and two completed lines in about 0.32 ms, scanning the two stores and six items. For C004, MySQL scanned 1,002 prior rows to return 1,000 and found no completed requests through the state index. The root iterator finished in about 0.75 ms. This skew favours a scan. Repeat with representative data before changing indexes.

Debug and Release builds passed with warnings treated as errors. All 20 offline tests and nine ordered integration tests passed. EF reported no pending changes. Changed files passed formatting. The repository-wide check still flags existing whitespace in Admission.cs at line 69. Disposable schemas and users were removed after checking for live sessions and bound encounters.

## Review and release · 29 December 2026

The review checked R02 and US02 against the OpenAPI contract, shared encounter guard, customer filters on both SQL branches, ordering and audit transaction. No blocking issue was found. [API #21](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/21) merged into dev and [API #22](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/22) promoted the same tree to main. [Docs #109](https://github.com/EnterpriseSystems-2026/prescription-management-docs/pull/109) contains the evidence and backlog update.

Both Debug and Release passed 20 offline tests each. The nine MySQL tests ran separately in README order on a new disposable schema. The review run returned all entries, with p95 of 181.1 ms at 100 and 206.1 ms at 1,000. The reader count stayed at 15. EF found no pending model changes. No running API check against pms_dev or browser test was performed.

## Handoff

KAN-59 is Done. KAN-5 remains In Refinement at three points. The backend handoff leaves KAN-4 open for integrated acceptance. KAN-60 owns the frontend and KAN-62 owns independent checks. No sprint change, local pms_dev write or deployment was part of this run.

## Live HTTPS checks on pms_dev · 29 December 2026

**Passed for the available synthetic fixtures.** The [merged API at 75539eb](https://github.com/EnterpriseSystems-2026/prescription-management-api/commit/75539eb21835ab8b34d7338176c8e754798857ee) ran in Release over HTTPS with the restricted runtime account. Readiness returned 200 and OpenAPI listed the history route. The API and MySQL were stopped before and after the run.

### Reproduce

Build from the API root with `dotnet build src/PrescriptionManagement.Api -c Release --no-restore -warnaserror`. Start local MySQL and the configured host at `https://localhost:7100`. Use a separate cookie session for each synthetic staff account. Obtain fresh CSRF proof before writes. Choose the staff member’s workspace and use its current context version.

Reuse the existing revision-one drafts at A. Recheck each through `POST /api/v1/prescriptions/{requestId}/verifications` with customerMatch and the synthetic identity answers. Send the matching request ID and context version on each history GET. Rechecking creates verification and audit evidence. Keep credentials, cookie values and request IDs out of reports.

| Live check | Observed |
| --- | --- |
| Access | Anonymous and signed-out requests returned 401. S002 Inventory, S006 Manager and S009 Administrator each returned 403. S001 Counter without a current match returned 403. |
| C001 | Two consecutive reads returned the same four-field entries in order. H02 was Sample item M102 dated 2026-12-04 and H01 was Sample item M103 dated 2026-10-21. Both sources were prior. The separate profile returned age 26 and recorded allergy and condition sections. |
| Customer isolation | Substituting either C002 or missing C999 on the C001 request returned 404. After a fresh match, same-name C002 had unknown history with no review timestamp. C004 had reviewedEmpty history with a review timestamp. Both entry lists were empty. Each new match denied the preceding request with 403. |
| Headers and workspace | Omitting either required header returned 400. Reselecting A made the old context stale (409). The new context had no binding (403). History responses carried no-store. Checked problems had five fields and contained no tested clinical details. |
| Audit | Five HistoryRead successes belonged to S001. Twelve HistoryRead denials included all three other roles. No tested fixture names, birth dates, prior keys or medicine labels appeared in the checked action, outcome, reason, target or scope fields. Failures before the operation do not necessarily create a HistoryRead event. |

**Client correction.** An initial omission test returned 200 because PowerShell retained the previous context header. The repeat cleared the client headers before each call and compared the actual outgoing history headers with the intended set. The first authorised read remains in the audit totals alongside the four successful repeat-run reads.

### Database reconciliation

| Measure | Before | After |
| --- | ---: | ---: |
| Revision-one drafts at A | 3 | 3 |
| Verification events | 6 | 10 |
| Encounter rows / bound | 3 / 0 | 5 / 0 |
| Staff sessions / live | 17 / 0 | 22 / 0 |
| Audit events | 115 | 157 |
| Prior rows / catalogue rows | 2 / 5 | 2 / 5 |
| Request items / completions | 0 / 0 | 0 / 0 |

All five logouts returned 204. The four new successful checks were two for C001 and one each for C002 and C004. All four customer identity versions remained 1. The synthetic history review timestamps for C001 and C004 are dated 15 January 2027, after the run date. They are fixture values. No data was backdated.

S001 has one store grant and the local database has no completed lines. Cross-store reads, snapshot dates, injected audit failures and high-volume response tests remain covered by disposable MySQL. Browser and independent acceptance remain open.
