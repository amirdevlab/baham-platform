# Smart Charity Backend Technical Design
## BaHam Charity Platform

**Module:** Smart Charity
**Document Type:** Backend Technical Design
**Status:** Initial Technical Design

**Related Documents:**
- `docs/modules/smart-charity.md`
- `docs/backend-development-guidelines.md`
- `docs/backend/accounts-design.md`
- `docs/03-cross-module-analysis.md`

---

## 1. Purpose and Scope

The Smart Charity backend application manages non-financial contribution offers submitted by registered users.

It is responsible for:

- Offer creation and management.
- Offer categorization.
- Category-specific information validation.
- Offer review and status management.
- Internal communication between providers and staff.
- Offer modification and cancellation.
- Collaboration result recording.
- User performance statistics.

The application must follow the existing Modular Monolith architecture and the approved module boundaries.

Detailed business requirements are defined in `docs/modules/smart-charity.md` and are not duplicated here.

## 2. Application Structure

The Django application will be located at:

`backend/apps/smart_charity/`

Proposed structure:

```text
smart_charity/
├── migrations/
├── models/
│   ├── __init__.py
│   ├── offers.py
│   ├── categories.py
│   ├── conversations.py
│   └── events.py
├── services/
│   ├── offer_service.py
│   ├── offer_review_service.py
│   ├── offer_status_service.py
│   ├── category_service.py
│   ├── conversation_service.py
│   └── collaboration_service.py
├── selectors/
│   ├── offers.py
│   ├── categories.py
│   ├── conversations.py
│   └── performance.py
├── api/
│   ├── serializers/
│   ├── views/
│   ├── urls.py
│   └── permissions.py
├── category_schemas/
│   ├── base.py
│   └── definitions.py
├── tasks/
├── tests/
└── apps.py
```

The structure may be adjusted during implementation, provided that responsibilities remain separated and the backend development guidelines are followed.

## 3. Database Design

All primary entities should use UUID identifiers.

User references must point to the Accounts module's user identity. Smart Charity must not create or maintain a separate user model.

### 3.1 Offer

Represents an individual non-financial contribution offer submitted by a registered user.

Proposed fields:

- `id`
- `provider_id`
- `category_id`
- `title`
- `description`
- `category_data`
- `category_schema_version`
- `status`
- `created_at`
- `updated_at`
- `submitted_at`
- `review_started_at`
- `completed_at`
- `cancelled_at`

Field descriptions:

- `provider_id`: Reference to the user who submitted the offer.
- `category_id`: Reference to the selected offer category.
- `description`: The provider's required free-text explanation.
- `category_data`: Structured information specific to the selected category.
- `category_schema_version`: Identifies the version of the fixed category-specific schema used to validate the submitted information.

The `category_data` field may use JSON storage because different contribution categories require different supplementary fields.

The application must validate this data against the corresponding category schema before saving it.

The schema definitions are maintained in application code during the initial release. Staff members cannot create or modify category-specific fields through the dashboard.

### 3.2 OfferCategory

Represents a category available for classifying offers.

Proposed fields:

- `id`
- `name`
- `description`
- `code`
- `is_active`
- `display_order`
- `created_at`
- `updated_at`
- `created_by`
- `updated_by`

The category `code` must be stable and unique because it identifies the corresponding category-specific validation schema.

Category names and descriptions can be managed by authorized staff.

Deactivating a category must not delete existing offers or their category associations.

Inactive categories must not be selectable for new offers.

### 3.3 OfferStatusHistory

Records every status change made to an offer.

Proposed fields:

- `id`
- `offer_id`
- `previous_status`
- `new_status`
- `changed_by`
- `explanation`
- `is_visible_to_provider`
- `created_at`

Requirements:

- Every status transition must create a history record.
- Previous records must never be overwritten or deleted through ordinary operations.
- The responsible staff member or provider must be identifiable.
- Explanations must be stored when provided.
- Provider-visible explanations must be distinguishable from internal staff information.

