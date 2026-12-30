

# Charity Ecosystem Backend Technical Design
## BaHam Charity Platform

**Module:** Charity Ecosystem
**Document Type:** Backend Technical Design
**Status:** Initial Technical Design
**Implementation Status:** Not Started

---

## 1. Purpose and Scope

This document defines the backend technical design of the Charity Ecosystem module.

It translates the approved module requirements into implementation-level decisions, including:

- Django application structure.
- Database models and relationships.
- Organization registration workflow.
- Organization correction workflow.
- Representative change workflow.
- Organization publication and lifecycle management.
- Geographic and activity reference data.
- API endpoints.
- Authorization and privacy enforcement.
- Cross-module integration.
- Transaction management.
- Testing strategy.

The module is implemented as an independent Django application within the existing Modular Monolith architecture.

Requirements and business rules already defined in `docs/modules/charity-ecosystem.md` are not repeated here unless needed to explain a technical decision.

---

## 2. Application Structure

The Django application will be located at:

`backend/apps/charity_ecosystem/`

Proposed structure:

```text
charity_ecosystem/
├── __init__.py
├── apps.py
├── admin.py
├── models/
│   ├── __init__.py
│   ├── organization.py
│   ├── registration.py
│   ├── correction.py
│   ├── representative.py
│   ├── reference_data.py
│   ├── media.py
│   ├── history.py
│   └── audit.py
├── services/
│   ├── __init__.py
│   ├── registration.py
│   ├── correction.py
│   ├── representative.py
│   ├── organization.py
│   └── reference_data.py
├── selectors/
│   ├── __init__.py
│   ├── organizations.py
│   ├── requests.py
│   └── reference_data.py
├── api/
│   ├── __init__.py
│   ├── serializers/
│   ├── views/
│   ├── permissions.py
│   ├── filters.py
│   └── urls.py
├── permissions.py
├── constants.py
├── exceptions.py
├── validators.py
├── tasks.py
├── tests/
│   ├── test_models.py
│   ├── test_registration.py
│   ├── test_correction.py
│   ├── test_representative.py
│   ├── test_organization.py
│   ├── test_permissions.py
│   ├── test_api.py
│   └── test_concurrency.py
└── migrations/
```

### 2.1. Application Responsibilities

- `models`: Database models and their basic constraints.
- `services`: Business operations and state transitions.
- `selectors`: Read-only queries and data retrieval.
- `api`: REST endpoints, serializers, filters, and API permissions.
- `permissions.py`: Module-specific authorization rules.
- `validators.py`: Validation rules shared by models and services.
- `constants.py`: Statuses, request types, and other fixed values.
- `tasks.py`: Background tasks, if required by file processing or notification infrastructure.
- `tests`: Automated tests.

Business operations must not be implemented directly inside API views or serializers.

---

## 3. Database Design Overview

The module uses PostgreSQL as its database.

The proposed models are:

| Model | Responsibility |
|---|---|
| `Organization` | Approved organization profile |
| `OrganizationRepresentativeAssignment` | Historical relationship between organizations and representatives |
| `OrganizationRegistrationRequest` | Initial organization registration requests |
| `OrganizationCorrectionRequest` | Proposed organization information changes |
| `RepresentativeChangeRequest` | Requests to change an organization's representative |
| `ActivityCategory` | Organization activity categories |
| `GeographicArea` | Standardized geographic reference data |
| `OrganizationActivity` | Organization-to-category relationship |
| `OrganizationCoverage` | Organization geographic coverage |
| `OrganizationMedia` | Approved organization logo and public images |
| `RequestAttachment` | Private documents and evidence attached to requests |
| `RegistrationRequestStatusHistory` | Registration request status history |
| `CorrectionRequestStatusHistory` | Correction request status history |
| `RepresentativeChangeStatusHistory` | Representative change status history |
| `OrganizationStatusHistory` | Organization lifecycle history |
| `OrganizationAuditEvent` | Important administrative and organizational events |

The database must preserve historical information and enforce important business constraints at the database level whenever possible.

---

## 4. Organization Model

### 4.1. Organization

The `Organization` model represents an approved organization profile.

A registration request does not automatically create a public organization record. The organization record is created when the registration request is approved.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `name` | CharField | Organization name |
| `organization_type` | CharField | Charity or Jihadi organization |
| `description` | TextField | Description and objectives |
| `registered_address` | TextField | Private administrative address |
| `public_address` | TextField, nullable | Approved public address |
| `internal_phone` | CharField | Private contact number |
| `public_phone` | CharField, nullable | Approved public contact number |
| `status` | CharField | Organization lifecycle status |
| `published_at` | DateTimeField | Initial publication timestamp |
| `created_at` | DateTimeField | Record creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

