# Donations Backend Technical Design
## BaHam Charity Platform

**Module:** Donations
**Document Type:** Backend Technical Design
**Status:** Initial Technical Design
**Related Documents:**
- `docs/modules/donations.md`
- `docs/backend-development-guidelines.md`
- `docs/backend/accounts-design.md`
- `docs/03-cross-module-analysis.md`

---

## 1. Purpose and Scope

The Donations backend application manages the donation lifecycle, including payment records, payment gateway integration, expenses, donation allocation, allocation recalculation, and donor-specific financial information.

The application is responsible for maintaining the integrity and traceability of donation-related financial data.

The module is not intended to function as a complete accounting system.

Its implementation must follow the existing Modular Monolith architecture and the cross-module boundaries defined in the approved documentation.

## 2. Application Structure

The Django application will be located at:

`backend/apps/donations/`

Proposed structure:

```text
donations/
├── migrations/
├── models/
│   ├── __init__.py
│   ├── payments.py
│   ├── expenses.py
│   ├── allocations.py
│   └── events.py
├── services/
│   ├── payment_service.py
│   ├── payment_gateway_service.py
│   ├── expense_service.py
│   ├── allocation_service.py
│   └── funding_explanation_service.py
├── selectors/
│   ├── payments.py
│   ├── expenses.py
│   └── allocations.py
├── api/
│   ├── serializers/
│   ├── views/
│   ├── urls.py
│   └── permissions.py
├── gateways/
│   ├── base.py
│   └── adapters/
├── tasks/
│   ├── allocation_tasks.py
│   └── outbox_tasks.py
├── tests/
└── apps.py
```

The structure may be adjusted during implementation, provided that responsibilities remain separated and the module follows the backend development guidelines.

## 3. Database Design

All primary entities should use UUID identifiers.

All monetary values must be stored as integers in Iranian Rial (IRR). Floating-point values must not be used for financial calculations.

All timestamps must be timezone-aware and stored in UTC. Business timestamps related to expenses must be interpreted according to the `Asia/Tehran` timezone.

### 3.1 Payment

Represents a donor's payment attempt and its final financial status.

Proposed fields:

- `id`
- `user_id`
- `amount`
- `status`
- `gateway`
- `gateway_transaction_id`
- `tracking_code`
- `created_at`
- `updated_at`
- `paid_at`
- `failure_reason`

Payment statuses in the initial release:

- `Pending`
- `Successful`
- `Failed`
- `Cancelled`
- `Reversed`

`Reversed` represents a successful payment that is subsequently confirmed as invalid or reversed through an authorized gateway or administrative process.

A complete refund-management workflow is outside the initial release and must not be implied by this status.

The `user_id` references the Accounts module's user identity. The Donations module must not create or maintain a separate user entity.

### 3.2 PaymentStatusHistory

Records changes in payment status.

Fields:

- `id`
- `payment_id`
- `old_status`
- `new_status`
- `changed_by`
- `reason`
- `created_at`

This record provides an audit trail for payment status changes.

### 3.3 PaymentGatewayEvent

Stores incoming gateway callback or webhook events.

Fields:

- `id`
- `gateway`
- `external_event_id`
- `payment_id`
- `event_type`
- `payload`
- `received_at`
- `processed_at`
- `processing_status`

A unique constraint must prevent the same external event from being processed more than once.

Sensitive credentials and unnecessary payment-card information must never be stored in the event payload.

### 3.4 Expense

Represents an expense recorded by authorized staff.

Fields:

- `id`
- `title`
- `description`
- `amount`
- `purchased_at`
- `status`
- `created_by`
- `created_at`
- `updated_at`

Expense statuses:

- `Active`
- `Voided`

Expenses may be recorded even when available donations are insufficient to cover them.

The uncovered amount must remain visible and must not be silently ignored.

### 3.5 ExpenseRevision

Stores changes to an expense after its initial creation.

