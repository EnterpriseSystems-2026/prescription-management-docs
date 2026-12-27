# Sprint 2 delivery subtasks

[KAN-85 · Independent tools and Azure-only MySQL plan](../05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](../05-development-readiness/Foundation-audit.md)

[Refined backlog](Refined-backlog.md) · [Sprint 1 handoff](Sprint-1-subtasks.md) · [Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) · [Acceptance criteria](../02-system-analysis/Business-Requirements-and-User-Stories.md)

**11–24 January 2027 · Planned.** Demonstrate that one authorised confirmation produces one reliable receipt, an accurate stock warning and a reconcilable report. Separately prove that only an authorised administrator can inspect protected events.

**36 points remaining.** Four stories in refinement carry 18 points. KAN-92–95 add 18 points for CI, Azure feasibility, synthetic data and release rehearsal. Require KAN-92 and KAN-93 before KAN-95. Eight design points are already Done. The 16 delivery and three sequence subtasks add no points.

## Three-member handoff

| Proposed lead | Work | Evidence to hand over |
|---|---|---|
| Chamara · `backend-lead` | Four backend and four database tasks | API outcomes and before and after records for rollback, concurrency and reconciliation. Keep EF migrations in the API repository. Review existing mappings before proposing changes. |
| Frontend lead · `frontend-lead` | Four frontend tasks | Browser evidence for recovery, scope changes, warning text and stale data clearance. Prepare screens using the [contract](../03-system-design/contracts/README.md). |
| Project lead · `project-lead` | Four testing tasks with both developers | Record expected and actual results for each of the 18 criteria. Check independent evidence, log defects and coordinate retests. |

Use `project = KAN AND labels = s2-delivery` in Jira. Confirm individual assignments at planning. Ticket counts do not measure workload. KAN-8 carries eight points and concentrates the transaction risk.

## Order and dependencies

1. Check [readiness](../05-development-readiness/Definition-of-Ready.md) for KAN-8 against KAN-5 and KAN-7. Use the completed KAN-23 lifecycle as a reference. Prioritise confirmation on the backend while the team prepares recovery and failure cases.
2. KAN-42 depends on KAN-41. Use KAN-40 sign-in and KAN-41 denial events. Audit review can proceed independently of supply. Keep one implementation story active per developer.
3. Prepare boundary and reporting fixtures early. KAN-9 and KAN-10 both need a live KAN-8 result for acceptance. After confirmation they can proceed independently. Reforecast with the team if integration runs late.

## Jira work map