The organization model must not contain a direct personal-account field as the sole representation of its representative relationship. Representative relationships are stored separately.

### 4.2. Organization Status

Suggested values:

- `ACTIVE`
- `DEACTIVATED`
- `ARCHIVED`

A pending organization is not stored as an organization profile. Pending registration information belongs to the registration request.

This separation prevents incomplete or rejected registrations from appearing as organization profiles.

### 4.3. Public Information and Administrative Information

The organization model stores both approved public information and private administrative information.

The API must never serialize the complete model directly for public use.

Separate serializers must be provided for:

- Public organization profiles.
- Representative organization management.
- Staff organization management.

Public serializers must explicitly expose only approved public fields.

Administrative fields must never be included through generic model serialization.

---

## 5. Organization Registration

### 5.1. OrganizationRegistrationRequest

This model stores a submitted organization registration request.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `submitted_by` | ForeignKey(User) | Submitting representative |
| `status` | CharField | Request status |
| `submitted_data` | JSONField | Submitted organization information snapshot |
| `schema_version` | PositiveSmallIntegerField | Payload schema version |
| `reviewed_by` | ForeignKey(User), nullable | Staff reviewer |
| `reviewed_at` | DateTimeField, nullable | Final review timestamp |
| `decision_note` | TextField, nullable | Rejection or decision explanation |
| `approved_organization` | OneToOneField(Organization), nullable | Organization created after approval |
| `created_at` | DateTimeField | Creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

### 5.2. Why Submitted Information Is Stored as a Snapshot

Registration information is stored as a structured JSON snapshot rather than directly modifying an organization profile before approval.

This approach provides:

- Preservation of the exact submitted information.
- Separation between unapproved and published data.
- Easier review of submitted information.
- Preservation of rejected requests.
- A clear basis for creating the approved organization profile.

The JSON structure must be validated by a dedicated serializer and validator.

The `schema_version` field allows the submitted data format to evolve without making historical requests unreadable.

JSON snapshots must not replace normalized database relationships after approval. Activity categories and geographic coverage must be converted into their corresponding relational records when the organization is created.

### 5.3. Registration Request Constraints

The following database constraints and service validations are required:

- A representative must not have more than one pending registration request.
- A user with an active representative assignment must not submit another registration request.
- A registration request must have a valid submitting user.
- An approved request must reference exactly one created organization.
- A rejected request must not create an organization profile.
- A new registration request after rejection must be a new record.

A conditional unique constraint should prevent multiple pending requests for the same submitting user.

Example:

```python
models.UniqueConstraint(
    fields=["submitted_by"],
    condition=models.Q(
        status__in=["PENDING_REVIEW", "AWAITING_INFORMATION"]
    ),
    name="unique_pending_registration_per_user",
)
```

The exact implementation must use the final status constants rather than hardcoded strings.

### 5.4. Registration Approval

Registration approval must be handled through a service operation.

The operation must:

1. Lock the registration request.
2. Confirm that the request is eligible for approval.
3. Validate that the submitting user is still eligible to represent an organization.
4. Validate the submitted information.
5. Create the organization record.
6. Create activity and geographic relationships.
7. Create the initial representative assignment.
8. Associate the approved organization with the registration request.
9. Update the request status.
10. Record the status history and audit event.
11. Commit all changes in one database transaction.

If any required operation fails, the entire approval operation must roll back.

### 5.5. Registration Rejection

Rejection must:

- Require a non-empty explanation.
- Record the reviewing staff member.
- Record the decision timestamp.
- Preserve the submitted information.
- Preserve the request's status history.
- Avoid creating an organization profile.

A rejected registration request is not modified into a new registration attempt.

The representative submits a new request, which creates a new record.

### 5.6. Additional Information Requests

When staff request additional information:

- The request status becomes `AWAITING_INFORMATION`.
- The request and its current submitted snapshot remain preserved.
- The representative can submit the requested information.
- The updated information is stored as a new request revision or immutable submission snapshot.
- The request returns to `PENDING_REVIEW`.
- The status history records both transitions.

The system must preserve previous submissions rather than silently replacing them.

---

## 6. Organization Correction Requests

### 6.1. OrganizationCorrectionRequest