Fields:

- `id`
- `expense_id`
- `previous_data`
- `new_data`
- `changed_by`
- `reason`
- `created_at`

Financially relevant modifications must be traceable.

### 3.6 ExpenseVoidRecord

Records the voiding of an expense.

Fields:

- `id`
- `expense_id`
- `voided_by`
- `reason`
- `created_at`

Voiding an expense must not physically delete its historical record.

### 3.7 ExpenseAttachment

Stores metadata for files associated with expenses.

Fields:

- `id`
- `expense_id`
- `file`
- `original_filename`
- `uploaded_by`
- `created_at`

Files must be stored using the platform's configured storage mechanism. Access to attachments must follow the permissions of the related expense.

### 3.8 AllocationRun

Represents one complete execution of the donation allocation algorithm.

Fields:

- `id`
- `status`
- `started_at`
- `completed_at`
- `trigger_type`
- `triggered_by`
- `input_version`
- `error_message`

Statuses:

- `Pending`
- `Running`
- `Successful`
- `Failed`

Each allocation run must be preserved for historical traceability.

Only the latest successful allocation run is considered effective. A failed or incomplete run must never replace the previous effective result.

### 3.9 DonationAllocation

Represents the allocation of a specific payment amount to a specific expense within an allocation run.

Fields:

- `id`
- `allocation_run_id`
- `payment_id`
- `expense_id`
- `amount`
- `created_at`

Constraints:

- Allocation amount must be greater than zero.
- Each allocation belongs to one allocation run.
- Duplicate payment-expense allocation records within the same run must be prevented.
- The total allocation for a payment must not exceed its eligible amount.
- The total allocation for an expense must not exceed its amount.

Aggregate constraints must be validated by the allocation service before a run becomes effective.

### 3.10 AllocationControl

A single coordination record used to synchronize financial input changes and allocation recalculations.

Fields:

- `id`
- `input_version`
- `last_successful_run_id`
- `is_dirty`
- `updated_at`

Only one control record should exist for the Donations allocation process.

All operations that modify allocation inputs must coordinate through this record.

### 3.11 ExpenseFundingExplanation

Records explanations for the part of an expense that is not covered by eligible donations.

Fields:

- `id`
- `expense_id`
- `amount`
- `explanation`
- `recorded_by`
- `status`
- `created_at`
- `updated_at`

An expense may have multiple funding explanations.

The total amount of explanations must not exceed the current uncovered amount of the expense.

If the explanations cover only part of the uncovered amount, the remaining unexplained amount must still be displayed.

A funding explanation is not proof of receipt, a verified payment, or an accounting transaction. It only records the explanation provided by an authorized user.

When recalculation changes the uncovered amount, existing explanations must be flagged for review or reconciliation where necessary. They must not be silently deleted.

### 3.12 DonationCompletionEvent

Represents the first time a payment becomes fully allocated.

Fields:

- `id`
- `payment_id`
- `allocation_run_id`
- `created_at`

A unique constraint on `payment_id` ensures that only one completion event is created for each payment.

If a payment later becomes fully allocated again after a recalculation, a duplicate completion event must not be generated.

### 3.13 DonationAuditEvent

Stores important administrative and financial actions that require traceability.

Fields:

- `id`
- `actor_id`
- `action`
- `target_type`
- `target_id`
- `details`
- `created_at`

This model is intended for Donations-specific audit events. General account and staff auditing remains within the platform's shared infrastructure.

### 3.14 DomainOutboxEvent

Stores domain events that must be delivered to other platform components. To avoid duplicate outbox tables and workers, this model should be implemented as or integrated with the shared platform outbox (e.g., in `apps/common/` or `apps/notifications/`) used by Reports and other modules.

Fields:

- `id`
- `event_type`
- `aggregate_type`
- `aggregate_id`
- `payload`
- `idempotency_key`
- `occurred_at`
- `available_at`
- `attempts`
- `status`
- `processed_at`
- `last_error`

