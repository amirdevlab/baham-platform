# Cooperative Module — Backend Technical Design

**Project:** BaHam Charity Platform
**Module:** Cooperative
**Document Type:** Backend Technical Design
**Status:** Initial Technical Design

---

## 1. Purpose and Scope

This document defines the backend architecture, data model, business logic, API structure, access control, and implementation considerations for the Cooperative module.

The design follows the existing Modular Monolith architecture and Backend Development Guidelines.

The module is responsible for:

- Cooperative introduction content.
- Monthly coverage statistics.
- Activity reports and related images.
- Historical tracking of statistical changes.
- Public access to published information.

The module does not own beneficiary records or in-kind contribution workflows.

## 2. Application Structure

The module will be implemented as an independent Django application:

```text
backend/
└── apps/
    └── cooperative/
        ├── __init__.py
        ├── admin.py
        ├── apps.py
        ├── models.py
        ├── urls.py
        ├── permissions.py
        ├── api/
        │   ├── __init__.py
        │   ├── public/
        │   └── staff/
        ├── services/
        │   ├── introduction.py
        │   ├── statistics.py
        │   └── activity_reports.py
        ├── selectors/
        │   ├── introduction.py
        │   ├── statistics.py
        │   └── activity_reports.py
        ├── serializers/
        ├── tests/
        └── migrations/
```

The application is responsible for its own data and business rules.

Other modules must access Cooperative information through its documented interfaces rather than directly modifying its models.

## 3. Database Design Overview

The initial database design consists of the following entities:

| Model | Responsibility |
|---|---|
| CooperativeIntroduction | Stores the cooperative's introduction content |
| CooperativeIntroductionRevision | Stores previous versions of introduction content |
| MonthlyStatistic | Stores monthly coverage statistics |
| MonthlyStatisticRevision | Stores historical changes to statistical records |
| ActivityReport | Stores cooperative activity reports |
| ActivityReportImage | Stores report image references |
| CooperativeAuditEvent | Records important administrative operations |

All models use the project's common conventions for identifiers, timestamps, and auditability.

## 4. Cooperative Introduction

### 4.1. Model: CooperativeIntroduction

The cooperative has one active introduction record.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| mission | Text | Cooperative mission |
| goals | JSON or structured text | Cooperative goals |
| activity_areas | JSON or structured text | Areas of activity |
| version | Positive Integer | Current content version |
| updated_by | User Reference | Last responsible staff member |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last modification timestamp |

The record should be created during initial setup or automatically when the first authorized update is performed.

### 4.2. Introduction Revision History

Every successful update must preserve the previous content.

`CooperativeIntroductionRevision` stores:

- Introduction reference.
- Previous content snapshot.
- Version number.
- Responsible staff member.
- Change timestamp.

Revision records are append-only and cannot be modified through ordinary management operations.

### 4.3. Update Rules

- Only authorized staff members can modify introduction content.
- Updates must increment the version number.
- Previous content must be preserved before applying the new version.
- Updates must execute within a database transaction.
- Concurrent updates must not silently overwrite each other.

Optimistic concurrency control using the version field should be used for updates.

## 5. Monthly Statistics

### 5.1. Model: MonthlyStatistic

Each record represents the cooperative's coverage statistics for one calendar month.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| year | Positive Small Integer | Statistical year |
| month | Positive Small Integer | Calendar month, 1–12 |
| total_covered_people | Positive Integer | Total people covered at month end |
| newly_covered_people | Positive Integer | People newly covered during the month |
| status | Choice | Draft, Published, Archived |
| version | Positive Integer | Current record version |
| created_by | User Reference | Creating staff member |
| updated_by | User Reference | Last responsible staff member |
| published_at | DateTime, nullable | Publication timestamp |
| archived_at | DateTime, nullable | Archival timestamp |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last modification timestamp |

### 5.2. Uniqueness and Validation

There must be only one statistical record for each year and month.

