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

The ten [refined stories](../01-project-management/Refined-backlog.md) use eleven Jira Blocks links. KAN-40 enables KAN-41. Scoped customer and stock work then run in parallel. KAN-8 is the integration point for three preserved checks.

| Original criterion | Sprint 1 result | Sprint 2 result |
|---|---|---|
| KAN-4 AC3 | Mismatch clears selection and prevents a draft. | KAN-8 AC6 rejects direct confirmation with no effects. |
| KAN-5 AC4 | Seeded records show completed lines once and exclude refusals. | KAN-8 AC7 proves exactly one live addition after retry. |
| KAN-7 AC2–3 | Refusal and edit invalidation are enforced. | KAN-8 AC8 rejects bypass with missing, failed or stale evidence. |

Judge Sprint 1 against the revised criteria only. All three integrated checks remain mandatory for KAN-8. KAN-42 reviews existing security events independently of supply. The writer belongs to KAN-40, with enforcement in KAN-41 and transaction-specific checks in KAN-8.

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

**Worked example.** KAN-5 needs KAN-4 and seeded same-name, completed and refused examples. Confirm the team can demonstrate isolation and filtering. Preserve the live retry check under KAN-8 AC7.
