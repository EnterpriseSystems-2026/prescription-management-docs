# Definition of Ready

[KAN-38 handover](README.md) · [Board and forecast](../01-project-management/Scrum-and-release-plan.md) · [Definition of Done](Definition-of-Done.md)

**Team agreement proposed for refinement.** Ready for Dev means the team can explain, estimate and verify this specific item. It does not select a sprint, change a Jira status or authorise implementation. Use this checklist during refinement and revisit it when scope changes.

## Story checklist

- [ ] Jira key, parent, user, need and business value are clear. Identify the R-number, story reference and intended exclusions.
- [ ] Each acceptance criterion has an observable expected result. Include a successful path, failure behaviour and relevant access denial. The team agrees what will be demonstrated.
- [ ] The role, store, data fields, preconditions and end state are named. A wireframe or sequence identifies the path where useful.
- [ ] Frontend and backend agree on the [operation, examples and error responses](../03-system-design/contracts/README.md). Record which inputs the server must check. Mark unrelated layers as inapplicable with a reason.
- [ ] The [fixture](Synthetic-test-data.md), clock, expected totals, isolation and reset method are known. Select applicable N01–N06 checks and an evidence location.
- [ ] Identify prerequisites across repositories and stories. Each dependency has an owner, expected availability and fallback. A simulated response cannot substitute for an integrated acceptance test.
- [ ] Resolve any missing lecturer or team decision that would change this item's acceptance. Keep unrelated questions in the risk log. Record the owner and next review date for any blocker.
- [ ] The team estimates remaining work including integration, QA and review. Agree an owner, independent reviewer and demonstration target. Split work that cannot be completed within the proposed increment.

**Decision.** The project lead records the team outcome and evidence link. A missing essential answer leaves the item In Refinement. Flag a blocker and name the next action. A satisfied checklist supports Ready for Dev. Sprint selection belongs to planning. An item with a changed requirement returns to refinement.

## Cross-sprint dependencies

The [current plan](../01-project-management/Scrum-and-release-plan.md#acceptance-dependencies) forecasts two 23-point sprints. Those totals are estimates. KAN-36, KAN-37 and KAN-38 are design tasks without sprint allocations. Their existence does not deliver authentication, the API or a working fixture loader.

| Candidate | Earlier work that can be demonstrated | Evidence still dependent on KAN-8 |
|---|---|---|
| KAN-4 AC3 | Reject inactive or mismatched customers and clear old results. | Direct confirmation must leave stock, history and completion untouched. |
| KAN-5 AC4 | Render earlier medicines and a fictional completed line. | A real confirmation adds one line and replay adds none. Refusal adds nothing. |
| KAN-7 AC2–3 | Demonstrate pending, pass, refusal and stale evidence after edits. | Direct confirmation must reject missing or stale verification. |

**Planning recommendation.** First consider bringing the smallest integrated confirmation path forward. If it cannot fit, agree a split before commitment, retain original AC references in linked follow-up work and re-estimate both parts. Otherwise leave the unsplit item open until its dependencies pass. No split, points or schedule change is made by this guide.

## Design and documentation items

For a document, identify the audience, question, source materials, expected artefacts, review scenario, reviewer and publication location. For a diagram include source format and preview. For a dataset include input assumptions, expected results and exclusions. Product deployment steps do not apply to a documentation-only change.

## Jira refinement note

| Field | Record during refinement |
|---|---|
| Scope and criteria | Key, parent, AC numbers, user outcome and exclusions |
| Demonstration | Actor, grant, fixture profile, expected result and negative case |
| Dependencies | Key, owner, availability, blocker and next check |
| Delivery | Repositories, estimate, owner, reviewer and target |
| Decision | Ready or needs refinement, date, participants and reason |

**Worked example, not a status change.** KAN-5 has a clear same-name case and a measurable history result. If the team cannot deliver KAN-8 or agree a split, the complete story should stay in refinement for that sprint. The earlier screen work may be reviewed independently.