### 3.4 OfferRevision

Records important changes to offer information after submission.

Proposed fields:

- `id`
- `offer_id`
- `changed_by`
- `previous_data`
- `new_data`
- `change_reason`
- `created_at`

This model preserves the history of important modifications made by staff or providers.

A revision must be created within the same transaction as the corresponding offer update.

### 3.5 OfferAttachment

Stores metadata for files associated with an offer.

Proposed fields:

- `id`
- `offer_id`
- `uploaded_by`
- `file`
- `original_filename`
- `mime_type`
- `file_size`
- `created_at`

Attachments are optional.

File storage must use the platform's configured storage mechanism.

The file itself must not be stored directly in the relational database.

Access to attachments must follow the permissions of the related offer.

### 3.6 OfferConversation

Represents the independent communication space associated with an offer.

Proposed fields:

- `id`
- `offer_id`
- `created_at`
- `updated_at`

Each offer must have exactly one conversation.

The conversation is created when the offer is submitted.

A unique constraint on `offer_id` must prevent multiple conversations from being created for the same offer.

### 3.7 OfferMessage

Stores individual messages exchanged between the provider and BaHam staff.

Proposed fields:

- `id`
- `conversation_id`
- `sender_id`
- `message`
- `created_at`

Messages are text-based in the initial release.

Each message must be associated with its offer's conversation.

The sender must be either the offer provider or an authorized staff member.

Message history must be preserved and must not be editable or removable through ordinary messaging operations.

A separate attachment system for messages is not included in the initial design. Offer attachments remain associated directly with the offer.

### 3.8 CollaborationCompletion

Stores the final information about a successfully completed collaboration.

Proposed fields:

- `id`
- `offer_id`
- `service_description`
- `completion_date`
- `additional_notes`
- `recorded_by`
- `created_at`
- `updated_at`

Each completed offer must have one corresponding completion record.

A unique constraint on `offer_id` prevents duplicate completion records.

The record must be created before the offer can transition to `Completed`.

The completion date represents the actual date of service delivery or contribution.

### 3.9 SmartCharityAuditEvent

Records important administrative actions that require traceability.

Proposed fields:

- `id`
- `actor_id`
- `action`
- `target_type`
- `target_id`
- `details`
- `created_at`

This model is intended for Smart Charity-specific administrative events.

General account and staff auditing remains within the platform's shared infrastructure.

## 4. Model Relationships

The main relationships are:

- One user can submit multiple offers.
- Each offer belongs to one provider.
- Each offer belongs to one category.
- One category can be associated with multiple offers.
- One offer can have multiple status history records.
- One offer can have multiple revisions.
- One offer can have multiple attachments.
- One offer has exactly one conversation.
- One conversation contains multiple messages.
- One offer can have at most one collaboration completion record.

The module must not duplicate user identity or organization records owned by other modules.

## 5. Offer Status Management

The initial implementation uses the following fixed statuses:

| Status | Description |
|---|---|
| `Submitted` | The offer has been submitted. |
| `Under Review` | Staff has started reviewing the offer. |
| `Awaiting Coordination` | Further communication or coordination is required. |
| `Approved` | The offer is suitable for potential use. |
| `In Progress` | Collaboration or service delivery has started. |
| `Completed` | Collaboration has been successfully completed and its result recorded. |
| `Rejected` | The offer has not been accepted. |
| `Cancelled` | The offer or collaboration has been discontinued. |

Statuses should be implemented as fixed application-level choices in the initial release.

They must not be managed as dynamic staff-created records.

### 5.1 Status Transition Rules

Status transitions must be implemented through a dedicated service.

The service must validate whether the requested transition is allowed.

Proposed transition rules:

| Current Status | Allowed Next Status |
|---|---|
| Submitted | Under Review, Cancelled |
| Under Review | Awaiting Coordination, Approved, Rejected, Cancelled |
| Awaiting Coordination | Under Review, Approved, Rejected, Cancelled |
| Approved | In Progress, Cancelled |
| In Progress | Completed, Cancelled |
| Completed | No ordinary transition |
| Rejected | No ordinary transition |
| Cancelled | No ordinary transition |