A unique constraint must be applied to `idempotency_key`.

The outbox record must be created in the same database transaction as the business event it represents.

This ensures that an event is not committed independently of the financial operation that generated it.

## 4. Model Relationships

The main relationships are:

- One user can have multiple payments.
- One payment can have multiple status history records.
- One payment can have multiple allocations across different expenses and allocation runs.
- One expense can have multiple allocations.
- One expense can have multiple revisions.
- One expense can have multiple attachments.
- One expense can have multiple funding explanations.
- One allocation run can contain multiple donation allocations.
- One payment can have at most one DonationCompletionEvent.
- One allocation run can generate multiple domain outbox events.

The module must not duplicate user, organization, or beneficiary records owned by other modules.

## 5. Business Services

Business logic must be implemented in services rather than directly in API views or serializers.

### 5.1 PaymentService

Responsibilities:

- Create payment attempts.
- Update payment status through authorized operations.
- Record status history.
- Prevent duplicate payment processing.
- Coordinate financial input changes with allocation recalculation.
- Trigger appropriate domain events.

### 5.2 PaymentGatewayService

Responsibilities:

- Initiate payment requests.
- Verify gateway responses.
- Validate callback authenticity.
- Handle repeated callbacks safely.
- Convert gateway-specific responses into internal payment statuses.

### 5.3 ExpenseService

Responsibilities:

- Create expenses.
- Update expense information.
- Record revisions.
- Void expenses.
- Validate staff permissions.
- Coordinate changes with the allocation process.

### 5.4 AllocationService

Responsibilities:

- Calculate donation allocations.
- Apply FIFO rules.
- Validate allocation invariants.
- Create allocation runs.
- Preserve historical results.
- Determine uncovered expense amounts.
- Generate payment completion events.
- Create corresponding outbox events.

### 5.5 FundingExplanationService

Responsibilities:

- Record funding explanations.
- Validate explanation amounts.
- Calculate explained and unexplained uncovered amounts.
- Flag explanations requiring review after recalculation.

## 6. Selectors

Selectors must provide read-only database access and reusable query logic.

Proposed selectors:

- `payments.py`
  - Retrieve a user's payments.
  - Retrieve payment details.
  - Retrieve payment history.

- `expenses.py`
  - Retrieve expenses.
  - Retrieve expense details.
  - Retrieve expense attachments and revisions.
  - Retrieve uncovered expense amounts.

- `allocations.py`
  - Retrieve the latest successful allocation run.
  - Retrieve allocations for a payment.
  - Retrieve allocations for an expense.
  - Retrieve donor-specific allocation summaries.

Selectors must not implement business mutations.

## 7. Payment Gateway Integration

Gateway-specific implementation must be separated from the payment business logic.

A common gateway interface should define operations such as:

- `create_payment`
- `verify_payment`
- `parse_callback`

Each payment gateway must have its own adapter implementing this interface.

The application must not depend directly on one provider's request or response format.

### 7.1 Payment Flow

1. The donor requests a payment.
2. The system creates a `Pending` payment record.
3. The selected gateway is called.
4. The donor is redirected to the gateway.
5. The gateway returns a callback or sends a webhook.
6. The system validates and verifies the transaction server-side.
7. The payment status is updated.
8. The payment status history is recorded.
9. If the payment becomes successful, allocation inputs are marked dirty and recalculation is scheduled.

A successful browser redirect alone must never be considered proof of payment.

### 7.2 Idempotency

Gateway callbacks may be received multiple times.

The system must ensure that:

- A gateway event is processed only once.
- A payment cannot be marked successful multiple times through repeated callbacks.
- A repeated callback does not create duplicate financial records.
- Invalid or inconsistent callbacks are rejected and logged.

### 7.3 Gateway Failure

Gateway communication failures must not result in a false successful payment.

