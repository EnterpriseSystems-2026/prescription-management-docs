# KAN-21 · Logical data dictionary

[KAN-37 walkthrough](../contracts/README.md) · [OpenAPI 3.1](../contracts/openapi.yaml) · [Database conventions](../contracts/Database-conventions.md)

[KAN-36 · Staff sign-in, authorisation and audit](../access/README.md) extends this model with OrganisationGrant, StaffSession, SessionAssignment and AuditEvent. Identity credentials stay outside the operational schema.

Operational assignments and organisation grants have different scopes. Reject any attempt to use an organisation grant as a supply assignment. [Decision record](../Decisions.md) · [Mermaid atlas](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/Mermaid-atlas)

[Model and rules](README.md) · [Editable ERD](KAN-21-ERD.drawio)

Every field is required unless its type ends in **?**. **PK** identifies a row, **FK** points to one parent and **UQ** is a unique alternate identifier. Repeated PK marks in StockMovement form one composite key. A parent may have zero or more children except that Request has at most one RequestItem and at most one Completion. The [integrity rules](README.md#integrity-rules) tighten these limits at confirmation.

**ID** is an opaque identifier. **Text** is non-blank Unicode text. **Code** is a controlled value, **Int** a whole number and **Bool** true or false. **Date** is a calendar day. **Time** is an instant recorded in UTC and displayed in the store time zone. KAN-37 proposes physical types and sizes for review.

## 01 · People and access

### Customer

One registered person. Match the identifier and confirmed details, never the name alone.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| customer_id | PK | ID | Stable customer reference such as C001. |
| full_name | — | Text | Display name. Different customers may share it. |
| address | — | Text | Current contact address. |
| birth_date | — | Date | Cannot be in the future. Derive age in completed years on the business date. |
| registration | — | Code | Active or inactive. Only an active match may proceed. |
| identity_version | — | Long | Positive BIGINT, default 1. See section 03 for update rules. |
| allergy_reviewed_at | — | Time? | Last review of allergies. Missing means no confirmed review. |
| condition_reviewed_at | — | Time? | Last review of conditions. |
| history_reviewed_at | — | Time? | Last review of earlier medication records. |

### Allergy

One reported allergy per entry.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| allergy_id | PK | ID | Stable entry reference. |
| customer_id | FK | ID | Customer.customer_id |
| substance | — | Text | Reported allergen. No placeholder for an unknown allergy. |

### Condition

One recorded medical condition per entry.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| condition_id | PK | ID | Stable entry reference. |
| customer_id | FK | ID | Customer.customer_id |
| description | — | Text | Condition recorded for this customer only. |

### PriorMedication

One historical medicine entry from outside this system.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| prior_id | PK | ID | Stable history entry. |
| customer_id | FK | ID | Customer.customer_id |
| medicine_name | — | Text | Original external name, even if absent from the current catalogue. Return prior_id as the prior reference. |
| source_ref | UQ | Text | Unique source and source-line reference. Never import a local completion as history. |
| taken_on | — | Date? | Earlier calendar date or null. Never infer an import date. |

### Staff

One staff identity with access determined by assignments.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| staff_id | PK | ID | Internal reference, independent of display name. |
| identity_ref | UQ | Text | Unique issuer and subject reference. Check the current organisation grant separately for System Administrator. |
| display_name | — | Text | Staff label for authorised review. |

### Store

One pharmacy location.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| store_id | PK | ID | Stable location reference such as A or B. |
| store_name | — | Text | Display label. |
| time_zone | — | Text | Business time zone for expiry and local reporting dates. |

### Assignment

One staff member’s role at one store during a period.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| assignment_id | PK | ID | Stable reference retained after the assignment ends. |
| staff_id | FK | ID | Staff.staff_id |
| store_id | FK | ID | Store.store_id |
| role | — | Code | Counter Staff, Inventory Staff or Manager at this store. |
| active_from | — | Time | Start of access, inclusive. |
| active_until | — | Time? | End of access, exclusive and later than start. Missing means open-ended. |

## 02 · Supply and inventory

### Request

One attempt by a matched customer. Unmatched lookups do not create a request.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| request_id | PK | ID | Stable reference reused on retries and in status checks. |
| customer_id | FK | ID | Customer.customer_id |
| opened_by | FK | ID | Assignment.assignment_id |
| state | — | Code | Draft, pending ID, ready, refused, cancelled or completed. |
| revision | — | Int | Positive version of the details checked, starting at one. |
| opened_at | — | Time | When the matched request was created. |
| updated_at | — | Time | Latest transition or edit, never before opening. |

### Verification

Append one event per check. Preserve prior outcomes. Allow repeated customer checks but only one accepted productDob per pending revision under the request lock. A product pass never binds the encounter. For first selection audit the source and derived customerMatch event references separately from manual input. Keep raw answers, images, document numbers and copied DOB out of evidence and logs.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| event_id | PK | ID | Unique event reference. |
| request_id | FK | ID | Request.request_id |
| checked_by | FK | ID | Assignment.assignment_id |
| revision | — | Int | Must equal the current request revision to authorise supply. |
| check_type | — | Code | Customer match or product DOB check. |
| outcome | — | Code | Pass, fail or unavailable. No document number or image. |
| checked_at | — | Time | Decision time within the applicable assignment. |

### Completion

One committed supply. Reuse the request key to limit the request to one completion.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| request_id | PK FK | ID | Request.request_id |
| receipt_ref | UQ | ID | Unique receipt returned again on a retry. |
| confirmed_by | FK | ID | Assignment.assignment_id |
| completed_at | — | Time | UTC DATETIME(6) commit instant. For history derive the calendar date using the opening assignment’s store time zone, assumed stable. |

### RequestItem

At most one current medicine and positive quantity per request. The UQ below is the agreed KAN-65 target. The deployed pair key still permits different medicines on the same request.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| item_id | PK | ID | Stable line identifier returned as the completed history reference. |
| request_id | FK UQ | ID | Request.request_id, unique across current items |
| medicine_id | FK | ID | Medicine.medicine_id |
| units | — | Int | Strictly positive whole units. No partial supply in the draft. |
| medicine_name_snapshot | — | Text? | Nullable VARCHAR(150). Null until completion. Freeze the nonblank catalogue display name with the balance and never rewrite it after a rename. |
| usable_after | — | Int? | Store and medicine usable balance immediately after this line commits. Required and non-negative for completed lines, absent otherwise. Freeze with the receipt. |

**Receipt reconstruction.** The single line per request rule allows the original opening quantity to be derived as usable_after plus units. The snapshot belongs to the original transaction. Never sum it across lines or substitute it for current availability. The [receipt example](../Readiness-review.md#receipt-recovery) explains the trade-off.

### Medicine

One catalogue item shared by stores.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| medicine_id | PK | ID | Stable product reference such as M101. |
| display_name | — | Text | Name shown to staff. |
| dob_check | — | Bool | True for a product requiring an additional DOB check. |

### StockBatch

One batch of one medicine held at one store.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| batch_id | PK | ID | Internal reference for the store-specific batch. |
| store_id | FK | ID | Store.store_id |
| medicine_id | FK | ID | Medicine.medicine_id |
| lot_code | — | Text | Nonblank label, 1–64 characters. Unique with store and medicine. |
| expires_on | — | Date | DATE. Include positive units through this local calendar date. |
| on_hand | — | Int | Non-negative physical balance including expired units. Only persisted current quantity. |

### StockMovement

One deduction from one batch for a completed line.

| Field | Key | Type | Meaning or parent |
| --- | --- | --- | --- |
| item_id | PK FK | ID | RequestItem.item_id |
| batch_id | PK FK | ID | StockBatch.batch_id |
| units | — | Int | Positive deduction. The pair of foreign keys identifies one allocation. |

## 03 · SessionEncounter

[Editable ERD, page 3](KAN-21-ERD.drawio) · [Design decisions](../Decisions.md)

A staff session owns zero or one session_encounters row. Create it on first authorised lookup. Retain an empty row after a failed attempt so an older asynchronous response cannot bind. Match FK types and collations to their parents. Long denotes signed BIGINT.

| Field | Key | Type | Constraint or source |
| --- | --- | --- | --- |
| session_id | PK, FK | ID | staff_sessions.session_id. Only session cleanup can cascade to this row. |
| lookup_generation | — | Long | Positive, starts at 1 for the first attempt. Increment atomically within the session. Never reset on clearance. |
| context_version | — | Int | Copy the current workspace version. Require equality on every use. |
| request_id | FK | ID? | prescription_requests.request_id. Derive customer through the request. |
| verification_id | FK | ID? | verifications.event_id for a passing customerMatch on this request and revision. |
| assignment_id | FK | ID? | staff_assignments.assignment_id belonging to the current Counter staff member at the owning store. |
| request_revision | — | Int? | Positive snapshot of the current request revision. |
| identity_version | — | Long? | Positive snapshot of customers.identity_version when the match passed. |

The last five fields must be all null or all populated. Index child FKs and restrict historical deletes. A foreign key alone cannot prove that evidence belongs to the same request, revision and checking assignment. Check these relationships, active registration and version equality under lock. Do not copy customer answers into this row. A failed initial match has no request and creates no verification row.

For customers.identity_version use a server-controlled positive BIGINT with default 1. Every permitted writer increments once within the same transaction for changes to full_name, birth_date or registration. Rollback leaves the value unchanged. Never increment for contact or clinical updates. A later reversal is another change. A mismatch requires fresh verification.

## KAN-6 · Agreed stock design · 29 December 2026

[Decisions and test plan](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-6-Stock-Availability). Each batch belongs to one store and one medicine. Derive physical units from all balances and usable units from positive balances through expiry day. Use one store-local date per operation. Warn below ten usable units. Recheck at confirmation and freeze the historical balance separately.

All four roles may read the summary within scope without an encounter. Inventory and Manager may inspect authorised batches, and Administrator may inspect any store. Counter has summary access only. Return one store and medicine per lookup, with every authorised batch ordered by expiry then batch ID. A known medicine with no batches returns outOfStock and an empty list. Unknown medicine returns 404.

StockBatch uses required FKs with restricted parent deletion and case-sensitive identifiers. Index (store_id, medicine_id, expires_on, batch_id). No stored current totals or warning flags. Physical above zero with no usable units means expiredOnly. A positive usable balance means available.

[KAN-7 decisions and planned checks](https://github.com/EnterpriseSystems-2026/prescription-management-api/wiki/KAN-7-Product-ID-Verification)
