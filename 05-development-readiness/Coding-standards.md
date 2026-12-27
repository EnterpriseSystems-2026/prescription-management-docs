# Coding and review standards

[KAN-38 handover](README.md) · [Organisation contribution rules](https://github.com/EnterpriseSystems-2026/.github/blob/main/CONTRIBUTING.md) · [Contract](../03-system-design/contracts/openapi.yaml) · [Testing strategy](../04-testing/Testing-Strategy.md)

These are proposed working agreements for future changes. The checklists describe expected behaviour and reviewer evidence. They do not imply a configured build, enforced branch rule or passing test.

## Change discipline

- Branch from current dev with feature/KAN-number-short-description. For example, use `feature/KAN-8-confirm-prescription`. Reuse the story key across affected repositories. Keep unrelated formatting, tool upgrades and behaviour changes separate.
- Include the Jira key in commits and PR titles. Link the requirement, AC numbers, affected contracts, matching component PRs, risks and actual checks. Explain any omitted check. Preserve existing work and review the complete diff before staging.
- Review a feature PR against dev, squash it with the Jira key and repeat integration checks on dev. Promote dev to main by merge commit. Verify ancestry and equal trees. Capture the exact revisions tested across repositories. Deployment is separate.
- Prefer an existing module boundary and a small change. Name business concepts consistently across design, API, domain and tests. Document why an invariant or trade-off exists. Avoid copying implementation details into comments.

## Layer checklist

| Area | Working agreement | What the reviewer checks |
|---|---|---|
| C# and .NET | PascalCase for types, methods and properties. camelCase for locals and parameters. Use nullable reference checking, async I/O, Async suffix for task-returning methods and propagated cancellation where safe. | No blocking waits or unobserved tasks. A client disconnect during confirmation leads to reconciliation before another attempt. |
| API boundary | Keep transport models separate from persistence entities. Validate body, route and filters. Reject unknown write fields. Use the documented problem codes, correlation ID and no-store responses. | The controller delegates policy and transaction decisions. Never expose internal exceptions, stored match answers or raw entities. |
| Domain | Centralise stock eligibility, below-ten rule, grant checks and legal state transitions. Inject a clock. Keep one transaction owner for confirmation. | A direct API call cannot skip verification. A warning at nine does not itself block an eligible sale. |
| EF Core and MySQL | Follow the [database conventions](../03-system-design/contracts/Database-conventions.md). Use parameterised operations, explicit mappings, bounded reads and stable ordering. | One migration history and snapshot. Review generated changes, test empty install and upgrade, and cover lock ordering, rollback and retries on isolated MySQL. |
| Next.js and TypeScript | Use strict typing, named domain types and explicit nullable states. PascalCase for components, camelCase for functions and state. Keep server configuration and data access out of client components. | No unchecked API casts or duplicated permission authority. Discard stale responses when the selected customer, store or context version changes. |
| Interface | Use labelled controls, keyboard operation, visible focus and messages that do not depend on colour. Separate loading, unknown, reviewed empty, denied, unavailable and success. | Confirm a failed match clears earlier details. A timeout shows status recovery without automatic resubmission. Announce warnings and errors. |
| Authentication and audit | Derive staff identity from the current session. Recheck role, store, target and context version per operation. Protect mutations and retain minimal audit evidence. | Test all four roles, disabled accounts, expired grants, stale tabs and anonymous denial. No credentials, ID images or health details in logs. |
| Tests | Name tests by behaviour, condition and expected outcome. Use explicit setup, action and assertions. Reset independent profiles between cases. | Check both returned values and persistent effects. Keep production data, arbitrary sleeps and order-dependent tests out of the suite. |

## Contract evolution

Use the [KAN-37 walkthrough](../03-system-design/contracts/README.md) before changing an endpoint. Preserve JSON lower camelCase, opaque string IDs, whole-unit quantities, calendar dates and UTC instants. Document compatibility and provide request, success and refusal examples together. Review new required fields, removed values, renamed operations, changed authorisation and altered retry semantics with both leads before merging. Update the contract and tests together. Plan a new major path for breaking changes after adoption.

## Checks by change type

| Change | Minimum relevant checks after tooling exists |
|---|---|
| Documentation or diagrams | Resolve links and anchors, compare source and preview, inspect diagram labels, confirm matching Jira criteria. No deployment claim. |
| Contract or fixture | Validate OpenAPI and schema examples. Check negative inputs, identifiers, dates, reference totals and cross-repository compatibility. |
| API or database | Restore pinned dependencies, build, run formatting and analysis, xUnit policy tests, API denial paths and disposable MySQL integration checks. Verify schema and recovery when changed. |
| Web | Clean dependency install from lockfile, type checks, lint, build, component states and accessible keyboard walkthrough. |
| End-to-end | Use Playwright role and label locators with retrying assertions. Start with Chromium. Isolate workers, redact traces and verify denial and recovery as well as success. |
| Release | Reconcile package revisions, review migration order and fallback, rehearse the integrated journey and record actual target smoke results. |

Use commands verified in each repository rather than assuming a tool already exists. Treat an unavailable check as outstanding. Capture the exact invocation, version and result when it becomes runnable.

## Worked review · KAN-8 AC3

A screenshot of P101 alone cannot show whether retrying deducted stock twice. Ask for the original R101 revision, balance and movement count, then suppress the reply. Recover by the same request, repeat the authorised confirmation and compare receipt, movement and history counts. After a second independent sale, P101 must still show nine while current availability shows eight. Reject a change that reconstructs P101 from live stock.

**PR evidence prompt** — Which AC changed? Which revisions ran together? What was expected and observed? Which denial or rollback was exercised? What remains unverified? Who checked the result and where is the sanitised evidence?
