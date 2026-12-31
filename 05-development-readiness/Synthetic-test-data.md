# Synthetic test data · version 1.0

[KAN-38 handover](README.md) · [Fictional cases JSON](data/fictional-cases.json) · [1,000 lookup records CSV](data/lookup-1000.csv) · [OpenAPI](../03-system-design/contracts/openapi.yaml)

These files are **input examples and expected outcomes**, not database dumps or executable seed scripts. No credentials, real patient records or runnable importers are supplied. Use the [disposable database setup](https://github.com/EnterpriseSystems-2026/prescription-management-db/tree/main#disposable-synthetic-setup) for separate counter and reporting runs. Its [seed generator](https://github.com/EnterpriseSystems-2026/prescription-management-db/blob/main/scripts/seed.mjs) applies the W2 grants, low-stock M102 and expiry-day M103 overrides in the counter profile. The unmodified v1 cases below remain the reference for the API fixture tool. Never load the entire JSON into one environment as a set of transactions.

## Selection and isolation

| Profile | Inputs from the files | Deliberately excluded |
|---|---|---|
| Counter and stock | stores, medicines, customers, clinical, staff, grantDefaults and batches | reportOnly, reportChecks and lookup CSV |
| Access | Staff and grants plus only the customers and stock needed for that test | Other tests' grant changes and audit evidence |
| Reporting | Stores, customers, medicines, manager and administrator scope, reportOnly and reportChecks | R101, P101 and all counter walkthrough transactions |
| Lookup performance | CSV as the entire customer population, store A and an authorised Counter identity | C001–C004, batch transactions and report rows |

Use a dedicated disposable target per test worker. Record version, profile, frozen time, active grants, request label and starting balances. Verify the target name and environment before a reset. Restore the baseline between independent cases. For the final-unit race, only the two competing sessions intentionally share one target. For a retry or later sale, keep the first transaction until all reconciliation checks finish.

**Clock and labels.** Freeze the baseline at 15 January 2027, 09:12:43 UTC, Europe/London. Use 17 January for reporting so P03 has occurred. For the pre-birthday check use 14 January and move any fictional review timestamps back with the clock. Use yesterday, today and tomorrow relative to the chosen store date for expiry tests. R101 and P101 are expected example references. If the service generates IDs, record a label-to-actual-ID map and follow the actual request across all operations.

## Customer and history · KAN-4 and KAN-5

| ID | Intended case | Expected result |
|---|---|---|
| C001 | Alex Example, born 15 January 2000 | Match the supplied details. Age 26 on 14 January and 27 the next day. Show H02 and H01, Example A and Example B. |
| C002 | Different Alex Example with a different birth date and address | Never combine profiles. Missing review dates and no entries mean unknown. |
| C003 | Inactive registration | Reject the match with no profile or draft. |
| C004 | Active, reviewed sections with no entries | Show reviewed empty and the review date. |
| C999 | Intentionally absent | Clear the last selection. No protected record or draft. |

The clinical object is keyed by customer ID. Its prior entries use H02 and H01 as source references. A new completed line appears once in a subsequent authorised history read. A refusal contributes nothing. Do not import local completions again as prior medication.

## Account scenarios · KAN-36

Each listed grant inherits grantDefaults unless explicitly overridden. Credentials are created separately in a future isolated setup. System Administrator uses an organisation grant with no store. No Guest or customer identity exists.

| Staff | Scope | Expected behaviour |
|---|---|---|
| S001 and S007 | Counter, A | Independent sessions for confirmation and contention. Neither can confirm at B. |
| S002 | Inventory, A | Inspect batches. Deny history and confirmation. |
| S003 | Manager, A | A totals only. Explicit request for B or A+B is denied without totals. |
| S004 | Counter, B | After a fresh match, see permitted shared history and supply from B only. |
| S005 | Inventory, B | Deny a history read. Expect an event equivalent to E602. |
| S006 | Manager, A and B | Select both grants and reconcile all report cases. |
| S008 | Disabled, with an otherwise valid Counter grant | Generic rejection. No session. |
| S009 | System Administrator | Limited organisation reports and audit review. Deny history, self-grant, override and confirmation. |
| S010 | Enabled without a grant | Restricted session, support and sign-out only. |
| S011 | Inventory, A and B | Select one at a time. Clear prior results on switch. |

**Separate overrides.** For W2 only, add Inventory A and Counter A grants to S005 alongside Inventory B. Check that a switch rotates the context and a stale tab cannot combine roles. For the future grant-management walkthrough start S005 with no B grant, add B and revoke it. For expiry set the selected grant end equal to the request time. The end is exclusive. Discard each override before the next test.

## Stock, verification and supply · KAN-6 to KAN-9

M101 requires product DOB evidence. M102 is unflagged. M103 is used in prior history. M104 has only expired stock and M105 has a zero-balance batch at A. M999 is absent. Scope quantities to medicine as well as store.

| Independent case | Input or change | Expected evidence |
|---|---|---|
| Opening M101 | A0 expired 5, A1 eligible 4, A2 eligible 6, B1 eligible 24 | A physical 15 and usable 10. B usable 24. No alert at 10. |
| One unit | S001 matches C001, selects M101 and passes the required check | R101 revision 2 completes as P101. A1 becomes 3, A usable 9 and B stays 24. One warning, one movement and one history addition. |
| Split batch | Request five units from opening stock | Four from A1 and one from A2. Two movements, one line, one receipt. Five usable units remain. |
| Invalid or short | Try 0, −1, 1.5, 11 or M999 separately | Reject invalid units, shortage or unknown product. No partial supply. |
| ID check | Leave pending, record fail or unavailable in separate runs, then try M102 | Pending cannot confirm. Negative outcome ends the attempt. M102 needs no extra check. |
| Change and replay | Change approved quantity at revision 2, then submit the old confirmation | Revision 3 requires renewed checks. Reject stale submission. Change customer or store by opening a different matched request. |
| Alerts | Set A1 to 5, 4, 3 or 0 with A2 at 6, 6, 6 or 0 respectively | Usable 11, 10, 9 or 0. Alert only at 9 and 0. A fresh lookup at 10 clears the warning. |
| Boundary | Move A1 expiry to the business date | Under agreed BR3 usable remains 10. On the following local date only A2 contributes 6. |
| Empty or expired | Read M104, M105 and M999 at A | expiredOnly, outOfStock and unknownMedicine respectively. No invented zero for an unknown product. |
| Lost response | Suppress the original reply, check R101, retry, then supply one more under R102 | Only two real sales. P101 remains 10 to 9. Live A is 8 and B is 24. Recovery never triggers a second handover. |
| Last unit | Set A1 to 1 and A2 to 0. Prepare distinct eligible requests R201 and R202 for S001 and S007. | One completion and one shortage. Exactly one movement and zero usable units. |
| Failure | Inject a failure before completion or during required audit persistence | No committed movement, history addition or receipt. Reconcile uncertain outcomes before another attempt. |

## Reporting · KAN-10

Use the reportOnly array independently. The reference P04 labels a refused attempt, never a receipt. Materialise only the three completed records as supplies when a full relational fixture is needed. Keep a consistent assignment, verification and movement history in that isolated profile. Never change the opening inventory profile to manufacture the reports.

| S006 filter over both stores | Expected reference set | Count | Units |
|---|---|---:|---:|
| All | P01, P02, P03 | 3 | 6 |
| 15 January only | P01, P02 | 2 | 3 |
| C001 | P01, P03 | 2 | 4 |
| M102 | P02, P03 | 2 | 5 |
| 15 January, C001, M101 | P01 | 1 | 1 |
| 15 January, C001, M102 | Empty | 0 | 0 |

The JSON filter date represents equal inclusive from and to bounds. Compare sets independently of pagination. P01 is exactly at local midnight, P02 is at 23:59 and P03 is at the next midnight. A reversed range is invalid. Discard old results. A denied store must never expose counts.

## Responsiveness · N04

Load only the 1,000 rows in [lookup-1000.csv](data/lookup-1000.csv). Interpret birthDate as a calendar date and active as a Boolean. Supply the exact name and birth date in each row. Capture cold startup separately. Exclude one named warm-up, L1000. Then time these 20 lookups in order.

L0001, L0051, L0101, L0151, L0201, L0251, L0301, L0351, L0401, L0451, L0501, L0551, L0601, L0651, L0701, L0751, L0801, L0851, L0901, L0951.

Measure from submit to correct visible profile. Clear or safely close each draft outside the timed interval. Record every duration, mismatch, timeout and environment revision. At least 19 of 20 must be correct within two seconds. A correct but late result is a miss. This is a small classroom benchmark. No timings have been collected.
