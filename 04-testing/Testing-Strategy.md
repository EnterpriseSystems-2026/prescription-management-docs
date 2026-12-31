# COMP70047 testing strategy

Use the [versioned synthetic profiles](../05-development-readiness/Synthetic-test-data.md) for the examples below. Keep the report and 1,000-customer populations separate.

[KAN-37 walkthrough](../03-system-design/contracts/README.md) · [OpenAPI 3.1](../03-system-design/contracts/openapi.yaml) · [Database conventions](../03-system-design/contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](../03-system-design/access/README.md) includes denial, session expiry, logout, revocation and audit failure walkthroughs for all four roles.

Exercise the provisional Next.js and .NET 10 stack against MySQL 8.4 with synthetic records. Test all four staff roles and denied anonymous requests. [Decision record](../03-system-design/Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Automation status (31 December 2026).** Backend C# unit/policy tests, disposable MySQL 8.4 integration checks, database fixture CI, and the 42-test TypeScript Playwright API suite in [`prescription-management-e2e`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e) are implemented and green on `main`. Browser UI journeys (`web-chromium` project in `prescription-management-e2e`), frontend accessibility checks, and Azure hosted target verification remain pending `KAN-88` (`prescription-management-web`) and Azure access.

## Verified automated suites and CI evidence

Database jobs use synthetic fixtures on disposable MySQL 8.4 with TLS. The API and DB runners verify zero schemas and users remain. Playwright removes its container and volumes. Runs below are promotion PR checks. The merge commit identifies the published tree.

| Repository (`main`) | GitHub Actions workflow | Passing promotion check | Automated coverage |
| --- | --- | --- | --- |
| `prescription-management-api` ([`a768aa0`](https://github.com/EnterpriseSystems-2026/prescription-management-api/commit/a768aa0cacf83d956d1a712b3e0d1207a1863823)) | [`.github/workflows/ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/.github/workflows/ci.yml) | [#53013235022](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/53013235022) | Locked restore, warning-free Release build (`-warnaserror`), OpenAPI regression across all 18 `/api/v1` operations, 30 fast unit/policy tests, and 22 ordered disposable MySQL 8.4 integration checks across 2 isolated schemas (`pmsit<run>a`/`b`). |
| `prescription-management-db` ([`889b55e`](https://github.com/EnterpriseSystems-2026/prescription-management-db/commit/889b55e562f6a193dbe533856428333b77855191)) | [`.github/workflows/ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/main/.github/workflows/ci.yml) | [#53013529382](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/53013529382) | Validates 7 fixture docs + README links, applies authoritative API EF migrations (21 tables + `freeze_supplied_item` trigger), seeds counter and reporting twice, checks all table checksums and expected counts, runs 10 reconciliation queries per profile and verifies runtime audit INSERT only and `_audit` denial of `target_ref` (1143). |
| `prescription-management-e2e` ([`7dfa7f1`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/commit/7dfa7f1645f3c6fc497f713d7b87a5159fe469cb)) | [`.github/workflows/playwright-api-ci.yml`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/.github/workflows/playwright-api-ci.yml) | [#53013939761](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53013939761) | 42/42 Playwright API tests across 11 specs against live HTTPS .NET 10 API + disposable MySQL 8.4 with strict TLS (`ignoreHTTPSErrors: false` + `NODE_EXTRA_CA_CERTS`), one worker, isolated request contexts and an HTML summary limited to test titles and outcomes. |

### Change history and checks

| Repository | Initial change | First promotion | Follow-up | Final promotion |
| --- | --- | --- | --- | --- |
| api | [#53](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/53) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/53011282304) | [#54](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/54) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/53012253032) | [#55](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/55) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/53012417457) | [#56](https://github.com/EnterpriseSystems-2026/prescription-management-api/pull/56) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-api/actions/runs/53013235022) |
| db | [#19](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/19) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/53011806111) | [#20](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/20) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/53012028291) | [#21](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/21) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/53013332015) | [#22](https://github.com/EnterpriseSystems-2026/prescription-management-db/pull/22) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-db/actions/runs/53013529382) |
| e2e | [#17](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/pull/17) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53011416941) | [#18](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/pull/18) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53011730289) | [#19](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/pull/19) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53013613474) | [#20](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/pull/20) [CI](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53013939761) |

The [combined HTTPS run](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/actions/runs/53013982194) tested E2E `6d7ed86` against API `d00ece8`. Their published main trees match the tested revisions. The [seed setup](https://github.com/EnterpriseSystems-2026/prescription-management-db#disposable-synthetic-setup) includes Linux and Windows instructions.

### Story-to-test traceability (API verified vs UI pending)

| Sprint & story | Testing subtask | Playwright API spec (`prescription-management-e2e`) | Backend verification record | Remaining for story Done |
| --- | --- | --- | --- | --- |
| Foundation | `KAN-90` | [`health-and-contracts.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/health-and-contracts.spec.ts) | [`KAN-92-api-ci-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-92-api-ci-verification.md) | `web-chromium` smoke check once `KAN-88` runs |
| 1 · US12 (`KAN-40`) | `KAN-46` | [`auth-sessions.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/auth-sessions.spec.ts) | [KAN-43](../05-development-readiness/KAN-43-Backend-Sessions.md) · [KAN-45](../05-development-readiness/KAN-45-Session-Persistence.md) | `KAN-44` frontend sign-in/locked UI checks |
| 1 · US13 (`KAN-41`) | `KAN-50` | [`role-access-matrix.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/role-access-matrix.spec.ts) | [KAN-47](../05-development-readiness/KAN-47-Workspace-Authorisation.md) · [KAN-49](../05-development-readiness/KAN-49-Grant-Integrity.md) | `KAN-48` frontend workspace/role UI checks |
| 1 · US01 (`KAN-4`) | `KAN-54` | [`customer-verification.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/customer-verification.spec.ts) | [KAN-51](../05-development-readiness/KAN-51-Customer-Verification.md) · [KAN-53](../05-development-readiness/KAN-53-Customer-Persistence.md) | `KAN-52` frontend customer match UI checks |
| 1 · US02 (`KAN-5`) | `KAN-62` | [`medication-history.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/medication-history.spec.ts) | [KAN-59](../05-development-readiness/KAN-59-Medication-History.md) · [KAN-61](../05-development-readiness/KAN-61-Medication-Persistence.md) | `KAN-60` frontend history UI checks |
| 1 · US03 (`KAN-6`) | `KAN-58` | [`stock-reconciliation.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/stock-reconciliation.spec.ts) | [KAN-55](../05-development-readiness/KAN-55-Stock-Reads.md) · [KAN-57](../05-development-readiness/KAN-57-Stock-Persistence.md) | `KAN-56` frontend stock view UI checks |
| 1 · US04 (`KAN-7`) | `KAN-66` | [`product-id-verification.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/product-id-verification.spec.ts) | [`KAN-65-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-65-verification.md) | `KAN-64` frontend ID prompt/refusal UI checks |
| 2 · US05 (`KAN-8`) | `KAN-70` | [`supply-confirmation.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/supply-confirmation.spec.ts) | [`KAN-67-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-67-verification.md) | `KAN-68` frontend confirmation/receipt UI checks |
| 2 · US06 (`KAN-9`) | `KAN-78` | [`stock-warnings.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/stock-warnings.spec.ts) | [`KAN-77-KAN-75-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-77-KAN-75-verification.md) | `KAN-76` frontend warning & accessibility checks |
| 2 · US07 (`KAN-10`) | `KAN-82` | [`prescription-reporting.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/prescription-reporting.spec.ts) | [`KAN-81-KAN-79-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-81-KAN-79-verification.md) | `KAN-80` frontend report filter UI checks |
| 2 · US14 (`KAN-42`) | `KAN-74` | [`audit-review.spec.ts`](https://github.com/EnterpriseSystems-2026/prescription-management-e2e/blob/main/tests/api/audit-review.spec.ts) | [`KAN-71-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-71-verification.md) · [`KAN-73-verification.md`](https://github.com/EnterpriseSystems-2026/prescription-management-api/blob/main/docs/testing/KAN-73-verification.md) | `KAN-72` frontend audit viewer UI checks |

## What each test should prove

Use fast unit tests for calculations and decisions. Use the API with a disposable MySQL 8.4 database for persistence, constraints and transactions. Use Playwright for workflows that a staff member can observe. Each row is a planned check. Repeat US04 with the confirmation endpoint in Sprint 2.

| Sprint and story | Requirement | Playwright journey | Backend evidence |
|---|---|---|---|
| 1 · US12 | KAN-40 | Sign in, sign out and revisit a protected screen. Verify rejection and expiry. | Reuse the expired session. Check minimal events and failure behaviour. |
| 1 · US13 | KAN-41 | Switch stores and exercise all four roles. Verify prior data clears. | Revoke a grant mid-session. Reject direct requests and test denial logging. |
| 1 · US01 | R01 | Find C001, then try an unknown ID. The previous record clears and the request cannot proceed. | Reject unregistered customers without a stock change. |
| 1 · US02 | R02 | Select two customers with the same name. Only the selected customer's history appears. | Check age on either side of a birthday with a fixed date. Verify history ownership. |
| 1 · US03 | R03 | Switch stores and compare batches, expiry dates and quantities. | Query the same medicine in two stores. Verify batch isolation. |
| 1 · US04 | R05 | Compare flagged and ordinary medicines. Fail the ID check and verify no success screen appears. | Verify invalidation after an edit and retention of a refusal. |
| 2 · US05 | R01, R03 | Pass the check and confirm one unit. Refresh the receipt and verify a single completion. | Retry the same request, race two requests for one unit and force a failed write. Verify balances and transaction counts. AC6–8 require mismatch rejection, exactly one history entry after retry and blocked confirmation with missing or invalid ID evidence. |
| 2 · US06 | R06 | Confirm a change from 10 to 9 in A. Check the warning appears only in A. | Test 11, 10, 9 and 0 against the agreed stock definition. |
| 2 · US07 | R04 | Filter by date, customer and medicine, then clear filters and try an empty result. | Compare returned IDs to known completed records, including date boundaries and failed requests. |
| 2 · US14 | KAN-42 | Open a bounded event page as administrator. Verify the other three roles cannot read it. | Check redaction, audit the read and deny access after revocation or audit failure. |

## First end-to-end demonstration

Seed a registered C001 and flagged M101 with 10 usable units in A and 24 in B. In store A, request one unit, pass the staff ID check and confirm. Expect a receipt and a warning at 9. Reload and confirm B still has 24. Once reporting is available, find exactly one completed record for that request. Run the refusal case separately with fresh data.

## Evidence record

**Status · Backend & Playwright API automated (31 December 2026); browser UI, usability, responsiveness and Azure deployment checks pending.** Use the [39 acceptance checks](../02-system-analysis/Business-Requirements-and-User-Stories.md) as the functional index. Mark each criterion separately. Backend API and Playwright API evidence above does not close browser UI or frontend acceptance.

| Quality target | Repeatable procedure | Pass condition |
| --- | --- | --- |
| N01 · Access | Attempt anonymous access, inventory access to C001, manager B access with an A-only grant and recovery after revocation. Inspect responses, screen, logs and traces. | No unauthorised details or aggregate counts. Clear previous data. Distinguish denial from empty results. |
| N02 · Integrity | Use separate disposable fixtures for request replay, the last unit, failed writes and the later-sale check below. | Reconcile completed lines, receipts, snapshots and batch movements after every attempt. No negative stock. |
| N03 · Usability | Ask a teammate to complete the main journey by keyboard, then explain refusal, unknown save and low stock with colour removed. Record prompts, errors and focus order. | Reach every action, see focus and labels, and recover the original request without accidental resubmission or handover. |
| N04 · Responsiveness | Seed 1,000 fictional customers. Record environment and revisions. Exclude one named warm-up. Time 20 predetermined valid lookups from submit to visible correct record. Retain each duration and failure. | At least 19 correct displays within two seconds. Timeouts and wrong records count as misses. Report cold start separately. This small sample cannot establish production capacity. |
| N05 · Traceability | Follow P101 to R101, the current check, assignment, store, item and movements, then to one report row using the same dataset. | Reconcile units and actor without storing ID images or exposing clinical fields in the report. |
| N06 · Reproduction | A second member uses clean checkouts, documented versions, independent settings and the same seed revision. Run inventory and report examples separately. | Reproduce A at 15 physical and ten usable, B at 24 and the independent 15 January report at two receipts and three units. Record any undocumented setup intervention. |

### Transaction experiments

1. **Lost response.** Commit R101 for one unit at A, suppress the reply and recover P101. Repeat the same confirmation. Count one completion, one movement and one new history line. No second deduction.
2. **Later sale.** Supply one more unit under a distinct request. Recover P101 again. Expect ten before and nine after on the original receipt, eight usable on a fresh lookup and 24 at B. Revoke the actor’s store assignment and verify that another recovery reveals no receipt.
3. **Contested unit.** Reset A to one usable unit. Let two eligible requests read one before either confirms. Submit both and repeat with the start order reversed after reset. Allow either winner. Require one receipt, one movement, zero remaining and one shortage. Replay the winner and confirm the counts stay unchanged.
4. **Atomic failure.** Reset to ten. Force failure after a staged deduction and before completion in the isolated test environment. Read back through a separate connection. Require ten usable, no new movement, no completion, no saved line balance and no added history. An unresolved timeout alone cannot prove rollback.
5. **Changed policy.** Start Ready with unflagged M102. Change the fictional product rule to require evidence before submitting. Reject the old approval. Check the [new-attempt rule](../03-system-design/lifecycle/README.md) and reset the product after this test.

### Run template

Copy one row for each check. Keep evidence restricted and use fictional data.

| Story, AC or target | Release, environment and seed | Preconditions and expected result | Observed result and evidence | Reviewer, date and action |
| --- | --- | --- | --- | --- |
| US05 AC3 · Later sale | To record | P101 shows nine, fresh lookup eight | Unrun | Pending |

Record failed or blocked checks, the decision, corrective PR and retest result. For performance, keep all raw timings. For a team walkthrough, keep the exact task, assistance needed, feedback and resulting design revision.

## Reproduce the checks

- From the [API repository](https://github.com/EnterpriseSystems-2026/prescription-management-api#disposable-persistence-and-http-checks) run `dotnet tool restore`, `dotnet restore --locked-mode`, `dotnet build -c Release --no-restore -warnaserror` and `dotnet test -c Release --no-build` without disposable settings. The 22 database cases skip in that phase. On a Linux Docker host run `bash scripts/ci/run-disposable-mysql-checks.sh` for the ordered filters on two fresh schemas. Each filter must pass once per schema.
- In the [database repository](https://github.com/EnterpriseSystems-2026/prescription-management-db#disposable-synthetic-setup) run `./scripts/setup.ps1 counter -VerifyOnly` and `./scripts/setup.ps1 reporting -VerifyOnly` on Windows. Linux CI runs both profiles independently. Never use these schemas for the API regression suite.
- In the [Playwright checkout](https://github.com/EnterpriseSystems-2026/prescription-management-e2e#ci-github-actions) use the Playwright API CI workflow for a trusted HTTPS API and its own KAN-46 seed. It runs `npm ci`, `npm run typecheck`, `npm run test:list` and `npm run test:api`. The shared schema uses one API worker, separate request contexts and no retries. Discard the schema before repeating sales.
- In this repository run `node scripts/check-links.mjs` and follow the [workflow](../.github/workflows/docs.yml) for the OpenAPI validator. It compares the 18 route pairs with the backend regression list. The API suite exercises live examples. Neither check proves all possible payloads.

### Evidence boundaries

| Criteria | What the repeatable checks establish |
| --- | --- |
| US01–02 · R01–02 | Match and refusal, same-name isolation, unknown versus reviewed empty sections and completed history. The API test clock checks age 26 and 27 either side of C001’s birthday. |
| US03 and US06 · R03 and R06 | The ordered tests reconcile 15 physical and 10 usable at A, 24 usable at B and expiry day inclusion. Warning tests cover 11, 10, 9 and 0. A later lookup clears the warning at 10. |
| US04–05 · R01, R03 and R05 | HTTP tests check stale and missing evidence, refusal, replay and full receipt recovery. The ordered suite separately tests an inactive customer, a failed match, two requests racing for one unit, interrupted writes and split batches. One retry must leave one receipt and one new history line. |
| US07 · R04 | The reference report includes P01–P03, six units and no P04. Playwright uses a separate November fixture with three receipts and nine units. Keep the two sets of expected totals separate. |
| US12–14 · N01 and N05 | Test login and match throttling, origin and antiforgery checks, revoked sessions and grants, role and store denials, bounded audit pagination and redaction. Fault injection and audit persistence assertions run in the ordered suite. |

The suite does not establish browser accessibility, visible lookup timing, independent second-machine reproduction or Azure deployment. No Jira status is inferred from a passing run.

### Browser test plan

- Chamara maintains API tests and deterministic seed data. Propose that the frontend developer maintains browser tests and the project lead reviews results against Jira acceptance criteria.
- In GitHub Actions, build the API, apply migrations to an empty test database and run backend tests. Start browser checks against a compatible API and UI after both are ready. Record both revisions for cross-repository failures.
- Begin with Chromium on pull requests. Use accessible role and label locators, retrying assertions and isolated fixtures per worker. Avoid fixed sleeps and shared mutable stock. Keep fixture setup outside deployed public endpoints.
- Save a sanitised report and failure trace with restricted access. Exclude secrets, authentication state and real customer information. Link the run and actual outcome to the story. Record skipped and unrun cases explicitly.

## Role and store checks

Planned tests only. Use a fresh staff session per case. Exercise the screen and direct API separately. Compare visible fields, references, totals, stock, history and audit records before and after each action.

| Scenario | Expected evidence |
|---|---|
| Anonymous caller or disabled account | No protected rows or actions. No Guest or customer login. |
| Counter at B enters C001 with a wrong DOB, then correct details | First attempt exposes no stored answers or health information. Only the successful match shows authorised prior records and completed lines from A and B. |
| Counter switches from A to B or loses A before confirmation | Clear the selection. Deny the stale operation with no deduction. Recheck access before receipt recovery. |
| Inventory at A requests a profile, supply or B batches | Deny all three. A batches remain visible without customer fields. |
| A-only manager, A+B manager and organisation administrator run the same report | Restrict scope before counts. Deny explicit unauthorised stores. No clinical details, address or ID evidence in any result. |
| Administrator alone attempts confirmation, override, profile access or audit deletion | Deny all four. Require an independent Counter assignment and fresh match for supply. No self-elevation. |
| Split batch and lost response | One receipt and history line, two movements and one report reference. No partial fulfilment. |

Future dashboard check — grant S005 inventory access at B, revoke it and retry. Verify access changes on the next request and historical references survive.