This model stores proposed changes to an existing organization profile.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `organization` | ForeignKey(Organization) | Target organization |
| `submitted_by` | ForeignKey(User) | Submitting representative |
| `status` | CharField | Request status |
| `proposed_data` | JSONField | Complete proposed profile snapshot |
| `schema_version` | PositiveSmallIntegerField | Payload schema version |
| `reviewed_by` | ForeignKey(User), nullable | Staff reviewer |
| `reviewed_at` | DateTimeField, nullable | Final review timestamp |
| `decision_note` | TextField, nullable | Review explanation |
| `created_at` | DateTimeField | Creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

### 6.2. Full Snapshot Strategy

A correction request must store a complete proposed organization profile snapshot rather than only the changed fields.

This approach makes it possible to:

- Review the entire proposed profile.
- Compare the proposal with the currently published profile.
- Preserve the exact information submitted for review.
- Apply the approved version consistently.
- Keep rejected changes separate from published information.

The snapshot must include references to the selected activity categories and geographic areas.

The system must validate these references before accepting the request.

### 6.3. Correction Submission

The service must verify:

- The organization exists.
- The organization is eligible for correction.
- The authenticated user is its active representative.
- No other correction request is currently pending for the organization.
- The submitted snapshot is valid.
- Selected reference data is valid.

A conditional unique constraint must prevent more than one pending correction request for the same organization.

### 6.4. Correction Approval

Approval must be atomic.

The operation must:

1. Lock the correction request and organization.
2. Verify that the request is still pending.
3. Verify that the reviewer has permission.
4. Validate the proposed snapshot.
5. Apply the approved fields to the organization.
6. Update activity category relationships.
7. Update geographic coverage relationships.
8. Update approved public media references.
9. Update request status.
10. Record status history and an audit event.

The previously published profile must remain available until the approval transaction completes successfully.

### 6.5. Correction Rejection

Rejection must not modify the organization profile.

The system must preserve:

- The previous approved organization information.
- The rejected proposal.
- The reviewer's decision.
- The rejection explanation.
- The request status history.

### 6.6. Preventing Stale Updates

A correction request may become outdated if another administrative operation changes the organization before the request is approved.

The request should therefore store the organization's version at submission time.

Suggested field:

`base_organization_version`

The organization model should include an integer version field that increases whenever its approved profile changes.

Before approval, the service must compare the stored version with the current organization version.

If they differ, approval must be blocked until the proposal is reviewed and reconciled with the latest organization information.

This prevents an older proposal from silently overwriting newer approved data.

---

## 7. Representative Management

### 7.1. OrganizationRepresentativeAssignment

This model represents the historical relationship between an organization and a user.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `organization` | ForeignKey(Organization) | Organization |
| `user` | ForeignKey(User) | Representative account |
| `started_at` | DateTimeField | Assignment start |
| `ended_at` | DateTimeField, nullable | Assignment end |
| `assigned_by` | ForeignKey(User), nullable | Staff member responsible |
| `created_at` | DateTimeField | Record creation timestamp |

An active assignment is identified by:

`ended_at IS NULL`

The assignment record must not be deleted when a representative changes.

### 7.2. Database Constraints

The initial release requires:

- One active representative per organization.
- One active organization assignment per user.

PostgreSQL conditional unique constraints should enforce both rules.

Example:

```python
models.UniqueConstraint(
    fields=["organization"],
    condition=models.Q(ended_at__isnull=True),
    name="unique_active_organization_representative",
)
```

And:

```python
models.UniqueConstraint(
    fields=["user"],
    condition=models.Q(ended_at__isnull=True),
    name="unique_active_organization_for_user",
)
```

These constraints prevent concurrent operations from creating conflicting active assignments.

### 7.3. Representative Change Request

The `RepresentativeChangeRequest` model stores a formal request to change an organization's representative.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `organization` | ForeignKey(Organization) | Target organization |
| `current_assignment` | ForeignKey(OrganizationRepresentativeAssignment) | Current assignment |
| `proposed_user` | ForeignKey(User) | Proposed representative |
| `submitted_by` | ForeignKey(User) | Request initiator |
| `status` | CharField | Request status |
| `decision_note` | TextField, nullable | Decision explanation |
| `reviewed_by` | ForeignKey(User), nullable | Reviewing staff member |
| `reviewed_at` | DateTimeField, nullable | Decision timestamp |
| `created_at` | DateTimeField | Creation timestamp |

Supporting documents are stored through `RequestAttachment`.

### 7.4. Representative Change Approval

Approval must:

1. Lock the request.
2. Lock the organization.
3. Verify that the request is pending.
4. Verify that the current assignment is still active.
5. Verify that the proposed user account exists and is eligible.
6. Verify that the proposed user does not already represent another organization.
7. End the previous representative assignment.
8. Create a new representative assignment.
9. Update the request status.
10. Record status history and audit events.

All operations must occur in a single transaction.

If any validation or database constraint fails, the previous representative assignment must remain unchanged.

### 7.5. Representative Account Status Changes

The Charity Ecosystem module must not assume that an organization is deleted or archived when its representative account becomes deactivated, blocked, or deleted.

Account status belongs to Accounts.

The module must check the representative's current account eligibility when authorizing organization operations.

When an account status change affects an active representative relationship, the organization must be flagged for administrative attention.

A suitable integration event can be consumed by Charity Ecosystem to identify affected organizations.

The organization record and assignment history must remain intact.

The detailed operational procedure for an unavailable representative remains subject to the administrative policy.

---

## 8. Reference Data

### 8.1. ActivityCategory

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `name` | CharField | Category name |
| `description` | TextField, blank | Category description |
| `is_active` | BooleanField | Selection availability |
| `sort_order` | PositiveIntegerField | Display ordering |
| `created_at` | DateTimeField | Creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

Deactivation must not delete existing organization-category relationships.

Inactive categories must not be available for new representative submissions.

Historical requests must preserve the category references and their submitted labels where necessary.

### 8.2. OrganizationActivity

This model links organizations to activity categories.

Suggested fields:

- `id`
- `organization`
- `category`
- `created_at`

A unique constraint must prevent duplicate category assignments for the same organization.

### 8.3. GeographicArea

Geographic reference data should use a hierarchical model to support future expansion beyond Shiraz.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `name` | CharField | Area name |
| `area_type` | CharField | Province, city, district, or neighborhood |
| `parent` | ForeignKey(self), nullable | Parent geographic area |
| `is_active` | BooleanField | Selection availability |
| `sort_order` | PositiveIntegerField | Display ordering |
| `created_at` | DateTimeField | Creation timestamp |
| `updated_at` | DateTimeField | Last update timestamp |

The hierarchy must be validated by the service layer.

For example, a neighborhood must belong to a valid district, and a district must belong to a valid city.

The initial data set will contain the approved geographic areas of Shiraz.

### 8.4. OrganizationCoverage

This model links an organization to its geographic coverage.

Suggested fields:

- `id`
- `organization`
- `geographic_area`
- `created_at`

A unique constraint must prevent duplicate coverage records.

The service must prevent invalid or redundant selections, such as selecting both a district and one of its neighborhoods when the chosen coverage representation would duplicate the same geographic scope.

### 8.5. Reference Data Deactivation

Reference data must be deactivated rather than physically deleted when historical records depend on it.

Deactivation must not silently remove associations from organizations or historical requests.

Reference data management must be permission-controlled.

---

## 9. Media and Supporting Documents

### 9.1. OrganizationMedia

This model stores approved organization media.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `organization` | ForeignKey(Organization) | Organization |
| `file` | FileField | Stored media |
| `media_type` | CharField | Logo or image |
| `sort_order` | PositiveIntegerField | Display order |
| `created_at` | DateTimeField | Creation timestamp |

Public media must only become accessible after approval.

### 9.2. RequestAttachment

This model stores files submitted with registration, correction, and representative-change requests.

Suggested fields:

- `id`
- `registration_request`, nullable
- `correction_request`, nullable
- `representative_change_request`, nullable
- `uploaded_by`
- `file`
- `original_filename`
- `content_type`
- `file_size`
- `created_at`

Exactly one request relationship must be populated for each attachment.

This rule must be validated by the model and enforced through a database check constraint where supported.

### 9.3. File Security

Supporting documents must use private storage.

Requirements:

- Public URLs must not expose private documents.
- File access must be authorized on the backend.
- File type and size must be validated.
- Original filenames must not be trusted as storage paths.
- Files must be stored under generated identifiers.
- Uploads must be scanned for malicious content where infrastructure supports it.
- Public media and private verification documents must use separate access policies.
- File deletion must respect retention and audit requirements.

The module must use the platform's shared file-storage infrastructure rather than creating an independent storage implementation.

---

## 10. Request History and Audit Events

### 10.1. Status History Models

Separate status history models are recommended for the three request types:

- `RegistrationRequestStatusHistory`
- `CorrectionRequestStatusHistory`
- `RepresentativeChangeStatusHistory`

Suggested common fields:

- `id`
- `request`
- `old_status`
- `new_status`
- `actor`
- `note`
- `created_at`

Status history records must be append-only.

Existing history records must not be edited or deleted through normal application operations.

### 10.2. OrganizationStatusHistory

This model records lifecycle changes to organization profiles.

Suggested fields:

- `id`
- `organization`
- `old_status`
- `new_status`
- `actor`
- `reason`
- `created_at`

A reason is required for deactivation and archiving.

Reactivation must also record its reason.

### 10.3. OrganizationAuditEvent

This model records important events that are not fully represented by request status history.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| `id` | UUID | Primary key |
| `organization` | ForeignKey, nullable | Related organization |
| `actor` | ForeignKey(User), nullable | User responsible |
| `event_type` | CharField | Event identifier |
| `target_type` | CharField | Related record type |
| `target_id` | UUID, nullable | Related record identifier |
| `metadata` | JSONField | Non-sensitive event details |
| `created_at` | DateTimeField | Event timestamp |

Examples:

- Organization approved.
- Organization deactivated.
- Organization reactivated.
- Organization archived.
- Representative assignment created.
- Representative assignment ended.
- Public profile updated.

Audit records must not contain passwords, authentication tokens, private file contents, or unnecessary personal information.

Audit events are append-only.

---

## 11. Business Services

Business operations must be implemented in service classes or functions.

Suggested services:

| Service | Responsibility |
|---|---|
| `submit_registration_request` | Create registration request |
| `request_registration_information` | Request additional information |
| `submit_registration_response` | Submit requested information |
| `approve_registration_request` | Approve and create organization |
| `reject_registration_request` | Reject registration |
| `submit_correction_request` | Create correction request |
| `request_correction_information` | Request additional information |
| `approve_correction_request` | Apply approved changes |
| `reject_correction_request` | Reject proposed changes |
| `submit_representative_change_request` | Create representative change request |
| `approve_representative_change` | Change active representative |
| `reject_representative_change` | Reject representative change |
| `deactivate_organization` | Deactivate organization |
| `reactivate_organization` | Reactivate organization |
| `archive_organization` | Archive organization |
| `create_activity_category` | Create category |
| `update_activity_category` | Update category |
| `deactivate_activity_category` | Deactivate category |
| `manage_geographic_area` | Manage geographic reference data |

Each service must:

- Validate business rules.
- Check relevant permissions.
- Use transactions where multiple records are affected.
- Record required history and audit events.
- Raise defined domain exceptions.
- Avoid directly implementing HTTP response behavior.

---

## 12. Selectors and Read Operations

Read-only operations must be implemented through selectors.

Suggested selectors:

- `get_public_organization_list`
- `get_public_organization_detail`
- `search_public_organizations`
- `get_representative_organization`
- `get_representative_request_history`
- `get_registration_request_detail`
- `get_correction_request_detail`
- `get_representative_change_request_detail`
- `get_pending_registration_requests`
- `get_pending_correction_requests`
- `get_pending_representative_change_requests`
- `get_staff_organization_list`
- `get_organization_history`
- `get_active_activity_categories`
- `get_active_geographic_areas`

Public selectors must return only active organizations.

Staff selectors must support filtering by organization status and request status.

Representative selectors must restrict data to the authenticated user's authorized organization and requests.

---

## 13. API Design

All endpoints must follow the platform's common REST API conventions.

Suggested base path:

`/api/v1/charity-ecosystem/`

### 13.1. Public Organization Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/organizations/` | List active organizations |
| GET | `/organizations/{id}/` | Retrieve public organization profile |
| GET | `/activity-categories/` | List active categories |
| GET | `/geographic-areas/` | Retrieve geographic reference data |

Supported organization filters:

- Search by name.
- Organization type.
- Activity category.
- Geographic coverage.

Pagination must be enabled.

### 13.2. Representative Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/representative/registrations/` | Submit registration request |
| GET | `/representative/registrations/current/` | Retrieve current registration request |
| GET | `/representative/registrations/history/` | Retrieve registration history |
| POST | `/representative/registrations/{id}/response/` | Respond to information request |
| POST | `/representative/corrections/` | Submit correction request |
| GET | `/representative/corrections/current/` | Retrieve current correction request |
| GET | `/representative/corrections/history/` | Retrieve correction history |
| POST | `/representative/corrections/{id}/response/` | Respond to correction information request |
| POST | `/representative/change-requests/` | Submit representative change request |
| GET | `/representative/change-requests/` | List representative change requests |
| GET | `/representative/organization/` | Retrieve the representative's organization |