Uncertain payment states must be resolved through gateway verification rather than assumptions based on browser behavior.

## 8. FIFO Allocation Engine

The allocation engine distributes successful donations among eligible expenses according to the FIFO rules defined in the Donations requirements document.

### 8.1 Eligible Payments

A payment is eligible only if:

- Its status is `Successful`.
- Its `paid_at` timestamp is available.
- Its payment time is earlier than or equal to the expense's purchase time, according to the approved business rule.

Payments that occurred after an expense must not be used to cover that expense.

### 8.2 Expense Ordering

Expenses are processed in the following order:

1. `purchased_at`
2. `created_at`
3. UUID as a deterministic final tie-breaker

### 8.3 Payment Ordering

Eligible payments are processed in the following order:

1. `paid_at`
2. `created_at`
3. UUID as a deterministic final tie-breaker

UUID is only a deterministic tie-breaker. It must not be interpreted as a business timestamp or chronological order.

### 8.4 Allocation Algorithm

For each active expense:

1. Determine its eligible successful payments.
2. Process eligible payments in FIFO order.
3. Allocate the available payment balance to the expense.
4. Continue until the expense is fully covered or no eligible balance remains.
5. Preserve any uncovered amount as an explicit result.

A payment may be allocated across multiple expenses, and an expense may receive allocations from multiple payments.

### 8.5 Allocation Invariants

Before an allocation run becomes effective, the service must validate:

- No allocation has a negative or zero amount.
- Total allocations from each payment do not exceed its eligible amount.
- Total allocations to each expense do not exceed its amount.
- Only successful and eligible payments are used.
- Only active expenses are included.
- Every allocation belongs to the current run.
- Results follow the deterministic FIFO ordering rules.

These are aggregate invariants and cannot generally be guaranteed through ordinary row-level database constraints alone. They must be enforced by the allocation service and verified through automated tests.

If any invariant fails, the allocation run must fail and the previous successful run must remain effective.

## 9. Recalculation Architecture

Allocation results must be recalculated whenever an event changes the financial inputs that determine the allocation result.

Examples include:

- A payment becoming successful.
- A successful payment being reversed.
- An expense being created.
- An expense being financially modified.
- An expense being voided.

### 9.1 Recalculation Strategy

The initial implementation should use a complete deterministic recalculation rather than incremental modifications to individual allocation records.

Each recalculation creates a new `AllocationRun`.

The previous successful run remains available until the new run has completed and passed all validations.

### 9.2 Shared Synchronization Protocol

All operations that modify allocation inputs and the recalculation process must coordinate through the same `AllocationControl` record.

This is essential to prevent a recalculation from reading a mixture of old and new financial inputs.

The synchronization protocol is:

1. Begin a short database transaction.
2. Lock the `AllocationControl` record using `select_for_update`.
3. Perform the relevant financial input mutation.
4. Increase `input_version`.
5. Mark the allocation state as dirty.
6. Commit the transaction.
7. Schedule recalculation after the transaction commits.

The recalculation process must:

1. Begin a database transaction.
2. Acquire the same `AllocationControl` lock.
3. Read the current financial inputs.
4. Create and execute a new allocation run.
5. Validate all allocation invariants.
6. Commit the new run and update `last_successful_run_id` only after successful validation.
7. Clear the dirty state only if the calculated input version is still current.

Because all input mutations use the same coordination record, a mutation cannot silently occur in the middle of a protected calculation.

The implementation must use a consistent lock acquisition order to avoid deadlocks.

The lock must be held only as long as necessary. If calculation time becomes significant, the implementation may later introduce a versioned snapshot or staged calculation strategy, provided that the consistency guarantees remain intact.

### 9.3 Failure Handling

If recalculation fails:

- The new run is marked as failed.
- The previous successful run remains effective.
- The dirty state remains available for retry.
- The failure is logged.
- A retry may be scheduled.