Returning an offer from `Awaiting Coordination` to `Under Review` allows staff to continue the review after receiving the necessary information.

A completed, rejected, or cancelled offer must not be reopened through ordinary status-update operations.

If a future requirement introduces reopening or appeal workflows, they must be explicitly designed.

### 5.2 Status Change Transaction

Each status change must:

1. Validate the actor's permission.
2. Lock or otherwise safely update the relevant offer.
3. Validate the transition.
4. Update the offer status.
5. Create an OfferStatusHistory record.
6. Commit both changes atomically.

A failed history-record creation must cause the status update to fail as well.

## 6. Category Management

Offer categories are managed through the staff dashboard.

The category service is responsible for:

- Creating categories.
- Editing category names and descriptions.
- Activating categories.
- Deactivating categories.
- Maintaining display order.

### 6.1 Category-Specific Schemas

Category-specific fields are defined by the development team in application code.

Each category schema must define:

- Field identifiers.
- Field types.
- Required or optional status.
- Validation rules.
- Accepted values where applicable.
- User-facing labels and descriptions.

The category schema must be separate from category records stored in the database.

This separation allows the category list to be managed by staff without allowing staff to change the underlying data structure.

### 6.2 Historical Data Preservation

Each submitted offer must preserve the category-specific data and the schema version used at submission.

If a category is deactivated:

- Existing offers remain unchanged.
- Historical offers remain readable.
- Existing category associations remain valid.
- New offers cannot select the inactive category.

Changing category names or descriptions must not modify historical offer content.

## 7. Offer Submission and Editing

### 7.1 Offer Submission

The submission process must:

1. Authenticate the user through the Accounts module.
2. Verify that the selected category exists and is active.
3. Validate the required title.
4. Validate the required provider description.
5. Validate category-specific information.
6. Create the Offer record with `Submitted` status.
7. Create the associated OfferConversation.
8. Save optional attachments.
9. Record the initial submission information.

Offer creation and conversation creation must be atomic.

A registered user does not need to hold the Volunteer role to submit an offer.

### 7.2 Editing Before Review

The provider may directly edit an offer while its status is `Submitted`.

When the staff member changes the status to `Under Review`, direct provider editing must be disabled.

The service must verify the current status before accepting an edit.

### 7.3 Modification Requests After Review Starts

After review starts, the provider cannot directly modify offer information.

The provider can communicate requested changes through the offer's conversation.

Authorized staff may review the request and make appropriate changes.

Important modifications must create OfferRevision records.

The staff member responsible for the modification must be recorded.

### 7.4 Offer Cancellation

Before review starts, the provider may cancel their own offer.

After review starts, cancellation must be coordinated with staff.

Staff may cancel an offer when the offer or collaboration is discontinued.

A cancellation reason may be recorded.

Cancellation must use the status management service so that history is preserved.

## 8. Offer Review and Collaboration Workflow

The review process is managed by authorized staff.

The application must support the following operational sequence:

1. A user submits an offer.
2. Staff reviews the offer.
3. Staff may communicate with the provider.
4. Staff decides whether the offer is suitable.
5. An approved offer may remain available for future use.
6. Staff may initiate collaboration when appropriate.
7. Staff records the collaboration result after completion.

Approval does not automatically start a collaboration.

### 8.1 Approved Offers

Approved offers that have not entered the collaboration stage must be retrievable through a dedicated staff dashboard query.

This query must identify offers with `Approved` status.

The system does not need to implement capacity management or remaining-capacity calculations in the initial release.

### 8.2 Collaboration Completion

To mark an offer as `Completed`, staff must first provide:

- Service description.
- Completion date.
- Additional notes, when necessary.

The completion record and status transition must be saved atomically.

