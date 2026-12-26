# KAN-35 · Investigate completed prescriptions

Manager scope comes from active assignments. System Administrator may use the same restricted report across all stores. Neither receives a clinical profile. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-35-Reporting.drawio) · [KAN-35](https://enterprisesystems-2026.atlassian.net/browse/KAN-35) under [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10)

For 15 January 2027 the manager should find **two completed prescriptions and three units**. P01 and P02 qualify. P03 belongs to the following day and P04 was refused. Use the [independent report records](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#independent-report-fixture) for this walkthrough. The stock example P101 belongs to a different dataset.

## 01 · Reconcile a local day · US07 AC1

![A manager checks both stores. The report returns P01 and P02 with one and two units respectively.](KAN-35-Reporting-Totals.png)

Start on [screen 07](../../wireframes/KAN-22-HCI-Reports.png) with a manager assigned to A and B. Use the completion time. Convert each store’s local start of day and the midnight after the last selected day to UTC. Include the start and exclude the upper bound. This admits P01 at 00:00 and P02 at 23:59 without swallowing P03 at 00:00 on 16 January.

Count each matching receipt once and sum each matching line once. A five-unit line supplied from two batches still contributes five units. Joining each movement to the full line quantity would double the reported total. See the [KAN-21 reconciliation](../../erd/README.md#kan-10--reconcile-reports).

## 02 · Apply filters together · US07 AC1 and AC2

![The same date and customer return P01 for M101 and a valid empty result for M102.](KAN-35-Reporting-Filters.png)

All selected filters must hold for the same completed supply. Reset between independent checks.

| Selection across A and B | References | Receipts | Units |
| --- | --- | ---: | ---: |
| All dates and items | P01, P02, P03 | 3 | 6 |
| 15 January | P01, P02 | 2 | 3 |
| C001 | P01, P03 | 2 | 4 |
| M102 | P02, P03 | 2 | 5 |
| 15 January, C001, M101 | P01 | 1 | 1 |
| 15 January, C001, M102 | None | 0 | 0 |

A successful empty search retains its filters, removes old rows, shows zero totals and offers reset. A failed retrieval should show an error and offer retry without publishing a count.

## 03 · Validate scope before counting · US07 AC2 and AC3

![Reversed dates and denied store access return no counts. An A-only manager sees P01 and P02 over all permitted dates.](KAN-35-Reporting-Access.png)

Clear stale results when submitting a new search. Reject 16 January through 15 January before querying completions. For an explicit B request from a manager assigned only to A, return no B rows or aggregates. For all permitted stores, limit that manager to A before computing totals. Even across all dates the result is two receipts and three units.

Show active filters, local completion time, reference, store, customer ID, medicine and quantity. Exclude address, date of birth, allergies, conditions and clinical history. This read-only interaction leaves stock and supplies unchanged.

## KAN-35 review for deployment

All six filter examples reconcile with the independent source records, including the combined zero-result search. An A-only manager sees P01 and P02 across all dates, never P03 or its units. Reversed dates return a correction without totals. The sequence remains consistent with KAN-10 AC1–3. The [KAN-25 rehearsal](../../deployment/README.md) therefore checks store permissions at the API and applies the same local-day boundaries in both environments. No live query or team acceptance is claimed.

## Evidence and open decisions

[US07](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us07--investigate-prescriptions) and [UC07](../../use-cases/README.md#uc07) detail R04. The [assignment guide](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) identifies the working pharmacy case in Assignment.docx images 7–8. The Bizagi lecture examples inform the manager handoff and decision paths in [KAN-16](../../to-be/README.md). The sequence adds the order of validation, retrieval and counting.

Use completion date and count each completed store request once. Ask the project and frontend leads to explain the midnight boundary and compare an empty result with a denied query. Record their feedback and decision on KAN-35. Peer review and runtime verification remain pending.

Open the shared source in draw.io and export Totals, Filters and Access to the corresponding PNG files after edits.
