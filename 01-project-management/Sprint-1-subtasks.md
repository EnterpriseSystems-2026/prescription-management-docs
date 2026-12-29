# Sprint 1 delivery subtasks

[KAN-47 · Live workspace checks on pms_dev and four-role policy tests](../05-development-readiness/KAN-47-Workspace-Authorisation.md)

[KAN-49 · Grant integrity and database evidence](../05-development-readiness/KAN-49-Grant-Integrity.md)

[KAN-43 · Backend session checks and handover](../05-development-readiness/KAN-43-Backend-Sessions.md)

[KAN-45 · Session mappings and disposable MySQL results](../05-development-readiness/KAN-45-Session-Persistence.md)

[KAN-85 · Independent development tools](../05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](../05-development-readiness/Foundation-audit.md)

[Refined backlog](Refined-backlog.md) · [Jira Sprint 1](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) · [Acceptance criteria](../02-system-analysis/Business-Requirements-and-User-Stories.md)

**28 December 2026 to 10 January 2027 · Planned.** The goal is a restricted staff session, a verified customer and a store-specific stock and ID decision. A completed supply belongs to Sprint 2.

**29 points remaining.** Six stories in refinement carry 20 points. KAN-86, KAN-87 and KAN-89 closed seven of the 16 foundation points. The other five tasks carry nine points for the assessment decision, tools, component setup and integration rehearsal. KAN-86 verified the KAN-89 pins. Complete KAN-91 before integrated acceptance. Six design points are already Done. The 24 delivery and four sequence subtasks add no points.

## Three-member handoff

| Lead and Jira label | Responsibility | Handoff |
|---|---|---|
| Chamara · `backend-lead` | Six backend and six database subtasks | Keep one EF migration history in the API repository. Share fixture expectations and database checks in the DB repository. Supply API and persistence results. |
| Frontend lead · `frontend-lead` | Six frontend subtasks | Prepare screens against the [contract](../03-system-design/contracts/README.md), integrate with the API and supply browser evidence. |
| Project lead · `project-lead` | Six testing subtasks | Prepare [synthetic cases](../05-development-readiness/Synthetic-test-data.md), coordinate independent checks and reconcile results with both developers. |

Labels record proposed ownership. Confirm individual assignees at planning. Filter Jira with `project = KAN AND labels = s1-delivery` and add a lead label to see one person's work. The number of tickets measures neither effort nor individual performance.

## Recommended order

1. Review the [Ready checklist](../05-development-readiness/Definition-of-Ready.md) and agree the session and grant relationships together. Deliver KAN-40 before KAN-41. Use synthetic policy inputs while business routes are pending.
2. After KAN-41, KAN-4 and KAN-6 can proceed independently. Prioritise KAN-4 on the backend to release KAN-5. Prepare stock fixtures and screens in parallel. Keep one implementation story active per developer.
3. KAN-5 needs KAN-4. KAN-7 needs both KAN-4 and KAN-6. Recheck permissions on each integrated route. Reforecast with the team if integration runs late.
4. Apply the [Done checklist](../05-development-readiness/Definition-of-Done.md) per story. Link each criterion to the revision, actor, store, fixture, expected and actual result, reviewer and any defect. Keep failures open.

## Jira work map

Each row links the story and its four delivery subtasks. The detailed checks below are planned evidence.