If the completion record cannot be created, the offer must not become `Completed`.

## 9. Internal Messaging System

Each offer has an independent conversation between its provider and BaHam staff.

### 9.1 Conversation Creation

A conversation is automatically created when an offer is submitted.

There must be no more than one conversation per offer.

### 9.2 Sending Messages

The conversation service must:

- Validate that the sender is authorized.
- Verify that the sender belongs to the offer's permitted participants.
- Validate the message content.
- Create an immutable message record.
- Preserve the message timestamp.

Providers can send messages only within their own offer conversations.

Staff members can access conversations according to their assigned permissions.

### 9.3 Message Access

The provider may view messages associated with their own offers.

Staff may view conversations for offers they are authorized to manage.

Users must not be able to access another provider's conversation by changing an offer or conversation identifier.

### 9.4 Messaging Scope

The messaging system is a coordination channel and does not replace telephone calls, in-person meetings, or other communication methods.

Message attachments and advanced messaging capabilities are outside the initial implementation scope unless separately approved.

## 10. Business Services

Business logic must be implemented in services rather than directly in API views or serializers.

### 10.1 OfferService

Responsibilities:

- Create offers.
- Validate offer submission.
- Edit offers before review.
- Record important revisions.
- Cancel eligible offers.
- Validate provider ownership.

### 10.2 OfferReviewService

Responsibilities:

- Start the review process.
- Move offers into coordination.
- Approve offers.
- Reject offers.
- Record staff explanations.
- Apply review-related business rules.

### 10.3 OfferStatusService

Responsibilities:

- Validate status transitions.
- Update offer statuses.
- Create status history records.
- Preserve audit information.
- Enforce atomic status updates.

### 10.4 CategoryService

Responsibilities:

- Manage categories.
- Validate category availability.
- Preserve historical category associations.
- Retrieve category-specific schemas from application definitions.

### 10.5 ConversationService

Responsibilities:

- Create offer conversations.
- Send messages.
- Retrieve conversation history.
- Validate conversation access.
- Enforce sender permissions.

### 10.6 CollaborationService

Responsibilities:

- Record collaboration results.
- Validate required completion information.
- Transition eligible offers to `Completed`.
- Preserve completion history.

## 11. Selectors

Selectors must provide read-only database access and reusable query logic.

Proposed selectors:

### `offers.py`

- Retrieve a user's offers.
- Retrieve offer details.
- Retrieve offers by status.
- Retrieve approved offers.
- Retrieve offer status history.
- Retrieve offer revisions.
- Retrieve offer attachments.

### `categories.py`

- Retrieve active categories.
- Retrieve all categories for staff.
- Retrieve category details.
- Retrieve category-specific schema definitions.

### `conversations.py`

- Retrieve an offer conversation.
- Retrieve conversation messages.
- Retrieve conversations accessible to a staff member.

### `performance.py`

- Calculate total submitted offers.
- Calculate approved offers.
- Calculate rejected offers.
- Calculate started collaborations.
- Calculate completed collaborations.
- Retrieve completed participation history.

Selectors must not implement business mutations.

## 12. Performance Reports

User performance reports must be calculated from actual records owned by Smart Charity.

They must not be manually editable.

The initial statistics include:

- Total submitted offers.
- Number of approved offers.
- Number of rejected offers.
- Number of started collaborations.
- Number of completed collaborations.
- History of activities and completed services.

The calculations must use offer records and their current statuses, together with the recorded completion information.

The module must not maintain manually editable duplicate performance counters.

If caching is introduced later, cached values must be derived from authoritative records and safely invalidated when relevant records change.

## 13. Authentication and Authorization

Authentication is handled by the Accounts module.

Smart Charity must use the shared authentication mechanism.

### 13.1 Provider Permissions

An authenticated user may:

- Create an offer.
- View their own offers.
- View their own offer status history.
- View provider-visible explanations.
- Access their own offer conversations.
- Send messages in their own conversations.
- Edit offers before review starts.
- Cancel offers when permitted.
- View their completed collaboration history.
- View their personal performance reports.