The backend must derive the submitting user from the authenticated request.

The client must not be allowed to submit another user's identity as the request owner.

### 13.3. Staff Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/registrations/` | List registration requests |
| GET | `/staff/registrations/{id}/` | Retrieve registration request |
| POST | `/staff/registrations/{id}/request-information/` | Request additional information |
| POST | `/staff/registrations/{id}/approve/` | Approve registration |
| POST | `/staff/registrations/{id}/reject/` | Reject registration |
| GET | `/staff/corrections/` | List correction requests |
| GET | `/staff/corrections/{id}/` | Retrieve correction request |
| POST | `/staff/corrections/{id}/request-information/` | Request additional information |
| POST | `/staff/corrections/{id}/approve/` | Approve correction |
| POST | `/staff/corrections/{id}/reject/` | Reject correction |
| GET | `/staff/representative-changes/` | List representative change requests |
| POST | `/staff/representative-changes/{id}/approve/` | Approve representative change |
| POST | `/staff/representative-changes/{id}/reject/` | Reject representative change |
| GET | `/staff/organizations/` | List organization profiles |
| POST | `/staff/organizations/{id}/deactivate/` | Deactivate organization |
| POST | `/staff/organizations/{id}/reactivate/` | Reactivate organization |
| POST | `/staff/organizations/{id}/archive/` | Archive organization |
| GET | `/staff/organizations/{id}/history/` | Retrieve organization history |

### 13.4. Reference Data Management Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/activity-categories/` | List categories |
| POST | `/staff/activity-categories/` | Create category |
| PATCH | `/staff/activity-categories/{id}/` | Update category |
| POST | `/staff/activity-categories/{id}/deactivate/` | Deactivate category |
| GET | `/staff/geographic-areas/` | List geographic areas |
| POST | `/staff/geographic-areas/` | Create geographic area |
| PATCH | `/staff/geographic-areas/{id}/` | Update geographic area |
| POST | `/staff/geographic-areas/{id}/deactivate/` | Deactivate geographic area |

### 13.5. API Design Rules

- Use dedicated serializers for public, representative, and staff operations.
- Do not expose private fields through public serializers.
- Use UUIDs as public resource identifiers.
- Use pagination for list endpoints.
- Validate uploaded files independently of ordinary text fields.
- Use explicit action endpoints for approval, rejection, deactivation, and other state transitions.
- Do not allow arbitrary status updates through generic PATCH endpoints.
- Return consistent validation and permission error formats.
- Enforce authorization on the backend, regardless of frontend visibility.

---

## 14. Authentication and Authorization

### 14.1. Authentication

Authentication is handled by the Accounts module.

The Charity Ecosystem module must use the authenticated user supplied by the platform authentication layer.

It must not implement an independent authentication system.

### 14.2. Representative Authorization

Organization-specific access must be based on the active `OrganizationRepresentativeAssignment`.

The existence of the general Organization Representative public role alone is not sufficient to access a specific organization's private data.

The backend must verify:

- The user is authenticated.
- The user has the relevant active representative assignment.
- The organization is associated with that assignment.
- The account is currently eligible to perform the requested operation.

### 14.3. Staff Authorization

Staff access must use the platform's staff permission infrastructure.

The module must define granular permissions for operations such as:

- View registration requests.
- Review registration requests.
- Approve or reject registrations.
- Review correction requests.
- Approve or reject corrections.
- Review representative changes.
- Manage organization profiles.
- Manage activity categories.
- Manage geographic data.
- View audit history.

The module must not use `is_staff` alone as sufficient authorization for every staff operation.

### 14.4. Object-Level Authorization

Every organization and request endpoint must enforce object-level authorization.

Changing an ID in a URL must not allow a representative to access another organization's requests, documents, or private information.

---

## 15. Cross-Module Integration

### 15.1. Accounts Integration

Accounts owns:

- User identity.
- Authentication.
- User account status.
- Public roles.
- Staff permissions.

Charity Ecosystem owns:

- Organization records.
- Representative assignments.
- Registration and correction requests.
- Organization lifecycle.

The relationship between an organization and its active representative is owned by Charity Ecosystem.

The module must not duplicate user profile information.

### 15.2. Representative Role and Assignment

The Organization Representative role and the active organization assignment are different concepts.

The public role identifies a user's platform capability.

The assignment identifies the organization that the user is currently authorized to represent.

Organization-specific authorization must rely on the assignment.

Any role-related synchronization must use the Accounts module's service interface rather than directly modifying Accounts-owned tables.