A database-level unique constraint must be defined on:

```text
(year, month)
```

Additional validation rules:

- Month must be between 1 and 12.
- Statistical values cannot be negative.
- Total covered people and newly covered people must be stored separately.
- A record cannot be published without valid statistical values.
- Archived records cannot be included in public charts.
- Statistical values must not contain beneficiary personal information.

The system must not automatically derive one indicator from the other. Both are independently recorded values.

### 5.3. Model: MonthlyStatisticRevision

Every successful modification to an existing statistical record must create a revision.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| statistic | Foreign Key | Related monthly statistic |
| previous_values | JSON | Previous statistical values |
| new_values | JSON | Updated statistical values |
| previous_status | Choice | Previous publication status |
| new_status | Choice | New publication status |
| version | Positive Integer | Resulting version |
| changed_by | User Reference | Responsible staff member |
| changed_at | DateTime | Change timestamp |
| change_reason | Text, nullable | Optional explanation |

Revision records must be immutable.

The latest valid values in `MonthlyStatistic` are the official values.

Revision records provide the historical explanation of how those values changed.

### 5.4. Statistical Update Workflow

Updating a monthly statistic must follow these steps:

1. Retrieve the current statistical record.
2. Validate the requested changes.
3. Lock the record or verify its current version.
4. Save the previous values in a revision record.
5. Apply the new values.
6. Increment the version.
7. Update the responsible staff member and timestamp.
8. Commit the operation.

All steps must execute inside one database transaction.

If any step fails, the entire operation must be rolled back.

### 5.5. Publication Workflow

The supported statuses are:

- `Draft`
- `Published`
- `Archived`

Allowed transitions:

| Current Status | Allowed Next Status |
|---|---|
| Draft | Published |
| Published | Archived |
| Archived | No direct transition in the initial workflow |

Editing a published statistical record is allowed for authorized staff.

The updated values become the official values after the successful update.

The previous values must remain accessible through revision history.

Publishing and archiving must be recorded in the revision history and audit events.

A separate draft revision workflow is not required in the initial release.

### 5.6. Public Statistical Data

Only published monthly statistics are returned by public APIs.

The public statistics selector must:

- Exclude draft records.
- Exclude archived records.
- Return records in chronological order.
- Return both indicators independently.
- Provide data suitable for monthly trend charts.

Public charts must use the same published records returned by the public statistics API.

No separate manually maintained chart dataset is allowed.

## 6. Activity Reports

### 6.1. Model: ActivityReport

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| title | CharField | Report title |
| description | Text | Report details |
| activity_date | DateField | Date of the activity |
| status | Choice | Draft, Published, Archived |
| version | Positive Integer | Current version |
| created_by | User Reference | Creating staff member |
| updated_by | User Reference | Last responsible staff member |
| published_at | DateTime, nullable | Publication timestamp |
| archived_at | DateTime, nullable | Archival timestamp |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last modification timestamp |

No report category model is required in the initial release.

### 6.2. Model: ActivityReportImage

Images must be stored separately from report records.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| report | Foreign Key | Related activity report |
| file | File Reference | Stored image |
| display_order | Positive Integer | Display order |
| alt_text | CharField, nullable | Accessible image description |
| uploaded_by | User Reference | Uploading staff member |
| created_at | DateTime | Upload timestamp |

The actual file storage mechanism must follow the common file-management architecture.

The database stores file references and metadata, not image binary content.

### 6.3. Report Status Management

Supported statuses:

- `Draft`
- `Published`
- `Archived`

Allowed transitions:

| Current Status | Allowed Next Status |
|---|---|
| Draft | Published |
| Published | Archived |
| Archived | No direct transition in the initial workflow |

Draft and archived reports must never appear in public API responses.

Only published reports are publicly accessible.

### 6.4. Report Editing

Authorized staff can:

- Create reports.
- Edit existing reports.
- Add images.
- Change image display order.
- Remove report images.
- Save reports as drafts.
- Publish reports.
- Archive published reports.

All important changes must be recorded in the audit history.

An ordinary edit must not silently change a report's publication status.

### 6.5. Activity Date and Publication Date

The activity date represents when the activity occurred.

The publication timestamp represents when the report became publicly available.

These values must remain separate.

Public filtering by month and year must use `activity_date`, not `published_at`.

## 7. Business Services

Business logic must be implemented in service modules.

### 7.1. Introduction Services

Suggested operations:

- `get_introduction()`
- `update_introduction()`

The update operation must preserve the previous version and prevent concurrent overwrites.

### 7.2. Statistics Services

Suggested operations:

- `create_monthly_statistic()`
- `update_monthly_statistic()`
- `publish_monthly_statistic()`
- `archive_monthly_statistic()`

The service layer must enforce validation, revision creation, status transitions, and transaction consistency.

### 7.3. Activity Report Services

Suggested operations:

- `create_activity_report()`
- `update_activity_report()`
- `publish_activity_report()`
- `archive_activity_report()`
- `add_report_image()`
- `remove_report_image()`
- `reorder_report_images()`

Services must validate permissions and preserve auditability.

## 8. Selectors and Read Operations

Read operations must be implemented through selectors.

Suggested selectors:

```text
get_public_introduction()
get_public_monthly_statistics()
get_monthly_statistic_detail()
get_statistics_history()
get_public_activity_reports()
get_public_activity_report_detail()
get_staff_activity_reports()
get_activity_report_detail()
```

Public selectors must enforce publication visibility at the database query level.

Staff selectors may return draft, published, and archived records according to the caller's permissions.

Public endpoints must not expose internal staff information, revision metadata, or private file references.

## 9. API Design

All endpoints must follow the shared API conventions.

### 9.1. Public Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/cooperative/introduction/` | Retrieve public introduction |
| GET | `/api/v1/cooperative/statistics/` | Retrieve published statistics |
| GET | `/api/v1/cooperative/activity-reports/` | List published reports |
| GET | `/api/v1/cooperative/activity-reports/{id}/` | Retrieve report details |

Activity report listing supports:

- `year`
- `month`
- `page`
- `page_size`

Filtering by year and month must use the report's activity date.

### 9.2. Staff Endpoints

Introduction:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/cooperative/staff/introduction/` | Retrieve editable introduction |
| PUT | `/api/v1/cooperative/staff/introduction/` | Update introduction |

Statistics:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/cooperative/staff/statistics/` | List all statistical records |
| POST | `/api/v1/cooperative/staff/statistics/` | Create monthly statistics |
| GET | `/api/v1/cooperative/staff/statistics/{id}/` | Retrieve a statistical record |
| PATCH | `/api/v1/cooperative/staff/statistics/{id}/` | Update statistical values |
| POST | `/api/v1/cooperative/staff/statistics/{id}/publish/` | Publish statistics |
| POST | `/api/v1/cooperative/staff/statistics/{id}/archive/` | Archive statistics |
| GET | `/api/v1/cooperative/staff/statistics/{id}/history/` | Retrieve revision history |

Activity reports:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/cooperative/staff/activity-reports/` | List reports |
| POST | `/api/v1/cooperative/staff/activity-reports/` | Create a report |
| GET | `/api/v1/cooperative/staff/activity-reports/{id}/` | Retrieve report details |
| PATCH | `/api/v1/cooperative/staff/activity-reports/{id}/` | Update a report |
| POST | `/api/v1/cooperative/staff/activity-reports/{id}/publish/` | Publish a report |
| POST | `/api/v1/cooperative/staff/activity-reports/{id}/archive/` | Archive a report |
| POST | `/api/v1/cooperative/staff/activity-reports/{id}/images/` | Add report images |
| DELETE | `/api/v1/cooperative/staff/activity-reports/{id}/images/{image_id}/` | Remove a report image |

The exact request and response schemas will be defined in the API documentation.

## 10. Authentication and Authorization

### 10.1. Public Access

Public endpoints do not require authentication.

They must return only publicly published information.

### 10.2. Staff Access

Management operations require authentication and the relevant Cooperative permissions.

Suggested permission identifiers:

```text
cooperative.view_introduction
cooperative.change_introduction