| Story | Points | Backend | Frontend | Database | Testing |
|---|---:|---|---|---|---|
| [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) · Confirm supply exactly once | 8 | [KAN-67](https://enterprisesystems-2026.atlassian.net/browse/KAN-67) | [KAN-68](https://enterprisesystems-2026.atlassian.net/browse/KAN-68) | [KAN-69](https://enterprisesystems-2026.atlassian.net/browse/KAN-69) | [KAN-70](https://enterprisesystems-2026.atlassian.net/browse/KAN-70) |
| [KAN-42](https://enterprisesystems-2026.atlassian.net/browse/KAN-42) · Protected audit review | 3 | [KAN-71](https://enterprisesystems-2026.atlassian.net/browse/KAN-71) | [KAN-72](https://enterprisesystems-2026.atlassian.net/browse/KAN-72) | [KAN-73](https://enterprisesystems-2026.atlassian.net/browse/KAN-73) | [KAN-74](https://enterprisesystems-2026.atlassian.net/browse/KAN-74) |
| [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) · Low-stock warnings | 2 | [KAN-75](https://enterprisesystems-2026.atlassian.net/browse/KAN-75) | [KAN-76](https://enterprisesystems-2026.atlassian.net/browse/KAN-76) | [KAN-77](https://enterprisesystems-2026.atlassian.net/browse/KAN-77) | [KAN-78](https://enterprisesystems-2026.atlassian.net/browse/KAN-78) |
| [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) · Prescription reporting | 5 | [KAN-79](https://enterprisesystems-2026.atlassian.net/browse/KAN-79) | [KAN-80](https://enterprisesystems-2026.atlassian.net/browse/KAN-80) | [KAN-81](https://enterprisesystems-2026.atlassian.net/browse/KAN-81) | [KAN-82](https://enterprisesystems-2026.atlassian.net/browse/KAN-82) |

## KAN-8 · Confirm supply exactly once

| Delivery task | Planned review evidence |
|---|---|
| [Backend · Validate confirmation and recover one receipt](https://enterprisesystems-2026.atlassian.net/browse/KAN-67) | Show one reference after a lost response and no effects after invalid quantity, failed match or stale ID evidence. |
| [Frontend · Guide confirmation and lost-response recovery](https://enterprisesystems-2026.atlassian.net/browse/KAN-68) | Demonstrate one P101-equivalent receipt after retry and one additional history line. Show shortage and refusal without success. |
| [Database · Commit supply, stock and audit together](https://enterprisesystems-2026.atlassian.net/browse/KAN-69) | Prove one winner for the last unit, no partial writes on failure and one receipt and line for a five-unit allocation across two batches. |
| [Testing · Reconcile all eight confirmation criteria](https://enterprisesystems-2026.atlassian.net/browse/KAN-70) | Record all eight results against request IDs, before and after balances, completion, history and audit evidence. Reuse the live reference for KAN-9 and KAN-10. |

## KAN-42 · Protected audit review

| Delivery task | Planned review evidence |
|---|---|
| [Backend · Restrict audit queries and record each review](https://enterprisesystems-2026.atlassian.net/browse/KAN-71) | Show an authorised page and its review event, rejected over-limit range and no rows or counts on denied or failed reads. |
| [Frontend · Build the read-only W5 audit view](https://enterprisesystems-2026.atlassian.net/browse/KAN-72) | Locate the S005 denial equivalent to E602, then revoke access and show W5 clears without stale counts. |
| [Database · Verify stable event ordering and restricted access](https://enterprisesystems-2026.atlassian.net/browse/KAN-73) | Reconcile event IDs across pages with no duplicates or omissions. Verify protected events cannot be updated or deleted through the application. |
| [Testing · Trace sign-in, denial and audit review](https://enterprisesystems-2026.atlassian.net/browse/KAN-74) | Record redacted correlations, one event per successful review, W5 clearance and absence of credentials, medical content and ID evidence. |

## KAN-9 · Low-stock warnings

| Delivery task | Planned review evidence |
|---|---|
| [Backend · Apply the usable-stock threshold consistently](https://enterprisesystems-2026.atlassian.net/browse/KAN-75) | Verify 11 and 10 are clear, 9 and 0 warn, and an earlier receipt remains unchanged after a later lookup. |
| [Frontend · Show accessible warnings and clear stale alerts](https://enterprisesystems-2026.atlassian.net/browse/KAN-76) | Show A at 9 without refreshing, switch to B at 24 and demonstrate a fresh A lookup at 10 without a current alert. |
| [Database · Reconcile batch totals and receipt snapshots](https://enterprisesystems-2026.atlassian.net/browse/KAN-77) | Compare A and B batch sums with the committed receipt and later availability. Record whether existing mappings suffice. |
| [Testing · Check alert boundaries and store switching](https://enterprisesystems-2026.atlassian.net/browse/KAN-78) | Capture text-readable warnings without colour cues, immediate update, no cross-store leakage and correct clearance. |

## KAN-10 · Prescription reporting

| Delivery task | Planned review evidence |
|---|---|
| [Backend · Scope report rows and counts before filtering](https://enterprisesystems-2026.atlassian.net/browse/KAN-79) | Reconcile six fixture queries and a separate live completion. Deny B data and counts to an A-only manager. |
| [Frontend · Present report filters and safe result states](https://enterprisesystems-2026.atlassian.net/browse/KAN-80) | Demonstrate combined filters, a valid zero result and reversed dates with distinct feedback and no stale rows. |
| [Database · Reconcile report grain and date boundaries](https://enterprisesystems-2026.atlassian.net/browse/KAN-81) | Verify three references and six units overall, two references and three units on 15 January, and one line for a split-batch supply in a separate run. |
| [Testing · Compare six filter sets and live supply](https://enterprisesystems-2026.atlassian.net/browse/KAN-82) | Record expected and actual IDs and quantities per case, denied counts and the single live reference after retry. |

## Acceptance walkthrough

Use [synthetic profiles](../05-development-readiness/Synthetic-test-data.md) and reset the data between independent cases. Keep the same reference across the live checks.

| Case | Expected observation |
|---|---|
| KAN-8 AC1–5 | One M101 for C001 takes A from 10 to 9 and leaves B at 24. Replaying returns the original receipt. Check invalid input, last-unit contention and interrupted writes separately. |
| KAN-8 AC6–8 | A failed customer match or missing, failed, unavailable or stale ID evidence blocks confirmation. Successful retry leaves exactly one new history line. Refusal adds none. |
| KAN-9 AC1–3 | A warns immediately at 9. B stays clear. Check 11, 10, 9 and 0. A fresh balance of 10 clears the current alert while the original receipt still shows 9. |
| KAN-10 AC1–3 | In the live run reconcile one completed reference after retry. In a separate P01–P03 run check all six filter sets, invalid dates and denied counts. |
| KAN-42 AC1–4 | Trace sign-in, denial and review. Check the 31-day boundary, stable pages and one recorded read before release. Withhold output on audit failure and clear W5 after revocation. |

Use the [Done checklist](../05-development-readiness/Definition-of-Done.md) to record actual outcomes, evidence links, revision, reviewer and unresolved defects. Keep failed criteria open.