### 15.3. Account Status Integration

When a representative account becomes blocked, deactivated, or deleted, the Accounts module remains the owner of that account operation.

Charity Ecosystem must preserve the organization and assignment history.

The integration should provide an event or service notification so affected organizations can be identified for administrative review.

### 15.4. Reports and Transparency Integration

Reports and Transparency may retrieve approved public organization information.

Charity Ecosystem must expose only the required approved organization data.

Reports must not access private verification documents or internal organization contact information through public organization interfaces.

### 15.5. Smart Charity Integration

Smart Charity owns its offer and coordination workflows.

Charity Ecosystem must not create offers or collaboration records automatically.

If a future feature requires an organization reference, it must use the organization's identifier rather than duplicating the organization profile.

### 15.6. Cooperative Integration

Cooperative owns its own statistics and activity reports.

Charity Ecosystem does not manage cooperative reporting data.

### 15.7. Integration Rules

- Cross-module operations must use documented service interfaces or domain events.
- Direct access to another module's internal models is prohibited.
- A module must not modify another module's owned tables directly.
- Cross-module identifiers must be stable and use UUIDs.
- Event consumers must be idempotent.
- Integration failures must not silently corrupt organization data.

---

## 16. Transaction Management and Data Integrity

### 16.1. Transaction Boundaries

The following operations require database transactions:

- Registration approval.
- Correction approval.
- Representative change approval.
- Organization deactivation.
- Organization reactivation.
- Organization archiving.
- Any operation that modifies multiple organization relationships.

### 16.2. Concurrent Request Handling

The system must prevent concurrent staff actions from approving or rejecting the same request inconsistently.

Use:

- `transaction.atomic()`
- `select_for_update()`
- Conditional unique constraints.
- Explicit state validation.

The request and related organization records must be locked before executing sensitive transitions.

### 16.3. Idempotency

State-transition endpoints must not execute the same operation twice.

If a request has already reached a final state, another approval or rejection attempt must return a controlled conflict response.

Repeated submissions must not create duplicate organizations or representative assignments.

### 16.4. Database Integrity

Important business rules must be enforced at more than one level when appropriate:

- Service-layer validation for understandable business errors.
- Database constraints for race-condition protection.
- Foreign keys for relationship integrity.
- Check constraints for valid field combinations.

Application-level validation alone is insufficient for critical uniqueness requirements.

---

## 17. File Processing and Data Privacy

### 17.1. Upload Lifecycle

Files submitted with requests must remain private during review.

After approval, only explicitly approved media may become publicly accessible.

The system must not automatically publish every attachment belonging to an approved request.

### 17.2. File Access

Private file downloads must pass backend authorization checks.

The system must verify whether the requester is:

- The authorized representative of the related organization or request.
- An authorized staff member with the relevant permission.

### 17.3. Data Privacy

The module must distinguish:

- Public organization profile information.
- Internal organization information.
- Supporting verification documents.
- Staff-only review notes.

Private information must not be included in public API responses, search indexes, or public media metadata.

---

## 18. Error Handling

The module should define domain-specific exceptions.

Suggested exceptions:

- `RegistrationRequestNotFound`
- `RegistrationRequestNotPending`
- `RegistrationAlreadyPending`
- `OrganizationAlreadyAssigned`
- `CorrectionRequestNotFound`
- `CorrectionRequestAlreadyPending`
- `StaleOrganizationCorrection`
- `RepresentativeChangeNotAllowed`
- `RepresentativeAlreadyAssigned`
- `OrganizationNotActive`
- `OrganizationCannotBeArchived`
- `InvalidGeographicSelection`
- `InactiveActivityCategory`
- `UnauthorizedOrganizationAccess`

API views must translate these exceptions into consistent HTTP responses.

Suggested status codes:

| Situation | HTTP Status |
|---|---|
| Invalid input | 400 |
| Unauthenticated request | 401 |
| Unauthorized operation | 403 |
| Resource not found | 404 |
| Duplicate or conflicting state | 409 |
| Successful creation | 201 |
| Successful operation | 200 or 204 |

Error responses must not reveal private organization information or internal implementation details.

---

## 19. Testing Strategy

### 19.1. Model Tests

Test:

- Required fields.
- Foreign-key relationships.
- Conditional uniqueness constraints.
- Active representative assignment constraints.
- Valid status values.
- Reference data relationships.
- Attachment relationship integrity.

### 19.2. Registration Tests

Test:

- Successful registration submission.
- Duplicate pending registration prevention.
- Registration approval.
- Registration rejection.
- Additional information requests.
- New registration after rejection.
- Prevention of organization creation before approval.
- Preservation of request history.

### 19.3. Correction Tests

Test:

- Correction submission by the active representative.
- Rejection of unauthorized submissions.
- Prevention of multiple pending correction requests.
- Successful correction approval.
- Rejection without modifying the published organization.
- Preservation of previous information.
- Stale version detection.

### 19.4. Representative Tests

Test:

- Representative change submission.
- Approval and assignment replacement.
- Rejection without changing the current assignment.
- Prevention of multiple active representatives.
- Prevention of one user representing multiple organizations.
- Handling of inactive or blocked user accounts.
- Preservation of previous assignments.

### 19.5. Organization Lifecycle Tests

Test:

- Deactivation.
- Reactivation.
- Archiving.
- Reason validation.
- Public visibility changes.
- Historical data preservation.

### 19.6. Security Tests

Test:

- Public API does not expose private fields.
- Supporting documents cannot be accessed publicly.
- Representatives cannot access other organizations.
- Unauthorized staff cannot perform restricted operations.
- Archived and deactivated organizations are excluded from public listings.
- File access requires proper authorization.

### 19.7. Concurrency Tests

Concurrency-sensitive operations must be tested using PostgreSQL and Django `TransactionTestCase`.

Tests must verify:

- Simultaneous registration submissions.
- Simultaneous correction submissions.
- Simultaneous representative-change approvals.
- Simultaneous approval and rejection attempts.
- Database uniqueness constraints under concurrent operations.

SQLite-only tests are not sufficient for validating PostgreSQL locking behavior.

---

## 20. Implementation Order

Recommended implementation sequence:

1. Application setup and module configuration.
2. Activity category and geographic reference models.
3. Organization model and representative assignment model.
4. Registration request models and status history.
5. Registration submission and review services.
6. Registration approval and organization creation.
7. Organization correction request models and services.
8. Representative change request models and services.
9. Organization lifecycle operations.
10. Media and supporting document handling.
11. Public organization directory and search.
12. Representative API endpoints.
13. Staff API endpoints.
14. Permissions and cross-module integration.
15. Automated tests and concurrency verification.

Implementation should follow the approved backend development guidelines and the module boundaries defined in the architecture documentation.

---

## 21. Design Constraints and Decisions

The following technical decisions apply to the initial implementation:

1. The module is a separate Django application.
2. Organization records are created only after successful registration approval.
3. Registration requests preserve submitted information independently from organization profiles.
4. Correction requests use complete proposed profile snapshots.
5. Organization representatives are stored as historical assignments.
6. Active representative uniqueness is enforced by PostgreSQL conditional constraints.
7. Organization status is independent of representative account status.
8. Reference data is deactivated rather than physically deleted when historical records depend on it.
9. Private supporting documents are stored separately from public organization media.
10. Request status histories and organization audit events are append-only.
11. Public organization APIs use dedicated serializers.
12. Approval and representative-change operations are atomic.
13. Cross-module operations use service interfaces or domain events.
14. Organization profile changes must not silently overwrite newer approved information.
15. Public organization visibility depends on the organization's approved and active status.

---

## 22. Open Technical and Operational Decisions

The following details require confirmation or a separate operational policy before the relevant implementation begins:

1. Exact organization verification criteria for each organization type.
2. Exact supporting documents required for representative changes.
3. Whether a proposed new representative must explicitly accept the assignment before staff approval.
4. Who may initiate a representative change when the current representative is unavailable.
5. Detailed notification events and delivery preferences.
6. Data-retention periods for private supporting documents and historical requests.
7. Exact rules for reactivating archived organizations, if reactivation is ever permitted.
8. Final geographic reference data for Shiraz.
9. Final list of initial organization activity categories.
10. Exact staff permission assignments.

These unresolved matters must not be silently converted into implementation assumptions.

---

## 23. Completion Criteria

The Charity Ecosystem backend implementation will be considered complete when:

- Organization registration and approval work correctly.
- Registration history is preserved.
- Correction requests do not change published data before approval.
- Approved corrections are applied atomically.
- Representative changes preserve assignment history.
- Organization lifecycle operations are auditable.
- Public organization information is separated from private information.
- Public search and filtering return only eligible organizations.
- Private files are protected by backend authorization.
- Cross-module boundaries are respected.
- Concurrency and permission tests pass.
- The implementation follows the backend development guidelines.

---

**End of Charity Ecosystem Backend Technical Design**
