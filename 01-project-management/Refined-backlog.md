# KAN-39 · Refined two-sprint backlog

[Sprint 1 · Delivery subtasks and review evidence](Sprint-1-subtasks.md) · [Sprint 2 · Delivery subtasks and review evidence](Sprint-2-subtasks.md)

[Live Jira backlog](https://enterprisesystems-2026.atlassian.net/jira/software/projects/KAN/boards/2/backlog) · [Staff access and audit epic](https://enterprisesystems-2026.atlassian.net/browse/KAN-39) · [Requirements and acceptance criteria](../02-system-analysis/Business-Requirements-and-User-Stories.md)

**Decision for planning.** Keep the two existing fortnightly windows. Start with staff access and a verified counter journey. In the second sprint, reconcile actual confirmations, reports, warnings and protected audit reads. Both windows are forecasts. No sprint has started and the team has no measured velocity.

| Window | Story points | Core review | Stretch review | Core total | Forecast including stretch |
|---|---:|---:|---:|---:|---:|
| 28 Dec 2026–10 Jan 2027 | 20 | 4 | 2 | 24 | 26 |
| 11–24 Jan 2027 | 18 | 2 | 6 | 20 | 26 |
| Total | 38 | 6 | 8 | 44 | 52 |

The earlier 46-point estimate covered 24 story points and 22 design points. Add 11 for the three staff stories and 3 for expanded confirmation testing. Reduce design estimates by 8 because drafts now exist. This leaves 14 points for review and corrections. No points are earned by re-estimating. The seven sequence subtasks remain inside their parent estimates. KAN-36–38 stay unestimated outside the sprints.

## Sprint 1 · Establish access and verify a request

| Work in recommended order | Points | Direct Jira blockers | Review result |
|---|---:|---|---|
| KAN-40 · US12 · Authentication | 3 | None | Restricted session, sign-out, expiry and minimal event storage. |
| KAN-41 · US13 · Authorisation | 5 | KAN-40 | One active context, current grants, denied store and audit failure tested with synthetic policy inputs. |
| KAN-4 · US01 · Verify customer | 3 | KAN-41 | An inactive or wrong customer cannot open a draft. |
| KAN-6 · US03 · Inspect stock | 3 | KAN-41 | Compare A and B, usable and expired quantities. |
| KAN-5 · US02 · Review history | 3 | KAN-4 | Use seeded completed and refused examples to verify filtering and clearance. |
| KAN-7 · US04 · Verify product ID | 3 | KAN-4, KAN-6 | Show pending, pass, refusal and invalidation on edit. |

After the access boundary, progress KAN-4 and KAN-6 independently. Start the screen and test examples while the API is prepared. Keep KAN-16, KAN-18, KAN-21 and KAN-22 as core peer reviews. KAN-17 and KAN-19 are stretch reviews. Each is one point.

## Sprint 2 · Confirm, reconcile and investigate

| Work in recommended order | Points | Direct Jira blockers | Review result |
|---|---:|---|---|
| KAN-8 · US05 · Confirm exactly once | 8 | KAN-5, KAN-7 | Atomic supply, recovery, last unit, rollback, audit integrity and AC6–8 below. |
| KAN-42 · US14 · Audit review | 3 | KAN-41 | Administrator reads a bounded event page. Audit the read itself. Test denial and revocation. |
| KAN-9 · US06 · Stock warning | 2 | KAN-8 | Warning changes immediately after a real supply and clears on fresh stock. |
| KAN-10 · US07 · Management reports | 5 | KAN-8 | Reconcile a live completion and the six independent filter cases. |

Start KAN-8 and KAN-42 independently. KAN-42 uses real sign-in and denial events from Sprint 1. It does not gate transactional audit writes. Prepare the warning boundaries and report fixture while confirmation is in progress. Require live evidence for final acceptance. Review KAN-23 as a two-point core task covering lifecycle and recovery. KAN-20, KAN-24–27 and KAN-30 are one-point stretch reviews.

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

**Capacity response.** KAN-40 includes the initial writer and KAN-41 extends it. KAN-8 owns atomic transaction evidence. KAN-42 owns review only. Revisit estimates if setup, changed designs or a provider issue require more than the planned work. Defer stretch reviews first, preserving required course evidence. If the core still exceeds capacity, split and reforecast explicitly. Do not remove authentication, access denials, rollback or the required reports to fit a point target. Record actual outcomes against the [Done checklist](../05-development-readiness/Definition-of-Done.md).

No production account management, repeat prescriptions, partial dispensing or new administrative configuration screens are included. The administrator scope in this forecast is preconfigured access and read-only oversight.
