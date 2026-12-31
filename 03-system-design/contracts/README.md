# KAN-37 · API contract and database conventions

[KAN-4 · Customer verification, persistence and planned checks](../../05-development-readiness/KAN-4-Customer-Verification.md)

[KAN-41 · Workspace selection and cross-store access](../../05-development-readiness/KAN-41-Workspace-Authorisation.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](../../05-development-readiness/KAN-40-Authentication.md)

[Backlog trace](../../01-project-management/Refined-backlog.md) · KAN-40–42 deliver the KAN-36 session, permission and audit design. KAN-8 AC6–8 cover confirmation after a mismatch, history after retry and the ID gate.

[OpenAPI 3.1 YAML](openapi.yaml) · [Database conventions](Database-conventions.md) · [Jira design task](https://enterprisesystems-2026.atlassian.net/browse/KAN-37) · [Wiki walkthrough](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/API-and-database)

**Draft 2 for peer review.** The Next.js and .NET teams can compare payloads and failure behaviour against the same file. Import the YAML as an [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html) description in a local viewer. The relative server is a design prefix. Nothing here calls a deployed service or creates a database.

## Reading the contract

Use `/api/v1` before each path below. The YAML defines JSON names, types, allowed values, headers, examples and response codes. Use this guide for rules spanning multiple requests. IDs are opaque strings, dates use YYYY-MM-DD and instants use RFC 3339 with a UTC offset. Emit UTC instants with Z. Reject unknown body fields. Use fictional records only.

The [staff design](../access/README.md) defines one active role per session. Public means only the two unauthenticated bootstrap operations. No Guest or customer login exists. Staff means any authenticated identity including one awaiting a workspace. An organisation grant never supplies Counter authority. Prescribers, repeat collections, partial fulfilment, administrative mutations and manual stock changes remain outside this draft.

| Operation | Purpose | Allowed context | Jira |
|---|---|---|---|
| `GET /session/csrf` | Get an antiforgery token | public | KAN-36 |
| `POST /session` | Authenticate staff | public | KAN-36 |
| `GET /session` | Read current session and grants | staff | KAN-36 |
| `PUT /session/workspace` | Select a current grant set | staff | KAN-36 |
| `POST /session/logout` | Revoke this browser session | staff | KAN-36 |
| `GET /customers/{customerId}` | Read a verified profile | counter | KAN-4, KAN-5, KAN-36 |
| `GET /customers/{customerId}/medication-history` | Read verified medication history | counter | KAN-5, KAN-36 |
| `GET /stores/{storeId}/availability` | Inspect usable units and warning | counter, inventory, manager, administrator | KAN-6, KAN-7, KAN-9, KAN-36 |
| `GET /stores/{storeId}/inventory` | Inspect batches and expiry | inventory, manager, administrator | KAN-6, KAN-9, KAN-36 |
| `POST /prescriptions` | Match the customer and open a draft | counter | KAN-4, KAN-5, KAN-36 |
| `GET /prescriptions/{requestId}` | Recover verification status or the original receipt | counter | KAN-7, KAN-63, KAN-8, KAN-9, KAN-36 |
| `PATCH /prescriptions/{requestId}` | Select or replace the whole line | counter | KAN-6, KAN-7, KAN-63, KAN-65, KAN-8 |
| `POST /prescriptions/{requestId}/verifications` | Recheck customer or record product evidence | counter | KAN-4, KAN-7, KAN-63, KAN-65, KAN-8 |
| `POST /prescriptions/{requestId}/confirm` | Confirm once or recover the same receipt | counter | KAN-7, KAN-8, KAN-9, KAN-36 |
| `POST /prescriptions/{requestId}/reconcile` | Inspect or fence one uncertain attempt | counter | KAN-63, KAN-65, KAN-67 |
| `POST /prescriptions/{requestId}/cancel` | Cancel an open request | counter | KAN-4, KAN-7, KAN-63, KAN-8 |
| `GET /reports/prescriptions` | Reconcile completed prescriptions | manager, administrator | KAN-10, KAN-36 |
| `GET /audit-events` | Review a bounded audit page | administrator | KAN-36 |

## Client walkthrough

Save the `X-Operation-Version` returned on creation or a noncompleted status GET. Pair it with a fresh `X-Operation-Id` for a new edit, verification, cancellation or confirmation. Read status again before the next distinct write. For an uncertain write retain the original pair and revision for reconciliation. A successful reconciliation returns only `operationStatus` (committed or aborted). Read status for the current revision or receipt. Pending and unknown results follow the error handling below.

For subsequent audit pages echo the previous `X-Audit-Cursor` with unchanged filters, context and page size, incrementing the page by one.

1. **Establish authority.** Fetch an antiforgery token with cookies enabled. Submit credentials through the same origin with `X-CSRF-Token`. A successful login rotates the opaque session cookie. Refresh the token, submit a grant selection using the returned `X-Context-Version`, then refresh the token again. Include the current version on each scoped call and antiforgery proof on every mutation. Never put credentials or session handles in URLs. Suppress sensitive paths, query values, bodies and headers in diagnostics.
2. **Open R101.** Under Counter at A, submit C001, Alex Example and 2000-01-15 to `POST /prescriptions`. A successful match opens revision 1. Use the returned request ID as `X-Request-Id` for the two C001 reads. The match happens before any full customer response. This combines lookup and verification so a client cannot retrieve the stored answers to perform its own check. An invalid match clears the previous encounter and returns no record. Never automatically repeat a timed-out draft creation. Reconcile an uncertain draft with the operator before opening another.
3. **Inspect and select.** Query availability for A and M101. Submit one unit with expectedRevision 1. The initial selection revalidates the active match and records it for revision 2. M101 enters pendingId. M102 could instead enter ready. Reject zero, fractions, negative units, an unknown catalogue item or insufficient usable stock without changing the previous valid state.
4. **Check evidence.** Only Counter at the assigned store may submit the productDob outcome. Pass enters ready. Fail or unavailable enters refused with no supply. A missing decision stays pending. Persist the actor, revision, type, outcome and server time. Never accept a client-supplied actor, document image or number.
5. **Confirm.** Submit expectedRevision 2 to R101 once. Display P101, opening 10 and remaining 9, with an explicit warning for A and M101. A separate fresh inventory query might show 8 after another sale. The receipt must still show 9. One request is one prescription regardless of how many batches it touches.
6. **Recover.** On timeout hold handover and read the same request. A committed response returns P101. A pending writer or uncertain outcome requires another status check, then escalation if unresolved. No new request or automatic supply. Once failure is definitive, recheck eligibility before a manual retry. A repeated confirmation of the same completed revision reauthorises the reader and returns the saved receipt. A lost permission blocks retrieval. The receipt cannot establish whether the medicine was handed over.

### Edits, cancellation and session changes

A detail edit increments revision and invalidates earlier approvals. A second selection on R101 returns draft at revision 3. Submit customerMatch with supplied name and birth date through the verification operation. The API compares those values for the same customer, checks availability again and re-evaluates the rule. A mismatch blocks the encounter. Discard the stale selection and start a new match. Product evidence must be fresh for a flagged replacement. Moving to another customer or store starts a separate request. Resolve uncertain writes first.

Require both the expected details revision and a valid current state. State changes alone do not increase the details revision. Only a current open request with a known outcome can be cancelled. If a medicine starts requiring evidence while ready, return ruleChanged. Resolve any pending save, cancel safely and open a fresh matched request. Never reopen completed, refused or cancelled work. These transitions follow [KAN-23](../lifecycle/README.md).

### Reads, privacy and totals

- Distinguish unknown, reviewedEmpty and recorded independently for each section. A denied or failed read means none of these. Clear previous data when a lookup starts. Ignore late responses after a switch. A verified Counter encounter may see the selected customer's legitimate history across stores. The new completed line appears once.
- Inventory staff see their active store. Managers select only explicitly granted stores. Administrators can inspect inventory, limited reports and audit across stores. A Counter receives availability without batch details. No role may combine grants from different workspaces.
- Use the store business date and the [agreed expiry rule](Database-conventions.md#stock-and-confirmation). Return zero with expiredOnly when all remaining units expired, outOfStock when none remain, and 404 for unknown medicine. At 0 or 9 include warning text, store, item and remaining count. At 10 and 11 clear the warning.
- For reports omit a filter to include all permitted values. Repeat storeId to select multiple stores. Return effective filters. Reject the whole request if any store is denied. Order by completion time descending, receipt reference then medicine ID ascending. Compute distinct prescriptions and matching units before pagination. Use one consistent read per response. Page numbers start at 1. Default size is 25, maximum 100. An empty page beyond the end retains full totals.
- Audit reads require a bounded UTC interval, start inclusive and end exclusive. Order by event time then event ID descending. Audit the read before releasing the page. The review event belongs to a subsequent snapshot. Use no-store for all responses.

## Failure handling

Use the machine-readable code in `application/problem+json`. Show a safe action and correlation reference. Ignore diagnostic text for branching. Clear stale protected data on denial. Do not echo supplied identity details.

| HTTP and sample code | Expected response by the client |
|---|---|
| 400 invalidRequest or 422 invalidQuantity, invalidDates, invalidInput | Correct shape, quantity or date range. Do not send a confirmation. |
| 401 unauthenticated | Clear all protected views and sign in again. Use a generic failed-login message. |
| 403 accessDenied, matchFailed or contextRevoked | No totals or profile. On revocation discard the workspace. A single forbidden action need not end a valid session. |
| 404 unknownMedicine or notFound | Correct the item or stop. Never infer ownership of a concealed resource. |
| 409 staleContext or staleRevision | Discard stale data and reload the session or request. Never overwrite a newer revision. |
| 409 insufficientStock, notReady, ruleChanged or terminalState | Recheck available stock and required evidence or follow the terminal outcome. No partial deduction. |
| 409 savePending or 503 outcomeUnknown | Hold supply, reconcile by request ID and escalate if unresolved. |
| 429 rateLimited | Wait for Retry-After before another sign-in or match attempt. |
| 503 rolledBack, unavailable or auditUnavailable | Withhold protected data. A known rollback leaves no effect. If uncertain follow recovery, never assume a rollback. |

## Acceptance walkthrough

Use [the seven stories and fixtures](../../02-system-analysis/Business-Requirements-and-User-Stories.md) and [testing strategy](../../04-testing/Testing-Strategy.md). These are expected results for future tests.

| Story | Criteria and expected evidence |
|---|---|
| KAN-4 | AC1–3 · Valid match opens one draft. Unknown ID clears selection. Inactive or mismatched identity cannot confirm directly. |
| KAN-5 | AC1–4 · Same-name C001 only. Age 26 on 14 January 2027 and 27 on 15 January. Unknown differs from reviewed empty. One completed line, no refused line. |
| KAN-6 | AC1–3 · A has 15 physical and 10 usable across three batches. B has 24. Deny forced B access. Distinguish expired stock from unknown medicine. |
| KAN-7 | AC1–3 · Flagged and ordinary paths, missing and negative evidence, invalidation on amendment and no direct bypass. |
| KAN-8 | AC1–5 · Original receipt and warning, invalid units, exact retry, competing requests for the last unit, injected failure before completion. |
| KAN-9 | AC1–3 · Boundary values, immediate 10 to 9 warning, no leaked store warning and later clearance at 10. |
| KAN-10 | AC1–3 · Reconcile all six filter cases below, reject reversed dates and deny ungranted rows and counts. |

Use the independent reporting dataset with both stores granted. P04 is refused. For 15 January set both date bounds to 2027-01-15.

| Filter | References | Count | Units |
|---|---|---:|---:|
| None | P01, P02, P03 | 3 | 6 |
| 15 January | P01, P02 | 2 | 3 |
| C001 | P01, P03 | 2 | 4 |
| M102 | P02, P03 | 2 | 5 |
| 15 January, C001, M101 | P01 | 1 | 1 |
| 15 January, C001, M102 | None | 0 | 0 |

**Review before implementation.** Frontend and backend leads should agree the status codes, one-line limit and examples, then record any changes on KAN-37. Use a new major path for breaking changes after adoption. Confirm the current brief, identity settings and demonstration target. No provider, live API or database has been tested by validating this description.

## Customer verification decisions

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification) · Match and customerMatch recheck share one staff limit. Refuse the sixth attempt in a rolling 60 seconds with 429 and Retry-After. Keep identity_version and lookup_generation internal. The productDob operation does not consume this allowance.

## KAN-5 · Medication history

getHistory returns the full authorised collection. Prior references use prior_id and completed references use item_id. Each completed entry carries the frozen name and supplying-store date. Sort dated entries newest first, place null dates last and resolve ties by ordinal source then reference. MH10–24 and PT01–07 are planned checks.

[Agreed decisions and test plan](../../05-development-readiness/KAN-5-Medication-History.md)

## KAN-6 · Agreed stock design · 29 December 2026

[Decisions and test plan](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Each batch belongs to one store and one medicine. Derive physical units from all balances and usable units from positive balances through expiry day. Use one store-local date per operation. Warn below ten usable units. Recheck at confirmation and freeze the historical balance separately.

All four roles may read the summary within scope without an encounter. Inventory and Manager may inspect authorised batches, and Administrator may inspect any store. Counter has summary access only. Return one store and medicine per lookup, with every authorised batch ordered by expiry then batch ID. A known medicine with no batches returns outOfStock and an empty list. Unknown medicine returns 404.

## KAN-7 · Product ID verification

Draft 2 adds the KAN-7 Counter status projection and safe cancellation. After a lost reply use GET on the same request at the original store. A noncompleted response contains only requestId, revision, state and productOutcome. For example, a committed refusal can return {"requestId":"R102","revision":2,"state":"refused","productOutcome":"unavailable"}. Only a completed request returns the full Request with its frozen receipt under KAN-8. Pending or unknown outcomes block retry, handover, cancellation and replacement. Reconcile the authoritative writer before offering a manual retry. Never derive failure from silence.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