The system must never expose a partially calculated run as the current allocation result.

## 10. Transactional Outbox and Domain Events

The Donations module may generate events that other platform components need to process.

Examples include:

- Successful donation payment.
- Payment reversal.
- First completion of a payment's allocation.

The module must use a transactional outbox mechanism for events whose delivery is required for reliable cross-module communication.

### 10.1 Event Creation

The outbox event must be inserted in the same transaction as the business operation that generates it.

For example, when a successful allocation run first completes a payment:

- The allocation result is committed.
- The `DonationCompletionEvent` is created.
- The corresponding `DomainOutboxEvent` is created.

All three operations must succeed or fail together.

### 10.2 Event Delivery

A background worker processes pending outbox events.

The worker must:

- Select eligible pending events.
- Deliver events to the appropriate internal integration interface.
- Mark successfully delivered events as processed.
- Retry temporary failures.
- Record attempt counts and error information.
- Avoid duplicate processing through idempotency keys.

Delivery must occur after the database transaction has committed.

The outbox mechanism guarantees durable event recording, while consumers must also implement idempotent handling.

Notification channel selection and recipient management remain responsibilities of the shared notification infrastructure and Reports and Transparency module, according to the existing cross-module design.

## 11. Authentication and Authorization

Authentication is handled by the Accounts module.

The Donations module must use the platform's shared authentication mechanism and must not implement an independent user authentication system.

### 11.1 Donor Permissions

A donor may:

- View their own payments.
- View their own payment statuses.
- View their own payment history.
- View their own donation allocation information.

A donor must not be able to access:

- Other donors' payment records.
- Other donors' identities.
- Internal staff notes.
- Beneficiary-identifying information.
- Expense details or total amounts beyond what the approved public and donor-facing disclosure rules permit.

In particular, donor-specific allocation views must not expose another donor's contribution.

### 11.2 Staff Permissions

Staff permissions must use the platform's staff authorization infrastructure.

Access to payment management, expense management, recalculation, and audit information must be granted through explicit permissions.

The presence of `is_staff` alone must not grant unrestricted access to every Donations operation.

Object-level authorization must be applied where necessary.

## 12. API Design

All endpoints must follow the platform's versioned REST API conventions.

Base path:

`/api/v1/donations/`

### 12.1 Donor Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/payments/` | List current user's payments |
| POST | `/payments/` | Create a payment request |
| GET | `/payments/{id}/` | Retrieve own payment details |
| GET | `/payments/{id}/allocations/` | Retrieve own allocation details |

### 12.2 Payment Gateway Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/gateways/{gateway}/callback/` | Handle gateway callback |
| POST | `/gateways/{gateway}/webhook/` | Handle gateway webhook |

Gateway endpoints must validate provider authenticity and apply idempotent processing.

### 12.3 Staff Payment Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/payments/` | List payments |
| GET | `/staff/payments/{id}/` | Retrieve payment details |
| POST | `/staff/payments/{id}/reverse/` | Record an authorized reversal |

### 12.4 Staff Expense Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/expenses/` | List expenses |
| POST | `/staff/expenses/` | Create an expense |
| GET | `/staff/expenses/{id}/` | Retrieve expense details |
| PATCH | `/staff/expenses/{id}/` | Modify an expense |
| POST | `/staff/expenses/{id}/void/` | Void an expense |
| GET | `/staff/expenses/{id}/revisions/` | Retrieve expense revisions |
| POST | `/staff/expenses/{id}/attachments/` | Upload an attachment |

### 12.5 Allocation Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/allocations/` | Retrieve effective allocation results |
| GET | `/staff/allocations/runs/` | List allocation runs |
| GET | `/staff/allocations/runs/{id}/` | Retrieve a specific run |
| POST | `/staff/allocations/recalculate/` | Request recalculation |

Manual recalculation must be permission-controlled and must use the same synchronization protocol as automatic recalculation.