A provider must not be able to:

- View another user's offers.
- Modify another user's offers.
- Access another user's conversation.
- Change an offer status to an administrative status.
- Modify performance statistics directly.
- Access internal staff-only information.

### 13.2 Staff Permissions

Staff permissions must use the platform's shared staff authorization infrastructure.

The initial deployment may assign all required Smart Charity permissions to the existing staff member.

The design must support future separation of permissions, including:

- Offer viewing.
- Offer review.
- Offer status management.
- Conversation access.
- Category management.
- Collaboration result recording.

The presence of `is_staff` alone must not grant unrestricted access to every Smart Charity operation.

Object-level authorization must be applied where necessary.

## 14. API Design

All endpoints must follow the platform's versioned REST API conventions.

Base path:

`/api/v1/smart-charity/`

### 14.1 Provider Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/offers/` | List current user's offers |
| POST | `/offers/` | Submit a new offer |
| GET | `/offers/{id}/` | Retrieve own offer details |
| PATCH | `/offers/{id}/` | Edit an offer before review |
| POST | `/offers/{id}/cancel/` | Cancel an eligible offer |
| GET | `/offers/{id}/history/` | Retrieve offer status history and permitted revisions |
| GET | `/offers/{id}/attachments/` | List own offer attachments |
| POST | `/offers/{id}/attachments/` | Upload an offer attachment |
| GET | `/offers/{id}/conversation/` | Retrieve own conversation |
| GET | `/offers/{id}/messages/` | Retrieve conversation messages |
| POST | `/offers/{id}/messages/` | Send a message |
| GET | `/performance/` | Retrieve personal performance report |

### 14.2 Category Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/categories/` | Retrieve active categories |
| GET | `/categories/{id}/` | Retrieve category details and applicable field definitions |

Category-specific field definitions are returned from application schemas.

They are not created dynamically through the API.

### 14.3 Staff Offer Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/offers/` | List offers with search and filtering |
| GET | `/staff/offers/{id}/` | Retrieve offer details |
| POST | `/staff/offers/{id}/review/` | Start reviewing an offer |
| POST | `/staff/offers/{id}/status/` | Apply an allowed status transition |
| PATCH | `/staff/offers/{id}/` | Make an authorized offer modification |
| GET | `/staff/offers/{id}/history/` | Retrieve complete offer history |
| GET | `/staff/offers/approved/` | Retrieve approved offers awaiting possible collaboration |
| POST | `/staff/offers/{id}/completion/` | Record collaboration completion |

The status endpoint must not allow arbitrary status assignment. It must use the status transition service.

### 14.4 Staff Conversation Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/offers/{id}/conversation/` | Retrieve an offer conversation |
| GET | `/staff/offers/{id}/messages/` | Retrieve conversation messages |
| POST | `/staff/offers/{id}/messages/` | Send a staff message |

### 14.5 Staff Category Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/categories/` | List all categories |
| POST | `/staff/categories/` | Create a category |
| GET | `/staff/categories/{id}/` | Retrieve category details |
| PATCH | `/staff/categories/{id}/` | Update category information |
| POST | `/staff/categories/{id}/activate/` | Activate a category |
| POST | `/staff/categories/{id}/deactivate/` | Deactivate a category |

Staff category endpoints must not provide operations for creating or modifying category-specific field schemas.

### 14.6 API Conventions

All endpoints must:

- Use stable JSON response structures.
- Validate input on the backend.
- Apply object-level permissions.
- Return consistent error codes.
- Use UUID identifiers.
- Support pagination for list endpoints.
- Document request and response structures through OpenAPI.

## 15. Cross-Module Integration

Smart Charity must follow the ownership boundaries already established in the cross-module analysis.

### 15.1 Accounts