cooperative.view_statistics
cooperative.add_statistics
cooperative.change_statistics
cooperative.publish_statistics
cooperative.archive_statistics
cooperative.view_statistics_history

cooperative.view_activity_reports
cooperative.add_activity_reports
cooperative.change_activity_reports
cooperative.publish_activity_reports
cooperative.archive_activity_reports
cooperative.manage_activity_report_images
```

Permissions must be managed through the shared staff permission system.

Public user roles must not be used as substitutes for staff permissions.

### 10.3. Object-Level Authorization

The backend must verify authorization for every management operation.

Frontend visibility controls are not sufficient security enforcement.

## 11. Cross-Module Integration

### 11.1. Accounts Module

Accounts provides:

- User identity.
- Authentication.
- Staff permissions.

Cooperative stores references to responsible staff members but does not manage accounts or authentication.

### 11.2. Smart Charity Module

The Cooperative public page provides an entry point to Smart Charity for in-kind contribution offers.

Cooperative must not create, store, or manage offer records.

The frontend should navigate users to the appropriate Smart Charity section.

### 11.3. Reports and Transparency Module

Cooperative owns its monthly statistics and activity reports.

Reports and Transparency may retrieve relevant information for broader platform reporting when needed.

It must not create duplicate Cooperative records or independently modify Cooperative statistics.

### 11.4. Beneficiary Information

Cooperative statistics contain aggregate numbers only.

The module must not depend on or expose individual beneficiary records.

## 12. Transaction Management and Data Integrity

Database transactions are required for:

- Introduction updates and revision creation.
- Monthly statistical updates and revision creation.
- Publication and archival operations.
- Activity report changes involving multiple related records.
- Image attachment operations when database records are affected.

The following database constraints should be enforced:

- Unique `(year, month)` for monthly statistics.
- Valid month range.
- Non-negative statistical values.
- Valid status values.
- Foreign key integrity for revision and image records.

For concurrent updates, use version checks or row-level locking as appropriate.

A failed revision creation must prevent the associated statistical update from being committed.

## 13. File Management and Security

Activity report images must use the shared file-management mechanism.

Requirements:

- Validate file type and actual file content.
- Enforce configured file-size limits.
- Generate safe storage names.
- Prevent executable content from being uploaded as an image.
- Restrict upload and deletion operations to authorized staff.
- Avoid exposing internal storage paths.
- Ensure deleted image references do not leave inconsistent database records.

The exact storage provider and upload limits must follow the shared project configuration.

## 14. Audit and Historical Records

`CooperativeAuditEvent` records important administrative actions.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary identifier |
| actor | User Reference | Responsible user |
| action | CharField | Action identifier |
| object_type | CharField | Affected entity type |
| object_id | UUID | Affected entity identifier |
| metadata | JSON | Relevant non-sensitive details |
| created_at | DateTime | Event timestamp |

Audit events should cover:

- Introduction updates.
- Statistical creation and modification.
- Statistical publication and archival.
- Activity report creation and modification.
- Report publication and archival.
- Image addition and removal.

Audit records must be append-only through ordinary application operations.

Statistical revision history and audit events serve different purposes:

- Revision history preserves the actual before-and-after statistical values.
- Audit events record the administrative action and its context.

They must not be treated as interchangeable.

## 15. Error Handling

The module must use shared API error conventions.

Important cases include:

- Monthly statistic already exists.
- Invalid month or year.
- Invalid statistical values.
- Invalid status transition.
- Attempt to modify a record using a stale version.
- Unauthorized management operation.
- Activity report not found.
- Image validation failure.
- Attempt to access unpublished content through public endpoints.

Use appropriate HTTP status codes and consistent error response structures.

## 16. Testing Strategy

### 16.1. Introduction Tests

- Initial introduction retrieval.
- Authorized content update.
- Revision creation.
- Version increment.
- Concurrent update conflict.
- Unauthorized update rejection.

### 16.2. Statistics Tests

- Creating monthly statistics.
- Preventing duplicate month/year records.
- Validating statistical values.
- Editing existing records.
- Preserving previous values.
- Creating revision history.
- Publishing and archiving.
- Public visibility filtering.
- Excluding draft and archived records.
- Concurrent update handling.

### 16.3. Activity Report Tests

- Report creation and editing.
- Image attachment and removal.
- Publication and archival.
- Public visibility restrictions.
- Filtering by activity month and year.
- Correct distinction between activity date and publication date.
- Permission enforcement.

### 16.4. Integration Tests

- Staff permission integration with Accounts.
- Public data retrieval.
- Smart Charity navigation entry point.
- Reports and Transparency read-only integration.
- Shared file-management integration.

Database constraints and transaction behavior must be tested against PostgreSQL.

## 17. Implementation Order

Recommended implementation sequence:

1. Create the Cooperative Django application.
2. Implement introduction models and revision history.
3. Implement introduction services, selectors, and APIs.
4. Implement monthly statistics models and constraints.
5. Implement statistical revision history and transactional services.
6. Implement publication and archival workflows.
7. Implement public statistics APIs.
8. Implement activity report and image models.
9. Implement activity report services and APIs.
10. Implement authorization and audit integration.
11. Add comprehensive automated tests.
12. Verify integration with the shared backend architecture.

## 18. Design Constraints and Decisions

The following decisions are part of this technical design:

1. Cooperative is an independent Django application.
2. One introduction record is maintained for the cooperative.
3. Introduction updates preserve previous versions.
4. Monthly statistics use one record per calendar month.
5. Total covered people and newly covered people remain separate indicators.
6. Statistical changes preserve before-and-after values.
7. The latest corrected statistical values are official.
8. Only published statistics are included in public charts.
9. Activity reports have Draft, Published, and Archived states.
10. Public report filtering uses activity date.
11. Activity report images are separate database records.
12. The module does not store beneficiary personal information.
13. In-kind offers remain owned by Smart Charity.
14. Cooperative data remains owned by this module.
15. Staff access is controlled through shared granular permissions.
16. Historical revision and audit records are not modified through ordinary management operations.

## 19. Open Technical and Operational Decisions

The following items need confirmation or later configuration:

- Exact initial content of the cooperative introduction.
- Whether goals and areas of activity should use structured records or flexible text content.
- Exact image formats and upload-size limits.
- Whether an archived monthly statistic may be restored through a dedicated future operation.
- Whether archived activity reports may be restored in a future version.
- Whether a separate review step is required before publishing activity reports.
- Exact retention policy for audit and revision records.

These decisions do not prevent implementation of the core data model and business logic, provided the documented constraints are preserved.

## 20. Completion Criteria

The Cooperative backend implementation is considered complete when:

- Introduction content can be managed by authorized staff.
- Introduction revisions are preserved.
- Monthly statistics can be created, updated, published, and archived.
- Duplicate monthly records are prevented at database level.
- Statistical revisions preserve previous and new values.
- Public statistics include only published records.
- Public statistical data supports both monthly trend charts.
- Activity reports can be created, edited, published, and archived.
- Activity report images can be managed securely.
- Public report filtering works by activity month and year.
- Staff permissions are enforced by the backend.
- Audit events are recorded for important operations.
- Automated tests cover the module's business rules and security.
- Cross-module integration follows the established module boundaries.

---

**End of Cooperative Backend Technical Design**