### 12.6 Funding Explanation Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/expenses/{id}/funding-explanations/` | List funding explanations |
| POST | `/staff/expenses/{id}/funding-explanations/` | Record an explanation |
| PATCH | `/staff/funding-explanations/{id}/` | Update an explanation |

All API responses must use stable response structures and documented error codes.

OpenAPI documentation must be maintained for the endpoints.

## 13. Cross-Module Integration

The Donations module must follow the ownership boundaries already established in the cross-module analysis.

### 13.1 Accounts

- Accounts owns user identity and authentication.
- Donations stores user references for payment ownership.
- Donations must not duplicate account or role management.

### 13.2 Reports and Transparency

- Donations provides payment and allocation information through defined internal interfaces.
- Reports and Transparency is responsible for presenting platform-wide financial reports and public statistics.
- Donations remains the owner of donation allocation calculations.
- Reports must not independently reproduce allocation logic.

### 13.3 Notifications

Donations generates domain events when notification-worthy financial events occur.

The shared notification infrastructure and Reports and Transparency module handle recipient and channel selection according to the platform's notification design.

### 13.4 Other Modules

Other modules must not directly modify Donations-owned financial records.

Cross-module access must use documented service interfaces or other approved integration mechanisms.

## 14. Transaction Management and Concurrency

Financial operations must use database transactions.

The following operations require atomic execution:

- Payment status changes and their history records.
- Expense modifications and revision records.
- Expense voiding and its audit record.
- Allocation run creation and successful activation.
- Completion event creation and its corresponding outbox event.
- Funding explanation creation and amount validation.

The allocation synchronization protocol must be followed by every operation that changes allocation inputs.

The implementation must use appropriate database locking and transaction isolation.

The application must not rely on in-memory locks for financial consistency.

PostgreSQL is the target database, and its transaction and row-locking capabilities must be used for concurrency-sensitive operations.

## 15. Financial Integrity and Security

The following rules are mandatory:

- Monetary values must use integer IRR amounts.
- No floating-point arithmetic for financial values.
- Successful payments must be verified server-side.
- Gateway callbacks must be idempotent.
- Financial status changes must be traceable.
- Allocation runs must be deterministic.
- Previous successful allocation results must remain available.
- Donors must only access their own sensitive financial information.
- Staff operations must be permission-controlled.
- Beneficiary-identifying information must not be exposed through donor-facing APIs.
- Sensitive gateway credentials must be stored securely.
- Logs must not contain passwords, verification codes, gateway secrets, or unnecessary personal information.
- Financial records must not be physically deleted when historical integrity requires their retention.

## 16. Error Handling

The application must use consistent error responses.

Expected error categories include:

- `PAYMENT_NOT_FOUND`
- `PAYMENT_NOT_ELIGIBLE`
- `PAYMENT_VERIFICATION_FAILED`
- `GATEWAY_UNAVAILABLE`
- `DUPLICATE_GATEWAY_EVENT`
- `EXPENSE_NOT_FOUND`
- `EXPENSE_ALREADY_VOIDED`
- `INVALID_EXPENSE_AMOUNT`
- `INVALID_FUNDING_EXPLANATION_AMOUNT`
- `ALLOCATION_IN_PROGRESS`
- `ALLOCATION_VALIDATION_FAILED`
- `PERMISSION_DENIED`

Internal exception details must not be exposed to public API consumers.

Unexpected failures must be logged with sufficient technical context while protecting sensitive information.

## 17. Testing Strategy

Testing must cover unit, integration, API, security, and concurrency scenarios.

### 17.1 Payment Tests

- Payment creation.
- Successful gateway verification.
- Failed verification.
- Repeated callback processing.
- Invalid callback rejection.
- Payment reversal.
- Correct payment status history.

### 17.2 Expense Tests

- Expense creation.
- Expense modification.
- Revision history.
- Expense voiding.
- Attachment permissions.
- Funding explanation validation.

