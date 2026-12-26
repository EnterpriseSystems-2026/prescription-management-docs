# KAN-30 · Customer, supply and reporting data flows

The two pages show operational flows. Administrator changes carry staff ID, scope and effective dates to the identity and assignment records. Audit the result without copying clinical data. Only verified Counter Staff receive a profile. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Jira task](https://enterprisesystems-2026.atlassian.net/browse/KAN-30) · [Editable draw.io file](KAN-30-Data-Flow.drawio) · [KAN-5](https://enterprisesystems-2026.atlassian.net/browse/KAN-5) · [KAN-10](https://enterprisesystems-2026.atlassian.net/browse/KAN-10)

**How can a manager reconcile C001’s supply without reading C001’s clinical record?** The manager report takes the customer ID from the supply record. It has no input from the customer history store. Inventory staff need neither record.

The two sheets form one logical data flow diagram (DFD) inside the [KAN-17 system boundary](../system-context/README.md). KAN-17 identifies participants. This view traces which stored fields each process may read or change. The dashed outline encloses the web app, API and storage. Staff work through the interface. The customer speaks to staff outside the software boundary. Each arrow names data moving towards its recipient. Repeated IDs denote one role or store. Use the [sequence diagrams](../Design-plan.md#sequence-review-across-the-seven-stories) for timing and alternatives.

## 01 · Counter and customer record

![Processes 1.0 and 2.0 check store access, read the selected profile, record verification and commit successful supply with stock movements.](KAN-30-Data-Flow-Counter.png)

### Follow one date of birth

1. Counter staff at A enter C001. The customer provides their name and birth date verbally. The proposed interface records the match decision. It does not make a second copy of the spoken date.
2. Process 1.0 checks the staff member’s current role and store in D1. With permission, it reads the existing birth date, 15 January 2000, from C001 in D2. A shared name cannot substitute for the customer ID.
3. [Screen 02](../wireframes/KAN-22-HCI-Customer.png) shows the authorised counter user the name, address, birth date and age. On 14 January 2027 the derived age is 26. On 15 January it is 27. A mismatch clears the selection. Denial returns no profile or history.
4. Only a matched customer ID, store and check result pass to process 2.0. The product flag in D4 determines whether staff must compare evidence. Record the decision, request, revision, staff assignment, type and time in D3. Exclude the ID image and document number.
5. Neither the manager report nor the inventory view receives the birth date. A manager’s access to a supply line still reveals a customer–medicine association, so the report requires its own permission check.

### KAN-5 review cases

| US02 criterion | Expected result |
| --- | --- |
| AC1 · Same-name customers | C001 shows only Alex Example’s details, earlier M102 and M103, allergy Example A and condition Example B. Drop late responses for a previous selection. |
| AC2 · Age | Derive completed years from D2 and the business date as shown above. |
| AC3 · Missing history | With no entries, distinguish “Unknown” from “None reported at last review” using the relevant review date. A failed read proves neither. |
| AC4 · New supply | Process 1.0 combines D2 prior records with permitted completed lines from D3. P101 contributes one M101 line even after a retry. Refusal contributes none. |

Process 2.0 groups several operations. Only a successful confirmation commits the receipt, movement and balance changes together. A refusal can store the verification outcome without a deduction. An authorised [receipt recovery](../components/README.md) reads the existing result without writing to D3 or D4.

## 02 · Manager and inventory outputs

![Processes 3.0 and 4.0 restrict data by store. Only reporting receives permitted customer IDs. Neither process reads clinical records.](KAN-30-Data-Flow-Reporting.png)

| Role | Authorised output | Excluded from this view |
| --- | --- | --- |
| Counter staff | Selected customer details, permitted medication history, relevant evidence prompts, receipt and stock warning | Unrelated customer records and stores outside the current assignment |
| Manager | Active filters, local completion time, reference, store, customer ID, medicine, quantity and totals | Name, address, birth date, allergies, conditions, ID checks and out-of-scope rows or counts |
| Inventory staff | Medicine, batches, expiry, physical and usable quantities and warnings at permitted stores | Customer identifiers, history, receipts and verification records |

### KAN-10 review cases

Use the [independent report data](../sequences/reporting/README.md), separate from P101.

- **AC1.** On 15 January, P01 and P02 give two receipts and three units. Adding C001 and M101 returns only P01. Use local completion dates, count distinct references and sum matching lines once.
- **AC2.** Substituting M102 for M101 returns a valid zero. Reversing the dates returns a correction without counts. Both clear stale results.
- **AC3.** Restrict the manager’s scope before aggregation. An A-only manager cannot obtain P03 at B or infer its quantity from an all-store total. An explicit unauthorised request returns a denial without totals.

## Logical stores and ownership

These are groupings of the 14 [KAN-21 record types](../erd/Data-dictionary.md) in one database. The API enforces access. No staff role connects directly to a store.

| ID | Records | Purpose in this view |
| --- | --- | --- |
| D1 | Staff, Assignment, Store | Current role, permitted stores and time zone for local dates |
| D2 | Customer, Allergy, Condition, PriorMedication | Selected profile, review dates, recorded conditions and earlier medicines |
| D3 | Request, RequestItem, Verification, Completion | Request state, staff decisions, supplied lines and receipt references |
| D4 | Medicine, StockBatch, StockMovement | Product rule, eligible stock, expiry and deductions |

The existing registration, staff assignments and opening batches are inputs. Their maintenance is outside the seven core stories. The manager reads only the relevant completed fields from D3. Grouping verification and completion in D3 does not grant access to both.

## Evidence and open decisions

The [assignment guide](../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) maps Assignment.docx images 7–8 to the working case, including R02 customer details and R04 reporting. The Bizagi lecture examples inform the staff handoffs in [KAN-16](../to-be/README.md). The DFD adds a field-level permissions review to those process flows. The data restrictions follow the proposed [role and story model](../../02-system-analysis/Business-Requirements-and-User-Stories.md).

Confirm who can see cross-store clinical history and whether matching details must be verified before full history appears. Until agreed, restrict reads to explicitly permitted records. Ask the project lead and counter reviewer to trace C001 with access granted and revoked, then repeat the search as a manager and inventory user. Record their feedback and the resulting decision on KAN-30. This is a desk review. Team acceptance and runtime checks are pending.

Open the source in draw.io and export Counter and Reporting to the matching PNG files after revisions.
