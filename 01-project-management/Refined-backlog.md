# KAN-39 · Refined two-sprint backlog

[KAN-41 · Workspace selection and cross-store access](../05-development-readiness/KAN-41-Workspace-Authorisation.md)

[KAN-40 · Staff sign-in, database mappings and acceptance tests](../05-development-readiness/KAN-40-Authentication.md)

[KAN-85 · Independent development tools](../05-development-readiness/KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](../05-development-readiness/Foundation-audit.md)

[Sprint 1 · Delivery subtasks and review evidence](Sprint-1-subtasks.md) · [Sprint 2 · Delivery subtasks and review evidence](Sprint-2-subtasks.md)

[Live Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) · [Staff access and audit epic](https://enterprisesystems-2026.atlassian.net/browse/KAN-39) · [Requirements and acceptance criteria](../02-system-analysis/Business-Requirements-and-User-Stories.md)

**Decision for planning.** Keep the two existing fortnightly windows. Start with staff access and a verified counter journey. In the second sprint, reconcile actual confirmations, reports, warnings and protected audit reads. The windows show the original plan. The team has no measured velocity.

## Jira status on 29 December 2026

**65 points remain across ten stories and nine technical tasks.** The [planning Kanban](https://enterprisesystems-2026.atlassian.net/jira/people/712020%3Adc77a21b-ae82-4ee0-8e2f-a293c5ff804b/boards/3) tracks 95 items.

| Status | Count | Scope |
|---|---:|---|
| Done | 39 | [KAN-55 · Stock availability and inventory API tests](../05-development-readiness/KAN-55-Stock-Reads.md), [KAN-57 · Local stock batches and disposable MySQL evidence](../05-development-readiness/KAN-57-Stock-Persistence.md), [KAN-59 · Verified medication history and MySQL test results](../05-development-readiness/KAN-59-Medication-History.md), [KAN-61 medication history mappings](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-61-Medication-Persistence), [KAN-51 customer verification](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-51-Customer-Verification), [KAN-53 customer persistence](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-53-Customer-Persistence), [KAN-47 workspace authorisation](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-47-Workspace-Authorisation), [KAN-49 database grant integrity](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-49-Grant-Integrity), [KAN-43 backend sessions](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-43-Backend-Sessions), [KAN-45 session mappings](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-45-Session-Persistence), KAN-86 API foundation, KAN-89 provider test, KAN-87 database setup, KAN-1 and KAN-2 setup, KAN-15 design epic and 23 deliverables KAN-16–38 |
| In Refinement | 16 | KAN-3 team onboarding, five business epics KAN-11–14 and KAN-39, ten stories KAN-4–10 and KAN-40–42 |
| In Review | 1 | KAN-85 passed on one workstation. Second-machine verification remains open. |
| In Progress | 0 | No delivery subtask currently in progress. |
| To Do | 39 | 30 delivery subtasks, KAN-83 and eight other technical tasks |

| Sprint | Planned UK dates | Stories | Foundation | Design Done | Jira total | Remaining |
|---|---|---:|---:|---:|---:|---:|
| KAN Sprint 1 | 28 Dec 2026–10 Jan 2027 | 20 | 16 | 6 | 42 | **29** |
| KAN Sprint 2 | 11–24 Jan 2027 | 18 | 18 | 8 | 44 | **36** |
| **Total** | | **38** | **34** | **14** | **86** | **65** |

[KAN-83](https://enterprisesystems-2026.atlassian.net/browse/KAN-83) adds KAN-84–91 in Sprint 1 and KAN-92–95 in Sprint 2. KAN-86, KAN-87 and KAN-89 completed seven of the 16 Sprint 1 foundation points. The 14 design points closed before the first sprint and are excluded from velocity. All 47 subtasks remain unestimated. Jira shows Sprint 1 active from 27 December at 15:46 UTC, one day before the planned window. Sprint 2 remains planned. The team has no measured velocity.

### What closed before the sprints

- **Six points linked to Sprint 1.** KAN-16–19, KAN-21 and KAN-22 cover both BPMN models, context, architecture, the ERD, data dictionary and wireframes.
- **Eight points linked to Sprint 2.** KAN-20, KAN-23–27 and KAN-30 cover use cases, lifecycle, classes, deployment, CI/CD, components and data flow.
- **Other completed deliverables.** KAN-28–29 and KAN-31–35 cover the seven story sequences. KAN-36–38 cover access and audit design, the OpenAPI contract, database conventions and development readiness. These three tasks are unestimated outside the sprints.

The project owner waived the separate peer walkthrough for these published deliverables. Earlier draft and review notes describe the publication history. No peer sign-off, implementation, executed software tests or deployment is claimed. Recheck open lecturer decisions and agree owners, reviewers and demonstration targets before moving stories to Ready for Dev.

## Sprint 1 · Establish access and verify a request

KAN-84–91 total 16 points. KAN-86, KAN-87 and KAN-89 are complete and 9 technical points remain. Check the platform and toolchain first. KAN-89 precedes KAN-45. KAN-91 brings the four checkouts together.

| Work in recommended order | Points | Direct Jira blockers | Review result |
|---|---:|---|---|
| KAN-40 · US12 · Authentication | 3 | None | Restricted session, sign-out, expiry and minimal event storage. |
| KAN-41 · US13 · Authorisation | 5 | KAN-40 | One active context, current grants, denied store and audit failure tested with synthetic policy inputs. |
| KAN-4 · US01 · Verify customer | 3 | KAN-41 | An inactive or wrong customer cannot open a draft. |
| KAN-6 · US03 · Inspect stock | 3 | KAN-41 | Compare A and B, usable and expired quantities. |
| KAN-5 · US02 · Review history | 3 | KAN-4 | Use seeded completed and refused examples to verify filtering and clearance. |
| KAN-7 · US04 · Verify product ID | 3 | KAN-4, KAN-6 | Show pending, pass, refusal and invalidation on edit. |

After the access boundary, progress KAN-4 and KAN-6 independently. Start the screen and test examples while the API is prepared. Use the completed process, data and screen designs to prepare checks.

## Sprint 2 · Confirm, reconcile and investigate

KAN-92–95 add 18 points. Verify Azure feasibility early. Coordinate CI and fixture isolation with KAN-8. Rehearse recovery after KAN-92 and KAN-93 on the agreed target.

| Work in recommended order | Points | Direct Jira blockers | Review result |
|---|---:|---|---|
| KAN-8 · US05 · Confirm exactly once | 8 | KAN-5, KAN-7 | Atomic supply, recovery, last unit, rollback, audit integrity and AC6–8 below. |
| KAN-42 · US14 · Audit review | 3 | KAN-41 | Administrator reads a bounded event page. Audit the read itself. Test denial and revocation. |
| KAN-9 · US06 · Stock warning | 2 | KAN-8 | Warning changes immediately after a real supply and clears on fresh stock. |
| KAN-10 · US07 · Management reports | 5 | KAN-8 | Reconcile a live completion and the six independent filter cases. |

Start KAN-8 and KAN-42 independently. KAN-42 uses real sign-in and denial events from Sprint 1. It does not gate transactional audit writes. Prepare the warning boundaries and report fixture while confirmation is in progress. Require live evidence for final acceptance. Use KAN-23 to check lifecycle and recovery during implementation.

## Where each integrated check belongs

| Original criterion | Sprint 1 evidence retained | Sprint 2 acceptance owner |
|---|---|---|
| KAN-4 AC3 | Failed match clears selection and grants no draft or protected access. | KAN-8 AC6 rejects direct confirmation with no side effects. |
| KAN-5 AC4 | A completed fixture appears once and refused data is excluded. | KAN-8 AC7 proves one live history addition after confirmation and retry. |
| KAN-7 AC2–3 | Pending and refusal behaviour, retained evidence and invalidation after edits. | KAN-8 AC8 rejects direct bypass with missing, failed, unavailable or stale ID evidence. |

The Sprint 1 checks can be accepted independently on their own merits. Do not record a direct-confirmation pass until KAN-8 runs. All three transferred checks are mandatory. Keep KAN-8 open if any fails. New acceptance criteria bring the total to 39 across ten stories. US08–US11 remain optional, outside both windows.

## Capacity and handoffs for three members

| Responsibility | Sprint 1 focus | Sprint 2 focus | Independent check |
|---|---|---|---|
| Backend lead · Chamara | Identity, event writer, grants, match and inventory API | Prioritise KAN-8 transaction and recovery, then scoped report and audit queries | Review frontend requests against KAN-37 and verify denied operations. |
| Frontend lead | W1–W4, workspace switching, counter and stock screens | Receipt recovery, warnings, W5 and report results | Reproduce API failures, stale sessions and lost replies through the browser. |
| Project lead | Coordinate process and screen reviews, fixture baselines and access matrix | Reconcile audit, supply and report results, coordinate release evidence | Run independent acceptance and clean-setup walkthroughs. Record gaps and feedback. |

These are recommended responsibilities, not Jira assignees or separate point quotas. Keep one implementation item active per developer and finish reviews before pulling more. The shared backend is the constraint. Verify the lecturer's platform decision, actual availability, development setup and the [Ready checklist](../05-development-readiness/Definition-of-Ready.md) before commitment.

**Capacity response.** KAN-40 includes the initial writer and KAN-41 extends it. KAN-8 owns atomic transaction evidence. KAN-42 owns review only. Revisit estimates if setup, changed designs or a provider issue require more than the planned work. If remaining work exceeds capacity, split and reforecast explicitly. Do not remove authentication, access denials, rollback or the required reports to fit a point target. Record actual outcomes against the [Done checklist](../05-development-readiness/Definition-of-Done.md).

No production account management, repeat prescriptions, partial dispensing or new administrative configuration screens are included. The administrator scope in this forecast is preconfigured access and read-only oversight.
