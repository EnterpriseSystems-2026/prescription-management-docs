# Scrum workflow and release plan

[KAN-85 · Independent development tools](../05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](../05-development-readiness/Foundation-audit.md)

**29 December 2026** · [Jira status and sprint forecast](Refined-backlog.md) · 35 Done, 16 In Refinement, 1 In Review, 1 In Progress and 42 To Do. Sprint 1 is active and Sprint 2 is planned. Remaining work totals 29 points in Sprint 1 and 36 in Sprint 2.

[Sprint 1 · Delivery subtasks and review evidence](Sprint-1-subtasks.md) · [Sprint 2 · Delivery subtasks and review evidence](Sprint-2-subtasks.md)

Apply the [Definition of Ready](../05-development-readiness/Definition-of-Ready.md) at refinement and the [Definition of Done](../05-development-readiness/Definition-of-Done.md) at review. KAN-38 is outside the current sprint estimates.

Include four-role enforcement and a read-only audit view. Administrative maintenance, repeats and partial dispensing have no sprint allocation. [Decision record](../03-system-design/Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**COMP70047 · Prescription Management System · Three-person team**

Use the [Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) for prioritisation and the [board](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2) for work in an active sprint. Jira records actual progress. This plan gives the team a forecast to review together.

## Acceptance dependencies

The ten [refined stories](Refined-backlog.md) use eleven Jira Blocks links. KAN-40 enables KAN-41. Scoped customer and stock work then run in parallel. KAN-8 is the integration point for three preserved checks.

| Original criterion | Sprint 1 result | Sprint 2 result |
|---|---|---|
| KAN-4 AC3 | Mismatch clears selection and prevents a draft. | KAN-8 AC6 rejects direct confirmation with no effects. |
| KAN-5 AC4 | Seeded records show completed lines once and exclude refusals. | KAN-8 AC7 proves exactly one live addition after retry. |
| KAN-7 AC2–3 | Refusal and edit invalidation are enforced. | KAN-8 AC8 rejects bypass with missing, failed or stale evidence. |

Judge Sprint 1 against the revised criteria only. All three integrated checks remain mandatory for KAN-8. KAN-42 reviews existing security events independently of supply. The writer belongs to KAN-40, with enforcement in KAN-41 and transaction-specific checks in KAN-8.

## Gantt chart

| Sprint | Planned UK dates | Stories | Foundation | Design Done | Jira total | Remaining |
|---|---|---:|---:|---:|---:|---:|
| KAN Sprint 1 | 28 Dec 2026–10 Jan 2027 | 20 | 16 | 6 | 42 | **29** |
| KAN Sprint 2 | 11–24 Jan 2027 | 18 | 18 | 8 | 44 | **36** |
| **Total** | | **38** | **34** | **14** | **86** | **65** |

[KAN-83](https://enterprisesystems-2026.atlassian.net/browse/KAN-83) adds KAN-84–91 in Sprint 1 and KAN-92–95 in Sprint 2. KAN-86, KAN-87 and KAN-89 completed seven of the 16 Sprint 1 foundation points. The 14 design points closed before the first sprint and are excluded from velocity. All 47 subtasks remain unestimated. Jira shows Sprint 1 active from 27 December at 15:46 UTC, one day before the planned window. Sprint 2 remains planned. The team has no measured velocity.

The 27 December milestone records design closure. Bars show allocation windows. Dependencies govern the actual order. Sprint bars show the original planned windows. The release target and handover buffer remain provisional.

```mermaid
gantt
    title COMP70047 – 65 points remaining
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off
    section Before Sprint 1
    Design closed (14 pts) :done, milestone, design, 2026-12-27, 0d
    section Sprint 1 (29 pts)
    Setup and integration (9 pts) :t1, 2026-12-28, 14d
    Access, customer, stock and ID (20 pts) :s1, 2026-12-28, 14d
    Review and retrospective :milestone, r1, 2027-01-10, 0d
    section Sprint 2 (36 pts)
    CI, data, Azure and recovery (18 pts) :t2, 2027-01-11, 14d
    Supply, warnings, reports and audit (18 pts) :s2, 2027-01-11, 14d
    Demo and retrospective :milestone, r2, 2027-01-24, 0d
    section Handover
    Feedback and release checks :buffer, 2027-01-25, 14d
    Release target :milestone, rel, 2027-02-05, 0d
    Submission checks :pack, 2027-02-08, 2d
    Submission deadline :milestone, due, 2027-02-10, 0d
```

### Epic allocation

| Jira epic | Sprint 1 · 28 Dec 2026–10 Jan 2027 | Sprint 2 · 11–24 Jan 2027 |
| --- | --- | --- |
| [KAN-11](https://enterprisesystems-2026.atlassian.net/browse/KAN-11) Customer records | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) Verify customer (3), [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) Review record (3) | — |
| [KAN-12](https://enterprisesystems-2026.atlassian.net/browse/KAN-12) Fulfilment | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) Required ID check (3) | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) Confirm once (8) |
| [KAN-13](https://enterprisesystems-2026.atlassian.net/browse/KAN-13) Inventory | [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) Store and batch stock (3) | [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) Low-stock warning (2) |
| [KAN-14](https://enterprisesystems-2026.atlassian.net/browse/KAN-14) Reporting | — | [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) Investigate prescriptions (5) |
| [KAN-15](https://enterprisesystems-2026.atlassian.net/browse/KAN-15) System analysis and design (Done) | KAN-16–19, KAN-21 and KAN-22 (6) | KAN-20, KAN-23–27 and KAN-30 (8) |
| [KAN-39](https://enterprisesystems-2026.atlassian.net/browse/KAN-39) Staff access and audit | KAN-40 Authentication (3), KAN-41 Authorisation (5) | KAN-42 Audit review (3) |
| [KAN-83](https://enterprisesystems-2026.atlassian.net/browse/KAN-83) Technical foundation | KAN-84–91 (9 remaining, KAN-86, KAN-87 and KAN-89 done) | KAN-92–95 (18) |
| **Jira total** | **42 points** | **44 points** |
| Design already Done | 6 | 8 |
| KAN-86, KAN-87 and KAN-89 foundation Done | 7 | 0 |
| **Remaining** | **29 points** | **36 points** |

| Window | Proposed scope | Review question |
| --- | --- | --- |
| 28 Dec 2026–10 Jan 2027 | Confirm KAN-84 and KAN-85, establish the KAN-86–91 baselines and run KAN-40 and KAN-41 before [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) customer verification, [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) history and [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) stock. Include [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) product ID checks. | Can staff identify the right customer and see the right store balance? Check that flagged products prompt staff and unflagged ones do not. |
| 11–24 Jan | Coordinate KAN-92–95 with integration and release checks. Review audit access in KAN-42. Complete [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) confirmation. Include [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) warnings and [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) reports. | Do refusal, retry and competing requests produce the correct totals? Can another member repeat the demo? |
| 25 Jan–7 Feb, buffer | Select improvements from actual feedback. Aim to verify the release by 5 Feb, before semester closure on 6 Feb. | What changed because of feedback? Can the team reproduce the release from the recorded revisions? |
| 8–10 Feb | Verify submission packaging and individual evidence. Both assessments are due 10 February 2027. | Have the team checked the upload time, forms, files and receipts? |

Include installation and handover in Sprint 2. Verify the ID check again with real confirmation. The buffer is outside Jira sprints. Keep partially delivered stories open. A sprint date alone never changes a ticket's status.

## Jira workflow

| View | When to use it |
|---|---|
| [Planning Kanban · Board 3](https://enterprisesystems-2026.atlassian.net/jira/people/712020%3Adc77a21b-ae82-4ee0-8e2f-a293c5ff804b/boards/3) | Inspect planned and unscheduled work together, including epics and subtasks. No active sprint is required. |
| [Scrum · Board 2](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2) | Follow active sprint work during delivery. An empty board is expected before the first sprint starts. |
| [Backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) | Refine stories, check dependencies and compare the point totals for each sprint. |

**One set of issues.** Moving a card to another status changes the underlying Jira issue wherever it appears. Use filters for a walkthrough and reserve status changes for actual progress. Count estimates on stories and separately estimated tasks only. The Kanban card count includes unestimated work.

The planning board lives under Chamara’s profile. The KAN space has viewer access to [KAN – All project work](https://enterprisesystems-2026.atlassian.net/issues/?filter=10002), which uses `project = KAN ORDER BY Rank ASC`. The Kanban sub-filter includes issues with an unreleased version or no fix version. For a complete historical search, use the saved filter directly.

### Column mappings and work in progress

Both boards use the same eight columns and nine visible statuses. The final column accepts two statuses. The WIP maximum counts work items. A dash means no configured limit.

| Board column | Jira status | WIP maximum | When to move the item here |
|---|---|---:|---|
| To Do | To Do | — | A new story records the user, need and value. It can remain in the backlog without a sprint. |
| In Refinement | In Refinement | — | The team is clarifying scope, examples, dependencies and unanswered questions. |
| Ready for Dev | Ready for Dev | — | The team understands the acceptance criteria, failure cases, dependencies and estimate. A ready item can still be unscheduled. |
| In Development | In Progress | 2 | Someone has begun the agreed work. Jira retains its shared In Progress status. Link the branch when one exists. |
| In Review | In Review | 1 | The author has provided a reviewable change, evidence of their own checks and a request for peer review. |
| In QA | In QA | 1 | The reviewed increment is available for independent acceptance checks. Record version, expected result, actual result and evidence. |
| Ready for Deployment | Ready for Deployment | — | QA passed. The team has identified release revisions, dependencies and recovery steps. This is unfinished work. |
| In Production / Done | In Production | — | The release reached the agreed production target and a post-deployment check passed. Record the release and result. |
| In Production / Done | Done | — | A non-deployment item, such as a reviewed document, meets its acceptance criteria. Do not use this to bypass a required release. |

**Daily Scrum.** Two development slots allow one active item per developer. A single review slot and a single QA slot keep handoffs visible. If a column is full, help finish or unblock its work before pulling another item. These limits guide team decisions. They do not change story points or assign work automatically.

**Exceptions.** Return failed reviews and QA failures to In Development with the reason and a reproducible example. Flag blocked work in its current column with the blocker, responsible person and next check. After a rollback, reopen affected work and record what happened. These are team conventions. Column order does not enforce transitions.

### Shared custom filters

Open **Custom filters** on either board. Clear the selection before comparing totals. The four queries below are saved separately on each board. When changing a filter, compare [Scrum settings](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/settings/boards/2/custom-filters) with **Board settings → Custom filters** on the planning Kanban.

| Filter | Saved JQL | Team use |
|---|---|---|
| User stories | `issuetype = Story` | Review story scope and estimates. Separate design tasks are excluded, so the story subtotal differs from the sprint total. |
| Flagged blockers | `Flagged IS NOT EMPTY AND statusCategory != Done` | Discuss flagged unfinished work. A dependency link alone does not set a flag. |
| Review and QA | `status in ("In Review", "In QA")` | Agree who will review the change or run independent acceptance checks next. |
| Release candidates | `status = "Ready for Deployment"` | Check release revisions, dependencies and recovery steps before deployment. |

For example, if QA finds a duplicate history entry on a confirmation retry, record the failing case on KAN-8 and return it to In Development. Flag it only if progress is blocked. After correction, repeat peer review and QA before moving it to Ready for Deployment.

## Two-week Scrum routine

| Event | Suggested timing | Output |
| --- | --- | --- |
| Planning | Day 1, 45 minutes | Agree one sprint goal, actual availability, eligible stories and the smallest integrated demonstration. |
| Daily Scrum | Each working day, 15 minutes | Check progress towards the goal, surface blockers and adjust the plan. Finish open reviews before taking more work. |
| Refinement | Mid-sprint, 30 minutes | Compare estimates together, split oversized stories and resolve dependencies for the next iteration. |
| Review | Last working day, 30 minutes | Demonstrate the increment, capture feedback and link decisions to backlog changes. |
| Retrospective | After review, 20 minutes | Choose one improvement, assign an owner and check its impact in the next iteration. |

Confirm the Product Owner and Scrum Master with the team. The project lead coordinates priorities and evidence, the frontend developer leads staff journeys and browser checks, and the backend developer leads API and database checks. Share review and acceptance work. As a starting point, limit each developer to one active implementation story.

## Traceability and completion

For example, US05 maps to [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8). Use a branch such as `feature/KAN-8-confirm-prescription` when implementation is authorised. Include the Jira key in the commit and PR title. Follow the [branch rules](https://github.com/EnterpriseSystems-2026/.github/blob/dev/CONTRIBUTING.md) for feature PRs into dev and reviewed releases into main.

Before closing a story, check every acceptance criterion, link related PRs across repositories, record peer review and tests, update relevant documentation and verify the delivery target. Merging a PR alone does not prove deployment. Where production access is unavailable, agree the assessed target explicitly and record the actual environment.

At each review, retain a short record of the sprint goal, demonstrated stories, incomplete items, feedback and next action. Keep individual assessments private. Never present estimates or proposed dates as actual delivery evidence.