- Accounts owns user identity and authentication.
- Smart Charity stores references to offer providers.
- Smart Charity does not create separate user accounts.
- The Volunteer role is not a prerequisite for submitting offers.
- The unified user dashboard may display Smart Charity information through module-owned APIs or approved integration services.

### 15.2 Charity Ecosystem

The Charity Ecosystem module owns organization records and representative relationships.

Smart Charity must not duplicate organization information.

An automatic relationship between organizations and offers is not included in the initial release.

If an organization-related offer workflow is introduced later, its ownership and authorization rules must be explicitly designed.

### 15.3 Reports and Transparency

Smart Charity owns:

- Offers.
- Offer statuses.
- Collaboration completion records.
- Offer-related performance calculations.

Reports and Transparency may retrieve relevant activity information for platform-wide reporting.

It must not create duplicate offer records or independently implement Smart Charity business logic.

### 15.4 Notifications

A separate notification system for offer status changes is outside the initial Smart Charity scope.

Status changes and internal messages must be stored reliably, but SMS or independent status-change notification workflows must not be introduced without an approved requirement.

## 16. Transaction Management and Data Integrity

The following operations require atomic execution:

- Offer creation and conversation creation.
- Offer status updates and status history creation.
- Offer updates and revision creation.
- Collaboration completion record creation and transition to `Completed`.
- Category changes and their associated audit records, where applicable.

The application must prevent inconsistent states such as:

- An offer without its required conversation.
- A completed offer without a completion record.
- A status change without a history record.
- An offer being edited by its provider after review has started.
- An offer using an inactive category during new submission.

Concurrent operations must be handled safely.

For example, if a provider attempts to edit an offer while staff starts reviewing it, the service must ensure that the final result respects the offer's current status and does not permit an unauthorized edit.

Database transactions and appropriate row locking should be used for concurrency-sensitive operations.

## 17. File Management and Security

Offer attachments must follow the platform's general file storage and security policies.

The implementation must:

- Validate file size.
- Validate allowed file types.
- Avoid trusting client-provided MIME types alone.
- Generate safe storage names.
- Prevent unauthorized file access.
- Avoid exposing internal storage paths.
- Apply access checks before file downloads.
- Avoid executing uploaded files.
- Protect stored files from direct public access when they contain private information.

Exact file-size limits and accepted file types remain configuration decisions to be finalized before implementation.

## 18. Error Handling

The application must use consistent error responses.

Expected error categories include:

- `OFFER_NOT_FOUND`
- `CATEGORY_NOT_FOUND`
- `CATEGORY_INACTIVE`
- `INVALID_CATEGORY_DATA`
- `OFFER_ALREADY_UNDER_REVIEW`
- `OFFER_EDIT_NOT_ALLOWED`
- `OFFER_CANCELLATION_NOT_ALLOWED`
- `INVALID_STATUS_TRANSITION`
- `CONVERSATION_NOT_FOUND`
- `MESSAGE_NOT_ALLOWED`
- `COMPLETION_RECORD_REQUIRED`
- `OFFER_ALREADY_COMPLETED`
- `PERMISSION_DENIED`
- `INVALID_ATTACHMENT`

Internal exception details must not be exposed to public API consumers.

Unexpected failures must be logged with sufficient technical context while protecting sensitive information.

## 19. Testing Strategy

Testing must cover unit, integration, API, authorization, and workflow scenarios.

### 19.1 Offer Tests

- Successful offer creation.
- Required field validation.
- Multiple offers from one user.
- Multiple offers within the same category.
- Category-specific field validation.
- Inactive category rejection.
- Optional attachment handling.
- Automatic conversation creation.
- Provider ownership enforcement.

### 19.2 Status Tests

- All permitted status transitions.
- Rejection of invalid transitions.
- Status history creation.
- Provider-visible explanation handling.
- Preservation of previous status history.
- Staff permission enforcement.
- Provider cancellation before review.
- Cancellation coordination after review begins.

### 19.3 Editing Tests

