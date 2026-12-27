# Development readiness · KAN-38

**Azure provisioning blocked** · [KAN-87 review, cost estimate and next checks](KAN-87-Azure-Review.md) · Student credit exhausted. Regional quota and connectivity remain unverified.

[KAN-85 · Independent tools and Azure-only MySQL plan](KAN-85-Setup.md)

[KAN-83 · Environment audit, task estimates and three-person plan](Foundation-audit.md)

**27 December 2026** · [Jira status and sprint forecast](../01-project-management/Refined-backlog.md) · 26 Done, 16 In Refinement, 1 In Review and 52 To Do. Sprint 1 is active and Sprint 2 is planned. Each sprint has 36 points remaining.

[Planning task](https://enterprisesystems-2026.atlassian.net/browse/KAN-38) · [Wiki handover](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Development-readiness) · [Scrum and release plan](../01-project-management/Scrum-and-release-plan.md)

**Review draft.** Use these five documents to prepare the first increment. The proposed environment has not been provisioned. Data examples are fictional. No application, migration or sprint starts from this plan.

| When | Team action | Evidence to retain |
|---|---|---|
| Before selecting work | Apply the [Definition of Ready](Definition-of-Ready.md) to each candidate. | Story, reviewer, unresolved dependency and planning decision. |
| Before implementation | Walk through the [environment plan](Environment-plan.md) and confirm the assessed platform. | Approved versions, owners and an agreed demonstration target. |
| While reviewing a change | Apply the [coding standards](Coding-standards.md) to the affected layers. | Jira-linked PRs, checks and review findings. |
| Before testing | Choose one [synthetic data profile](Synthetic-test-data.md). | Fixture revision, clock, actor, scope and opening state. |
| Before claiming credit | Apply the [Definition of Done](Definition-of-Done.md) to the evidence. | Actual results, remaining gaps and delivery or document acceptance. |

## First team walkthrough

Use KAN-5 as the practice item. Ask the frontend lead to explain how C001 differs from the other Alex Example. Ask the backend lead how a refused request stays out of history. The project lead checks KAN-5 AC4 against the fixture. Track the live addition and retry separately under KAN-8 AC7 in the [refined backlog](../01-project-management/Refined-backlog.md).

**Still open.** The project lead checks the current brief, assessment target, registration and stock maintenance scope. The developers review the expiry-day policy, session settings, audit retention and interrupted handover. Re-estimate implementation separately from the design tasks. Preserve individual reflection and peer assessment privately.
