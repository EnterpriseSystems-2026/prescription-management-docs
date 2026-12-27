# Scrum workflow and release plan

Apply the [Definition of Ready](../05-development-readiness/Definition-of-Ready.md) at refinement and the [Definition of Done](../05-development-readiness/Definition-of-Done.md) at review. KAN-38 is outside the current sprint estimates.

Keep the seven-story forecast. Include four-role access checks in refinement. The administration dashboard, repeats and partial dispensing have no sprint allocation. [Decision record](../03-system-design/Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**COMP70047 · Prescription Management System · Three-person team**

Use the [Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) for prioritisation and the [board](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2) for work in an active sprint. Jira records actual progress. This plan gives the team a forecast to review together.

## Acceptance dependencies

The forecast places US01–US04 in Sprint 1 and the confirmation endpoint in US05 in Sprint 2. This creates a dependency that a screen walkthrough alone cannot resolve.

| Sprint 1 story | Evidence possible independently | Evidence needing integrated confirmation |
| --- | --- | --- |
| KAN-4 · US01 AC3 | Reject an inactive or mismatched lookup and clear selection. | Attempt direct confirmation and prove there is no completion, history item or deduction. |
| KAN-5 · US02 AC4 | Compare prior records with seeded completed and refused examples. | Confirm once through US05 and show one new history item after recovery. |
| KAN-7 · US04 AC2–3 | Demonstrate pending, pass, refusal and invalidation after edits. | Bypass the UI with missing or stale evidence and verify rejection without stock effects. |

At planning, either bring the necessary confirmation behaviour forward and re-estimate, or agree an explicit split with linked follow-up criteria. Otherwise leave these stories open until the integrated checks pass. Do not claim points for an incomplete story. No Jira scope, dates or points change through this review. Revisit remaining effort now that the design drafts exist.

## Gantt chart

**46 points across two future sprints.** The seven stories account for 24 points. The 13 shared design tasks add 22. The seven sequence subtasks are included in their parent stories. [Design task breakdown](../03-system-design/Design-plan.md)

| Sprint | UK dates | Stories | Core design | Stretch design | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| KAN Sprint 1 | 28 Dec 2026–10 Jan 2027 | 12 | 9 | 2 | **23** |
| KAN Sprint 2 | 11–24 Jan 2027 | 12 | 2 | 9 | **23** |
| **Total** | | **24** | **11** | **11** | **46** |

The bars show the Jira planning windows. They do not imply individual task dates or completed work. Review milestones and the release target are proposed. The period after 24 January is a buffer outside the two sprints.

```mermaid
gantt
    title COMP70047 sprint forecast
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    tickInterval 1week
    todayMarker off
    section Sprint 1
    Customer records, stock and ID (12 pts) :s1, 2026-12-28, 14d
    BPMN, ERD and wireframes (9 pts) :d1, 2026-12-28, 14d
    Stretch - context and architecture (2 pts) :x1, 2026-12-28, 14d
    Review and retrospective :milestone, r1, 2027-01-10, 0d
    section Sprint 2
    Supply, warnings and reports (12 pts) :s2, 2027-01-11, 14d
    Prescription lifecycle (2 pts) :d2, 2027-01-11, 14d
    Stretch - six supporting views (9 pts) :x2, 2027-01-11, 14d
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
| [KAN-12](https://enterprisesystems-2026.atlassian.net/browse/KAN-12) Fulfilment | [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) Required ID check (3) | [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) Confirm once (5) |
| [KAN-13](https://enterprisesystems-2026.atlassian.net/browse/KAN-13) Inventory | [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) Store and batch stock (3) | [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) Low-stock warning (2) |
| [KAN-14](https://enterprisesystems-2026.atlassian.net/browse/KAN-14) Reporting | — | [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) Investigate prescriptions (5) |
| [KAN-15](https://enterprisesystems-2026.atlassian.net/browse/KAN-15) System analysis and design | KAN-16–19, KAN-21 and KAN-22 (11) | KAN-20, KAN-23–27 and KAN-30 (11) |
| **Total** | **23 points** | **23 points** |

| Window | Proposed scope | Review question |
| --- | --- | --- |
| 28 Dec 2026–10 Jan 2027 | [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) customer verification, [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) history and [KAN-6](https://enterprisesystems-2026.atlassian.net/browse/KAN-6) stock. Include [KAN-7](https://enterprisesystems-2026.atlassian.net/browse/KAN-7) product ID checks. | Can staff identify the right customer and see the right store balance? Check that flagged products prompt staff and unflagged ones do not. |
| 11–24 Jan | Complete [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) confirmation. Include [KAN-9](https://enterprisesystems-2026.atlassian.net/browse/KAN-9) warnings and [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) reports. | Do refusal, retry and competing requests produce the correct totals? Can another member repeat the demo? |
| 25 Jan–7 Feb, buffer | Select improvements from actual feedback. Aim to verify the release by 5 Feb, before semester closure on 6 Feb. | What changed because of feedback? Can the team reproduce the release from the recorded revisions? |
| 8–10 Feb | Verify submission packaging and individual evidence. Both assessments are due 10 February 2027. | Have the team checked the upload time, forms, files and receipts? |

Include installation and handover in Sprint 2. Verify the ID check again with real confirmation. The buffer is outside Jira sprints. Keep partially delivered stories open. A sprint date alone never changes a ticket's status.

## Jira workflow

| Board column | Jira status | When to move the item here |
| --- | --- | --- |
| To Do | To Do | A new story records the user, need and value. It can remain in the backlog without a sprint. |
| In Refinement | In Refinement | The team is clarifying scope, examples, dependencies and unanswered questions. |
| Ready for Dev | Ready for Dev | The team understands the acceptance criteria, failure cases, dependencies and estimate. A ready item can still be unscheduled. |
| In Development | In Progress | Someone has begun the agreed work. Jira retains its shared In Progress status. Link the branch when one exists. |
| In Review | In Review | The author has provided a reviewable change, evidence of their own checks and a request for peer review. |
| In QA | In QA | The reviewed increment is available for independent acceptance checks. Record version, expected result, actual result and evidence. |
| Ready for Deployment | Ready for Deployment | QA passed. The team has identified release revisions, dependencies and recovery steps. This is unfinished work. |
| In Production / Done | In Production | The release reached the agreed production target and a post-deployment check passed. Record the release and result. |
| In Production / Done | Done | A non-deployment item, such as a reviewed document, meets its acceptance criteria. Do not use this to bypass a required release. |

**Exceptions.** Return failed reviews and QA failures to In Development with the reason and a reproducible example. Flag blocked work in its current column with the blocker, responsible person and next check. After a rollback, reopen affected work and record what happened. These are team conventions. Column order does not enforce transitions.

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