- Provider editing before review.
- Provider editing rejection after review starts.
- Modification requests through conversation.
- Staff modifications after review starts.
- Offer revision creation.
- Prevention of unauthorized modifications.

### 19.4 Messaging Tests

- Conversation uniqueness per offer.
- Provider message submission.
- Staff message submission.
- Conversation access restrictions.
- Prevention of cross-user message access.
- Message history preservation.
- Invalid sender rejection.

### 19.5 Collaboration Tests

- Recording a valid completion.
- Required completion fields.
- Prevention of completion without a completion record.
- Prevention of duplicate completion records.
- Completed offer history.
- Staff permission enforcement.

### 19.6 Category Tests

- Category creation.
- Category editing.
- Activation and deactivation.
- Inactive categories excluded from provider selection.
- Existing offers preserved after deactivation.
- Category schema validation.
- Historical category data preservation.

### 19.7 Performance Tests

- Accurate submitted-offer count.
- Accurate approved-offer count.
- Accurate rejected-offer count.
- Accurate started-collaboration count.
- Accurate completed-collaboration count.
- Statistics derived from authoritative records.
- Prevention of direct user modification of statistics.

### 19.8 Security Tests

- Providers cannot access other users' offers.
- Providers cannot access other users' conversations.
- Providers cannot perform staff-only operations.
- Staff permissions are enforced.
- Unauthorized attachment access is rejected.
- Internal staff information is not exposed to providers.

## 20. Implementation Order

The recommended implementation sequence is:

1. Create the Smart Charity Django application and initial configuration.
2. Implement category models and fixed category-specific schemas.
3. Implement offer models and submission services.
4. Implement offer attachments.
5. Implement status management and history.
6. Implement offer editing and revision tracking.
7. Implement internal conversations and messaging.
8. Implement staff review operations.
9. Implement collaboration completion records.
10. Implement user performance selectors and APIs.
11. Implement staff and provider API endpoints.
12. Complete automated tests and authorization checks.
13. Integrate the module with Accounts and Reports and Transparency through approved interfaces.

This sequence is an implementation guide and does not change the module boundaries or priorities defined in the product backlog.

## 21. Design Constraints and Decisions

The following decisions must be maintained during implementation:

1. Smart Charity is an independent Django application within the Modular Monolith.
2. The module owns non-financial contribution offers and their workflows.
3. Any registered user may submit offers without requiring the Volunteer role.
4. Each offer has its own independent status and history.
5. Offers are not publicly published in the initial release.
6. Category-specific fields are defined in application code.
7. Staff can manage categories but cannot manage category-specific field definitions.
8. Offer descriptions are required and remain the primary explanation of the contribution.
9. Providers can edit offers only before staff review starts.
10. After review starts, modification requests are handled through the offer conversation.
11. Each offer has exactly one independent conversation.
12. Offer status changes must be recorded in history.
13. Approved offers do not imply immediate or guaranteed utilization.
14. Collaboration completion information is required before an offer can become completed.
15. User performance statistics are calculated from actual platform records.
16. Beneficiary families do not have accounts or direct access.
17. No automatic matching between offers and organizational needs is included.
18. No independent status-change notification system is included in the initial release.
19. Authentication and user identity are owned by Accounts.
20. Organization information is owned by Charity Ecosystem.

## 22. Completion Criteria

The Smart Charity backend design is considered ready for implementation when:

- The database models and relationships are clearly defined.
- Offer submission and validation rules are implementable.
- Category-specific schemas are separated from staff-managed categories.
- Offer status transitions are explicitly defined.
- Status history and offer revisions are preserved.
- Offer editing and cancellation restrictions are enforced.
- Internal messaging is isolated per offer.
- Collaboration completion requirements are enforced.
- Provider and staff permissions are clearly separated.
- User performance reports are derived from authoritative records.
- File access follows platform security requirements.
- Cross-module integration follows the approved architecture.
- API endpoints and responsibilities are documented.
- Automated tests cover the main business and security rules.

**End of Document**
