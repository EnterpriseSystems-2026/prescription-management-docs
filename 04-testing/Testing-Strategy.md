# COMP70047 testing strategy

Use the [versioned synthetic profiles](../05-development-readiness/Synthetic-test-data.md) for the examples below. Keep the report and 1,000-customer populations separate.

[KAN-37 walkthrough](../03-system-design/contracts/README.md) · [OpenAPI 3.1](../03-system-design/contracts/openapi.yaml) · [Database conventions](../03-system-design/contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](../03-system-design/access/README.md) includes denial, session expiry, logout, revocation and audit failure walkthroughs for all four roles.

Exercise the provisional Next.js and .NET 10 stack against MySQL 8.4 with synthetic records. Test all four staff roles and denied anonymous requests. [Decision record](../03-system-design/Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Proposed automation.** Start with C# unit and API integration tests in the API repository. Add Playwright Test with TypeScript in the dedicated `prescription-management-e2e` repository when the first working screen is available. The browser suite can exercise either PHP or Next.js through the real API. Confirm suite ownership with the frontend developer.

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

**Status · Planned and unrun.** Use the [39 acceptance checks](../02-system-analysis/Business-Requirements-and-User-Stories.md) as the functional index. Mark each criterion separately. A draft diagram or simulated response cannot establish that the implementation passed.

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

## Running the suite once implemented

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
