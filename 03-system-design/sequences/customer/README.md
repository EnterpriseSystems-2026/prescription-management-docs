# KAN-28 and KAN-29 · Customer verification and history

Match the supplied values on the server. Only a verified Counter encounter permits shared history across stores. Never expose the expected answers before matching. [Decision record](../../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

**Draft for team review** · [Editable draw.io file](KAN-28-KAN-29-Customer.drawio) · [KAN-28](https://enterprisesystems-2026.atlassian.net/browse/KAN-28) under KAN-4 · [KAN-29](https://enterprisesystems-2026.atlassian.net/browse/KAN-29) under KAN-5

One lookup supports two decisions. Staff must match the customer before opening a request. The API must also check permission before returning personal history. The pages follow [UC01](../../use-cases/README.md#uc01), [UC02](../../use-cases/README.md#uc02) and [screens 01–03](../../wireframes/README.md).

## 01 · Match a registered customer · KAN-28

![Counter staff look up active C001, compare name and birth date and open a draft at their assigned store.](KAN-28-KAN-29-Customer-Match.png)

[US01 AC1](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us01--verify-a-registered-customer) begins with an authorised counter user at A. Find C001 by ID. Ask the customer to supply their name and date of birth before comparing both. If they match, record the check against the new draft, revision and staff assignment. A later edit requires revalidation. The [product check](../verification/README.md) remains separate.

## 02 · Clear an invalid selection · KAN-28

![The previous customer clears immediately. An unknown ID, inactive record or mismatch blocks continuation and direct confirmation.](KAN-28-KAN-29-Customer-Reject.png)

| US01 check | Expected outcome |
| --- | --- |
| AC2 · C001 is visible, then staff search for an unknown ID | Clear the identity, history and actions on starting the search. Ignore late C001 responses. Leave no selected customer. |
| AC3 · Inactive record or different birth date | Stop and clear the selection. Under KAN-8 AC6, an attempted confirmation without an active match fails on the server. No completion, history entry or deduction follows. |

## 03 · Review the selected record · KAN-29

![Access is checked before C001 history is read. Denial clears the screen without returning clinical details.](KAN-28-KAN-29-Customer-History.png)

Use the [US02 examples](../../../02-system-analysis/Business-Requirements-and-User-Stories.md#us02--review-the-customer-record) with the [customer fields](../../erd/Data-dictionary.md#customer). Run each case with fictional records.

| Check | What the reviewer should see |
| --- | --- |
| AC1 · Two people share the name Alex Example | Selecting and verifying C001 returns only C001’s name, address, birth date, age, two earlier medicines M102 and M103, allergy and condition. Changing IDs replaces every section. |
| AC2 · Birth date 15 January 2000 | Age in completed years is 26 on 14 January 2027 and 27 on 15 January. Use the store business date. |
| AC3 · No allergy entries | Show “Unknown” without a review date. With a review date show “None reported at last review” and the date. Evaluate each history section separately and retain known entries. |
| AC4 · Seed a completed line for M101 and exclude refusals | For the live KAN-8 AC7 check, reopen C001 and, see the two earlier medicines plus one completed line. A retry, multiple batch movements for the same line or a refusal cannot add another line. |
| Access revoked between selection and review | Recheck current access, return no personal details and clear existing data. A denial gives no evidence that the record is empty. |

## Review of the customer sequences

The three pages keep the KAN-4 match separate from the KAN-5 permission check. The failed lookup clears the old customer, and a denied review returns no clinical information. A completed line appears once in the selected history. This also explains why the [KAN-35 manager report](../reporting/README.md) can count that supply without granting access to the underlying clinical record. Team acceptance remains open.

## Evidence and open decisions

The [assignment guide](../../../01-project-management/COMP70047-Assignment-Guide.md#10-source-register) maps the working case in Assignment.docx images 7–8 to R01 and R02. The Bizagi lecture examples in images 3, 6–10 and 12–13 guide the staff handoffs and decisions in [KAN-16](../../to-be/README.md). These UML pages add the order of permission checks and responses.

Check the match, shared history boundary and derived age with fictional records. Ask a teammate to alternate between same-name records, trigger a failed lookup and explain the difference between denial, unknown and reviewed empty. Record feedback and decisions separately on KAN-28 and KAN-29. Peer review remains pending.

Edit the shared file in draw.io and export Match, Reject and History to their corresponding PNG files.

## KAN-4 · Concurrency and failure

[Four agreed decisions and checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-4-Customer-Verification) · The success path submits all three fields together. Clear the prior binding before applying the shared staff limit. A sixth attempt returns 429 and Retry-After without reading customer data. A mismatch returns 403 matchFailed. When a newer attempt fails, a delayed older success must never restore the old customer.

[Race diagram](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-KAN-28#04-concurrent-lookups)

## KAN-5 · Medication history

Reauthorise each GET. Combine external prior IDs with committed item IDs across stores for this customer only. Return frozen supply names and supplying-store dates. Sort all entries by date descending (null last), source ascending and reference ascending using ordinal ties. No paging or silent cap.

[Agreed decisions and test plan](../../../05-development-readiness/KAN-5-Medication-History.md)

## KAN-7 · Product ID verification

The opening match is manual. For the first valid selection only, recheck its current binding, assignment, generation, registration and identity version under lock. Bind a new server-derived customerMatch at revision 2 with a trace to the source. No manual attempt is consumed. Later edits clear the binding and require fresh answers. Never inherit a product decision.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