### 17.3 Allocation Tests

- FIFO ordering of expenses.
- FIFO ordering of payments.
- Equal timestamp handling.
- Payment eligibility based on payment time.
- Allocation across multiple expenses.
- Allocation from multiple payments to one expense.
- Insufficient donation balance.
- Reversal of a successful payment.
- Expense modification and voiding.
- Deterministic results across repeated runs.
- Preservation of the previous successful run after failure.
- Payment and expense allocation invariants.
- Completion event uniqueness.

### 17.4 Concurrency Tests

Concurrency-sensitive tests must use PostgreSQL.

Tests involving row locking and transaction boundaries must use Django `TransactionTestCase` or an equivalent test setup that does not hide locking behavior behind the ordinary test transaction wrapper.

Scenarios must include:

- Simultaneous expense creation and recalculation.
- Simultaneous successful payment processing and recalculation.
- Two recalculation requests.
- Repeated gateway callbacks.
- Concurrent financial input mutations.
- Failure and retry of an outbox event.

SQLite-based tests must not be treated as proof of PostgreSQL locking correctness.

### 17.5 Security Tests

- Donors cannot access other donors' payments.
- Donors cannot access internal allocation information.
- Staff permissions are enforced.
- Unauthorized users cannot modify expenses.
- Gateway endpoints reject invalid requests.
- Sensitive information is not exposed in API responses or logs.

## 18. Implementation Order

The recommended implementation sequence is:

1. Create the Donations Django application and initial configuration.
2. Implement core payment models and status history.
3. Implement gateway interfaces and payment flow.
4. Implement expense models and staff operations.
5. Implement the allocation control and synchronization mechanism.
6. Implement the FIFO allocation engine.
7. Implement allocation runs and validation.
8. Implement funding explanations.
9. Implement the transactional outbox and domain event delivery.
10. Implement donor and staff API endpoints.
11. Implement integration with Accounts and Reports and Transparency.
12. Complete automated tests, especially financial integrity and concurrency tests.

The sequence is an implementation guide and does not change the module boundaries or priorities defined in the product backlog.

## 19. Design Constraints and Decisions

The following decisions must be maintained during implementation:

1. Donations is an independent Django application within the Modular Monolith.
2. The module owns payment, expense, allocation, and donation-related financial records.
3. User identity and authentication are owned by Accounts.
4. All monetary values are stored as integer IRR.
5. Allocation uses deterministic FIFO rules.
6. Allocation is recalculated through complete runs in the initial implementation.
7. The previous successful run remains effective until a new run succeeds.
8. All allocation input mutations and recalculations coordinate through the same `AllocationControl` record.
9. Domain events requiring reliable delivery use the transactional outbox.
10. Full refund management is outside the initial release.
11. Funding explanations are not accounting transactions or verified receipts.
12. Reports and Transparency consumes Donations data but does not duplicate its business logic.
13. Donor-facing information must be restricted to the donor's own permitted financial information.
14. Financial and administrative actions must be traceable.
15. All timestamps are stored in UTC, with `Asia/Tehran` used for relevant business-time interpretation.

## 20. Completion Criteria

The Donations backend design is considered ready for implementation when:

- The database models and relationships are clearly defined.
- Payment gateway integration is isolated behind an adapter interface.
- Payment verification and idempotency rules are defined.
- Expense lifecycle and audit requirements are covered.
- FIFO allocation rules are implementable and deterministic.
- Recalculation synchronization prevents inconsistent financial snapshots.
- Allocation invariants are validated before activation.
- Previous successful allocation runs remain protected from failed calculations.
- Outbox-based event delivery is defined.
- Donor and staff permissions are clearly separated.
- Cross-module interfaces follow the approved architecture.
- API endpoints and expected responsibilities are documented.
- Financial integrity and concurrency tests are included in the implementation plan.

**End of Document**