| Story | Points | Backend | Frontend | Database | Testing |
|---|---:|---|---|---|---|
| [KAN-40](https://enterprisesystems-2026.atlassian.net/browse/KAN-40) · Sign-in and session lifecycle | 3 | [KAN-43](https://enterprisesystems-2026.atlassian.net/browse/KAN-43) | [KAN-44](https://enterprisesystems-2026.atlassian.net/browse/KAN-44) | [KAN-45](https://enterprisesystems-2026.atlassian.net/browse/KAN-45) | [KAN-46](https://enterprisesystems-2026.atlassian.net/browse/KAN-46) |
| [KAN-41](https://enterprisesystems-2026.atlassian.net/browse/KAN-41) · Role and store authorisation | 5 | [KAN-47](https://enterprisesystems-2026.atlassian.net/browse/KAN-47) | [KAN-48](https://enterprisesystems-2026.atlassian.net/browse/KAN-48) | [KAN-49](https://enterprisesystems-2026.atlassian.net/browse/KAN-49) | [KAN-50](https://enterprisesystems-2026.atlassian.net/browse/KAN-50) |
| [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) · Customer verification | 3 | [KAN-51](https://enterprisesystems-2026.atlassian.net/browse/KAN-51) | [KAN-52](https://enterprisesystems-2026.atlassian.net/browse/KAN-52) | [KAN-53](https://enterprisesystems-2026.atlassian.net/browse/KAN-53) | [KAN-54](https://enterprisesystems-2026.atlassian.net/browse/KAN-54) |
| [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) · Store stock availability | 3 | [KAN-55](https://enterprisesystems-2026.atlassian.net/browse/KAN-55) | [KAN-56](https://enterprisesystems-2026.atlassian.net/browse/KAN-56) | [KAN-57](https://enterprisesystems-2026.atlassian.net/browse/KAN-57) | [KAN-58](https://enterprisesystems-2026.atlassian.net/browse/KAN-58) |
| [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · Customer history | 3 | [KAN-59](https://enterprisesystems-2026.atlassian.net/browse/KAN-59) | [KAN-60](https://enterprisesystems-2026.atlassian.net/browse/KAN-60) | [KAN-61](https://enterprisesystems-2026.atlassian.net/browse/KAN-61) | [KAN-62](https://enterprisesystems-2026.atlassian.net/browse/KAN-62) |
| [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) · Product ID checks | 3 | [KAN-63](https://enterprisesystems-2026.atlassian.net/browse/KAN-63) | [KAN-64](https://enterprisesystems-2026.atlassian.net/browse/KAN-64) | [KAN-65](https://enterprisesystems-2026.atlassian.net/browse/KAN-65) | [KAN-66](https://enterprisesystems-2026.atlassian.net/browse/KAN-66) |

## KAN-40 · Sign-in and session lifecycle

[KAN-40 · Staff sign-in, database mappings and acceptance tests](../05-development-readiness/KAN-40-Authentication.md)

| Delivery task | Review evidence |
|---|---|
| [Backend · Restrict sessions and record sign-in outcomes](https://enterprisesystems-2026.atlassian.net/browse/KAN-43) | Show a rejected stale cookie and a redacted sign-in event. |
| [Frontend · Build sign-in and locked session states](https://enterprisesystems-2026.atlassian.net/browse/KAN-44) | Demonstrate two tabs, an interrupted logout and recovery without stale data. |
| [Database · Persist staff sessions and minimal events](https://enterprisesystems-2026.atlassian.net/browse/KAN-45) | Rebuild a clean MySQL fixture and verify expiry, revocation and retained events. |
| [Testing · Exercise authentication and session failures](https://enterprisesystems-2026.atlassian.net/browse/KAN-46) | Record AC1–4 outcomes with redacted writer evidence and no raw secrets. |

## KAN-41 · Role and store authorisation

[KAN-41 · Workspace selection and cross-store access](../05-development-readiness/KAN-41-Workspace-Authorisation.md)

| Delivery task | Review evidence |
|---|---|
| [Backend · Done · Enforce role and store policies](https://enterprisesystems-2026.atlassian.net/browse/KAN-47) | Show denied elevation, ungranted totals, administrator supply and unmatched clinical reads with policy fixtures. |
| [Frontend · Constrain workspace selection and clear stale views](https://enterprisesystems-2026.atlassian.net/browse/KAN-48) | Demonstrate a late store A response after switching to B and a revoked grant. |
| [Database · Constrain active grants and assignments](https://enterprisesystems-2026.atlassian.net/browse/KAN-49) | Check duplicate, expired and revoked assignments and an organisation-only session. |
| [Testing · Verify the four-role access matrix](https://enterprisesystems-2026.atlassian.net/browse/KAN-50) | Record allow and deny pairs, event references and withheld output for AC1–4. |

## KAN-4 · Customer verification

[KAN-51 · Live pms_dev results and disposable encounter tests](../05-development-readiness/KAN-51-Customer-Verification.md)

[KAN-53 · Local pms_dev installation and disposable MySQL checks](../05-development-readiness/KAN-53-Customer-Persistence.md)

[KAN-4 · Customer verification, persistence and planned checks](../05-development-readiness/KAN-4-Customer-Verification.md)

| Delivery task | Review evidence |
|---|---|
| [Backend · Done · Gate encounters on a current customer match](https://enterprisesystems-2026.atlassian.net/browse/KAN-51) | C001 opened a draft. A failed match denied the previous profile and created no new draft. History remains separate. |
| [Frontend · Clear prior customer details on a failed match](https://enterprisesystems-2026.atlassian.net/browse/KAN-52) | Switch from C001 to an unknown customer and show no prior details or enabled request. |
| [Database · Done · Prepare customer lookup and match fixtures](https://enterprisesystems-2026.atlassian.net/browse/KAN-53) | Verify distinct same-name records, no unknown match and no draft on failed verification. |
| [Testing · Check match success and failed selection](https://enterprisesystems-2026.atlassian.net/browse/KAN-54) | Record AC1–3 with cleared UI and no draft. Direct confirmation rejection belongs to KAN-8 AC6. |

## KAN-6 · Store stock availability

[KAN-6 · Stock availability, batch mapping and ST01–11](../05-development-readiness/KAN-6-Stock-Availability.md)

[KAN-57 · Local stock batches and disposable MySQL evidence](../05-development-readiness/KAN-57-Stock-Persistence.md)

D1–D4 and the KAN-41 backend-only handoff are agreed. KAN-57 is Done. KAN-55 is Done. The local HTTPS run verified all eight batches and all four roles on 29 December 2026. [KAN-55 · Stock availability and inventory API tests](../05-development-readiness/KAN-55-Stock-Reads.md). KAN-58 retains independent acceptance.

| Delivery task | Review evidence |
|---|---|
| [Backend · Calculate scoped availability and batch detail](https://enterprisesystems-2026.atlassian.net/browse/KAN-55) | Verify A totals 15 physical and 10 usable, B totals 24 usable and a forged store is denied. |
| [Frontend · Display scoped quantities and expiry states](https://enterprisesystems-2026.atlassian.net/browse/KAN-56) | Demonstrate three batches in A, then B without A rows and the zero-usable case. |
| [Database · Isolate batch balances by store and medicine](https://enterprisesystems-2026.atlassian.net/browse/KAN-57) | Reconcile the three A batches and B independently against the synthetic profile without a stock write. |
| [Testing · Reconcile quantities and store isolation](https://enterprisesystems-2026.atlassian.net/browse/KAN-58) | Record AC1–3 with the fixture date, expected totals, API results and browser observations. |

## KAN-5 · Customer history

[KAN-59 · Live HTTPS results on pms_dev and disposable MySQL tests](../05-development-readiness/KAN-59-Medication-History.md)

[KAN-61 · Local pms_dev medications and disposable MySQL checks](../05-development-readiness/KAN-61-Medication-Persistence.md)

[KAN-5 · Medication history decisions and MH01–24](../05-development-readiness/KAN-5-Medication-History.md)

KAN-61 is Done. KAN-59 is Done under the KAN-4 backend handoff. Retain the story dependency for integrated acceptance. KAN-61 owns the four shared tables, KAN-57 adds batches and KAN-69 adds movements. KAN-62 covers independent acceptance.

| Delivery task | Review evidence |
|---|---|
| [Backend · Return matched history and derived age](https://enterprisesystems-2026.atlassian.net/browse/KAN-59) | Verify birthday boundaries and rejected reads after loss of authority. |
| [Frontend · Present verified details and allergy states](https://enterprisesystems-2026.atlassian.net/browse/KAN-60) | Demonstrate the two same-name records and verify no old details remain after denial. |
| [Database · Done · Prepare isolated completed and refused histories](https://enterprisesystems-2026.atlassian.net/browse/KAN-61) | C001 reconciled two prior records and two completed lines. The refused line and C002 completion were excluded. |
| [Testing · Verify history isolation and birthday boundaries](https://enterprisesystems-2026.atlassian.net/browse/KAN-62) | Record AC1–4 using fixtures. Live confirmation and retry remain KAN-8 AC7. |

## KAN-7 · Product ID checks

[KAN-7 · Product ID verification, agreed decisions and ID01–22](../05-development-readiness/KAN-7-Product-ID-Verification.md)

KAN-7 remains in refinement. D1–D4 are agreed. Confirm the KAN-4 and KAN-6 backend handoff before implementation. Check KAN-65 line integrity and permissions before KAN-63 selection and product decisions. The three points remain on the story. All checks are planned.

| Delivery task | Review evidence |
|---|---|
| [Backend · Bind verification to the current request revision](https://enterprisesystems-2026.atlassian.net/browse/KAN-63) | Show M101 pending, M102 exempt, edits invalidating evidence and safe status recovery and cancellation. |
| [Frontend · Guide staff through required ID checks](https://enterprisesystems-2026.atlassian.net/browse/KAN-64) | Show no prompt for M102 and a fresh check when replaced with M101. |
| [Database · Preserve revision-specific verification outcomes](https://enterprisesystems-2026.atlassian.net/browse/KAN-65) | Prove the unique request key, retained refusals, unchanged stock and one accepted decision per pending revision. |
| [Testing · Check flagged items, refusal and edits](https://enterprisesystems-2026.atlassian.net/browse/KAN-66) | Record AC1–3 and refusal evidence. Direct confirmation bypass tests remain KAN-8 AC8. |

## Carry forward to Sprint 2

Keep [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) AC6–8 open for direct confirmation after a mismatch, one live history addition after retry and rejection of missing or stale ID evidence. KAN-40 and KAN-41 provide events for [KAN-42](https://enterprisesystems-2026.atlassian.net/browse/KAN-42). The administrator audit reader remains in Sprint 2.
