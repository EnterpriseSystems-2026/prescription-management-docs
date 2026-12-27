# Definition of Done

[KAN-38 handover](README.md) · [Definition of Ready](Definition-of-Ready.md) · [Evidence record](../04-testing/Testing-Strategy.md#evidence-record)

**Proposed team standard.** Mark boxes only against observed evidence for a named revision. A merged PR, generated diagram, planned test or elapsed sprint is insufficient by itself. Use the applicable delivery path below. The project lead records the outcome with the team. Do not claim partial story points.

## Shared completion checks

- [ ] Identify the Jira key, actual scope, approvals that apply and all acceptance criteria. Link each criterion to a result, revision and supporting evidence.
- [ ] A teammate reviewed the work and recorded feedback. Resolve material findings or return the item for correction. Explain any inapplicable check.
- [ ] Use Jira-keyed branches and linked PRs in every affected repository. Verify feature → dev integration and dev → main promotion for the published revision. Record the tested revision set.
- [ ] Update affected requirements, diagrams, contracts, fixture definitions and wiki references. Check that links resolve and examples agree. Exclude passwords, real customer data, sensitive traces and private assessment records.
- [ ] Capture the demonstration or walkthrough, remaining limitations and any follow-up issues. A follow-up cannot silently remove an unmet acceptance criterion.

## Path A · Working software

- [ ] Restore dependencies from the recorded baseline, build and run the applicable [review checks](Coding-standards.md#checks-by-change-type). Explain failures and rerun affected checks after fixes.
- [ ] Exercise actual integration across the changed layers. Use the documented profile and independent QA. Confirm success, refusal, direct API denial, stale context and recovery where relevant. Mocks may support earlier review only.
- [ ] Check relevant N01–N06 outcomes. For supply, reconcile stock, movement totals, receipt, audit and history. For reports, enforce scope before totals. For UI, check keyboard focus, clear errors and non-colour warnings.
- [ ] Review migrations, upgrade, rollback or restore path and target configuration where affected. Match the API, web, database and test revisions. Rehearse recovery before release.
- [ ] Record release target, version, time, responsible person and actual post-release smoke result. Hold release for any failed critical criterion. If Azure is unavailable, agree an assessed fallback explicitly and record it accurately.

## Path B · Design, documentation and test specifications

**27 December 2026 exception.** The project owner waived the separate peer review and walkthrough for the published KAN-15 design package, KAN-16–38. The [closure record](../01-project-management/Refined-backlog.md) covers documents and design evidence only. Keep the checks below for future changes.

- [ ] Compare against the current source materials and Jira scope. Mark assumptions, unresolved decisions and historical examples clearly.
- [ ] Inspect editable sources and previews where relevant. Validate contract examples, data relationships or report arithmetic when affected. Verify that the published wiki and repository point to the same decision.
- [ ] A second person follows the walkthrough, records what happened and confirms the deliverable is usable. A planning document needs no live software deployment. Its acceptance cannot close related implementation stories.

For KAN-38, a peer should find the environment order, explain S005 scope, reproduce the A and B opening totals and six report results, and classify KAN-5 AC4 correctly. This example remains available for later use. No peer pass was recorded.

## Jira evidence and outcomes

| Board position | Evidence or action |
|---|---|
| In Review | Author checks and reviewable revision are linked. Ask a teammate to inspect the change. |
| In QA | Independent reviewer records expected and actual outcomes for each applicable criterion. |
| Ready for Deployment | Applicable software checks passed. Release and recovery are prepared. Work is still unfinished. |
| In Production | Use only for an actual agreed production release with a successful post-release check. A local demo never establishes production deployment. |
| Done | Reviewed non-deployment work meets Path B. Do not use this status to bypass a required software release. |

If a local demonstration is the only permitted assessment target, document the agreed acceptance and board treatment before closing software. Never claim an Azure release. Return failed review or QA to In Progress, displayed as In Development, with reproduction steps. Flag blocked work in place. Reopen affected work after rollback and recheck it. Carry unfinished criteria into refinement without awarding completion credit.

## Copy into the Jira evidence record

| Field | Record after execution |
|---|---|
| Story and AC | Key, criterion, requirement, scope and date |
| Baseline | PRs, revisions, migration ID, fixture version, clock and environment |
| Scenario | Role, store, starting state, action and expected result |
| Observation | Actual result, pass or fail, evidence link and reviewer |
| Delivery | Target, smoke result or documentation publication and peer acceptance |
| Follow-up | Remaining issue, owner, date and closure decision |

Keep individual reflections and contribution evidence private. In the sprint review, distinguish work demonstrated from work accepted. Use specific feedback to choose a retrospective action.
