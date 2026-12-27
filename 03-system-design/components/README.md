# KAN-27 · UML component diagram

[KAN-37 walkthrough](../contracts/README.md) · [OpenAPI 3.1](../contracts/openapi.yaml) · [Database conventions](../contracts/Database-conventions.md)

The three contracts show the story paths. Keep administrator operations behind a separate organisation policy. Only limited reporting and inventory reads can be reused with that grant. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-27) · [Editable two-page draw.io file](KAN-27-Components.drawio) · [KAN-8 confirmation](../sequences/confirmation/README.md)

**After a lost reply, which interface can retrieve a receipt without allowing another stock deduction?** [KAN-19](../architecture/README.md) assigns all database access to the API. It leaves the internal permissions of the recovery operation open. The proposed answer is a receipt reader that exposes only request status and the existing receipt. Only the confirmation operation can ask the persistence component to commit a supply.

Both pages show logical components. They fit the existing [web app, API and MySQL deployment](../deployment/README.md) without adding Azure resources. The interface names describe responsibilities for discussion. They are not implemented types or endpoint specifications.

## 01 · Staff workspaces and API contracts

![Three web workspaces require distinct counter, stock and reporting interfaces. Components in one API provide each interface.](KAN-27-Components-Contracts.png)

Read the dashed open arrow from a consumer to what it uses. A dashed hollow triangle points from the implementing component to the interface it provides. Both arrows can point towards the same interface. The [sequence diagrams](../Design-plan.md#sequence-review-across-the-seven-stories) show runtime order and replies.

| Required interface | Provider and scope | Boundary check |
| --- | --- | --- |
| ICounter | Counter operations handles [customer lookup and history](../sequences/customer/README.md), [product ID decisions](../sequences/verification/README.md), confirmation and receipt recovery. | A failed match clears the last identity. A revised line cannot reuse a prior ID pass. Recheck access before returning history or a receipt. |
| IAvailability | Stock enquiry reads all batches for the selected store and medicine. It uses the same StockPolicy as confirmation to calculate usable quantities and [warnings](../sequences/low-stock/README.md). | [Store A](../sequences/availability/README.md) has 15 physical and ten usable units. Excluding expired rows before calculating the physical total would lose five units. This interface cannot reserve or deduct stock. |
| IReporting | Reporting filters completed lines by authorised stores, dates and identifiers. It returns [report rows and totals](../sequences/reporting/README.md). | Restrict scope before counting. An A-only manager receives neither B totals nor clinical history. |

The API derives staff identity from validated session evidence and checks the current assignment, role and store for each operation. Hiding a workspace alone cannot enforce access. The authentication mechanism remains open.

## 02 · Confirmation and recovery inside the API

![SupplyConfirmation uses StockPolicy and a transactional store. Recovery delegates to a receipt lookup with a read-only interface. One EF Core component implements both contracts.](KAN-27-Components-Persistence.png)

This page expands Counter operations. The two public responsibilities in [KAN-24](../domain/README.md) remain together. Their data access differs.

- **Confirm.** SupplyConfirmation checks access, then uses IConfirmationStore to lock the request and resolve any existing receipt. For a new supply, check Ready, revision and evidence. Apply StockPolicy to current locked stock. Save the completion, request state, movement and balances in one transaction. StockPolicy decides the allocation without writing data.
- **Recover.** SupplyConfirmation delegates to Receipt lookup. IReceiptReader accepts the authorised scope and original request reference. It can return a committed receipt or current status. An unresolved outcome keeps the [recovery screen](../lifecycle/README.md) blocked. An absent reply never proves rollback or handover.
- **Persist.** One EF Core component implements both interfaces against the same MySQL records. This avoids two competing copies of receipt data. The split limits what the lookup component can request. It does not itself create database permissions or replace authorisation. A future integration test must verify that recovery issues no writes.

### KAN-8 desk review

| Criterion | What the component boundary must preserve |
| --- | --- |
| AC1 · Confirm one M101 | R101 commits P101 once. A falls from ten to nine usable units, the warning appears and B stays at 24. |
| AC2 · Invalid line or shortage | Reject unknown products, invalid units and insufficient stock without partial movements. |
| AC3 · Lost response | Recover R101 through the reader. A duplicate confirmation arriving through the write path must also return P101 after authorisation, without a second deduction. |
| AC4 · Final unit | R201 and R202 have different references. Both must check the same locked batch. Only the winner commits. A unique completion per request alone would be insufficient. |
| AC5 · Failed completion write | Roll back the entire transaction. No deduction, movement, receipt or new history survives. |

## KAN-27 review against the data flows

The [KAN-30 walkthrough](../data-flow/README.md) confirms the proposed dependency direction. Counter operations can read permitted customer history. Reporting can obtain the customer ID from completed supply records without reading the clinical profile. Stock enquiry needs no customer identifier. The receipt reader has no operation to change the request or stock.

Retain the separate read and write interfaces. A shared persistence component still needs explicit access checks and field selection for each operation. The diagram alone cannot demonstrate enforcement. Cross-store history access and runtime verification remain open.

## Evidence and open decisions

The [assignment guide](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) maps the working case in Assignment.docx images 7–8 to R01–R06. The Bizagi lecture material informs the handoffs and business decisions in [KAN-16](../to-be/README.md). This additional UML view is a team proposal to clarify interface ownership. The components remain part of the existing web and API releases in [KAN-26](../pipeline/README.md).

Ask a teammate to trace R101 recovery after a timeout, then repeat with store access revoked. They should identify where the second read stops and why neither attempt can create a supply. Confirm provider transaction behaviour and the identity design before implementation. Record actual review feedback and the resulting decision on KAN-27. Peer review and runtime checks remain pending.

Open the raw file in draw.io and export Contracts and Persistence to the matching PNG files after changes.
