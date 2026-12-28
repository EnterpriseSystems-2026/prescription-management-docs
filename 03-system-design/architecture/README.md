# KAN-19 · High-level system architecture

[KAN-37 walkthrough](../contracts/README.md) · [OpenAPI 3.1](../contracts/openapi.yaml) · [Database conventions](../contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](../access/README.md)

Next.js calls the .NET 10 API. A staff identity may have an organisation grant separate from store assignments. Check the active scope for each action. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Proposed design for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-19) · [Editable draw.io file](KAN-19-System-Architecture.drawio) · [Full-size PNG](KAN-19-System-Architecture.png)

![Staff use a web application. The API checks store access and business rules. Only the API connects to MySQL.](KAN-19-System-Architecture.png)

## From a counter request to a recorded supply

Suppose Store A has ten usable units of M101. A staff member verifies customer C001, records the required ID result and confirms one unit. The web application displays the result. **The API decides whether the supply can proceed.** It must recheck the request because another staff member could have sold the last unit since lookup.

The API saves the completion, batch movement and stock change in one database transaction. After success, the counter sees a reference and a warning that nine units remain. Store B stays at 24. If the reply is lost, staff check the same request reference before handing over the medicine. A second deduction would make the report disagree with the shelf count.

This design addresses the separate entries in [KAN-18](../as-is/README.md). It cannot guarantee physical handover. The [KAN-16 review](../to-be/README.md#kan-16-walkthrough) records the open correction decision.

## Interfaces and trust boundaries

The diagram assumes a server-side web application. Customers deal with staff as shown in [KAN-17](../system-context/README.md). The browser has no database connection.

| Crossing | Information exchanged | Receiver responsibility |
| --- | --- | --- |
| Staff browser ↔ web app | HTTPS forms, selections, prompts and results | Check the staff session, clear stale details after failure and show only the data needed for the task. |
| Web app ↔ API | JSON over HTTPS with staff identity evidence, store, request reference and relevant fields | Verify the staff identity, role and store independently. Recheck changed details. Return a specific refusal, completion or authorised result. KAN-36 proposes API-managed opaque sessions with current grant checks. |
| API ↔ MySQL | EF Core queries and transactional writes over TLS | Restrict application access to the API identity. Keep schema migration privileges separate from routine access. Reject duplicate completion references and roll back an incomplete write. |

## Walkthrough checks

| Story | Evidence to collect when implemented |
| --- | --- |
| [KAN-4](https://enterprisesystems-2026.atlassian.net/browse/KAN-4) · Verify a customer | Search for C001, then an unknown ID. The screen clears C001. A direct attempt to complete the unmatched request must fail without changing stock or history. |
| [KAN-8](https://enterprisesystems-2026.atlassian.net/browse/KAN-8) · Confirm once | Repeat the same reference after a lost reply. Compare one completion, one movement and the two store balances. Separately race two different requests for one remaining unit. Only one may succeed. |
| [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10) · Investigate supplies | A manager restricted to A filters completed supplies by date, customer and medicine. Compare IDs and totals with the fixture. A request for B must disclose neither rows nor counts. |

## Why keep a separate API?

A single server-rendered application with an internal business layer would need one deployment and fewer network calls. It could enforce the same transaction rules and would reduce setup for a three-person team. A separate API lets the frontend and backend leads agree on one request and response format and exercise refusal cases without the UI. It also adds a network failure point and requires coordinated releases and identity handling.

**Provisional choice** — Keep one web app and one API with a single database. Revisit the single-application option if coursework restrictions or hosting limits make two services impractical. Playwright exercises the browser during testing. It has no role in a live supply.

## KAN-19 review

### Responsibility at failure boundaries

| Interaction | Inputs and authority | Observable result |
| --- | --- | --- |
| Customer lookup | Staff session, permitted store, customer ID, name and DOB | Require supplied name and DOB before releasing the profile. Clear any previous selection on failure. Deny an inventory-only identity even if it supplies a valid ID. |
| Confirm and recover | Confirmation requires request ID and expected revision. Recovery needs the request ID. Both require a verified staff identity. | Reject stale changes. Recheck store access before returning a receipt. An unknown outcome permits a status lookup only. A recorded receipt retains its original quantities. |
| Inventory and reports | Store scope, product or report filters, local business dates | Check current assignments before retrieving rows or counts. Reject an unauthorised store selection. Return an empty set only for a valid completed query. |

**Trade-off.** Reading a status by request ID adds a round trip after a timeout but avoids asking staff to guess whether the transaction committed. A receipt establishes the system outcome only. A second physical handover cannot be prevented by a database key. Escalate with the receipt reference pending an agreed correction process.

The six directed connections pair a request and response at each of three boundaries. Neither the browser nor the web app connects directly to MySQL. Retain the separate API as the proposed place to enforce the following checks in [KAN-21](../erd/README.md).

| Walkthrough | Data decision | Remaining risk |
| --- | --- | --- |
| KAN-4 · A second lookup fails | Clear the previous customer. An unknown identifier cannot open a request. A valid customer key alone does not prove a match. | Agree which staff may see a customer across stores. |
| KAN-8 · Two confirmations arrive | A unique request key prevents a second completion for the same request. Recheck batches and commit all movements with the receipt. | Two distinct requests still need concurrency control. A later physical return needs a correction policy. |
| KAN-10 · A manager requests another store | Derive the store from the original staff assignment. Check the manager's current permissions before retrieving rows or counts. | Confirm role scope and historical access after reassignment. |

This desk review checks responsibility and data flow. The identity mechanism, transaction behaviour and hosting assumptions still require verification.

## Basis and decisions still needed

- **Course material.** Assignment.docx images 7–8 describe customer checks, inventory, reports and alerts. Images 12–13 and 18 record older technology constraints. The Bizagi lecture examples in images 3 and 12–13 guide the process boundaries in KAN-16. The component split is a project proposal. See the [assignment guide and source register](../../01-project-management/COMP70047-Assignment-Guide.md).
- **Lecturer confirmation.** Check whether the older PHP/HTML, MySQL 9.2 and Abyss localhost requirements still apply. Confirm permission for ASP.NET Core on .NET 10, EF Core 10 Code First, MySQL 8.4 and Azure hosting before implementation.
- **Team decision.** Use Next.js provisionally and test identity and scope at the API. Validate the provider against the chosen database version. See [requirements and business rules](../../02-system-analysis/Business-Requirements-and-User-Stories.md).
- **Hosting check.** The diagram proposes two Azure App Service apps and Azure Database for MySQL Flexible Server. Verify student subscription quota, region, runtime compatibility and cost before provisioning. Retain a local demonstration plan. See the [pre-design review](../../02-system-analysis/Pre-Design-Review.md).

The walkthroughs are planned checks. Record peer feedback and decisions on KAN-19 before acceptance. To edit, download the raw draw.io file, open it from your device in draw.io and export the PNG alongside it.

## KAN-4 · Customer verification boundary

The browser submits ID, name and date of birth together. Only the API can establish authority. No profile lookup precedes the match. An authenticated Counter assignment and valid proof are required before changing a slot.

1. Lock the session and commit the next generation with its binding cleared. Count attempts in an atomic in-memory rolling window per staff ID shared by both match routes. A throttled attempt leaves the slot empty and performs no customer lookup. Return the remaining whole seconds rounded up. Do not queue, lock the account or extend the window for rejected requests. The single-process limit resets on restart. Multiple instances would require shared enforcement.
2. For an admitted attempt apply exact ID and birth date plus normalised full name. Recheck session, assignment, context, generation, active registration and identity version before committing. A new match writes draft, pass, binding and audit atomically. A recheck binds the current revision of the same request. A late result cannot create a draft or overwrite a newer binding.
3. Validate the binding again before profile, history and protected processing. Clear it on customer change, failed match, switch, revocation, logout, expiry or terminal outcome. Check version equality even before cleanup. Keep the generation and evidence. Session expiry governs the maximum lifetime. Receipt recovery remains separately authorised.

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification)
