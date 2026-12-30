# Reports and Transparency — Backend Technical Design

**Project:** BaHam Charity Platform
**Module:** Reports and Transparency
**Document Type:** Backend Technical Design
**Architecture:** Modular Monolith
**Backend Framework:** Django REST Framework
**Database:** PostgreSQL
**Document Status:** Initial Technical Design

---

## 1. Purpose and Scope

This document defines the backend technical design of the Reports and Transparency module.

The module is responsible for managing and presenting:

- Public and targeted announcements.
- Financial reports.
- Performance reports.
- Manually managed statistical boxes.
- Automatically generated platform statistics.
- Audience access and report visibility.
- Notification requests related to announcements and reports.
- Excel exports for authorized staff.

The module consumes information from other applications when required. It does not become the owner of the underlying business records maintained by those applications.

The implementation must follow:

- `docs/backend-development-guidelines.md`
- The technical design documents of the modules it integrates with.

## 2. Application Structure

The module will be implemented as an independent Django application:

```text
apps/
└── reports/
    ├── models/
    │   ├── __init__.py
    │   ├── announcement.py
    │   ├── report.py
    │   ├── category.py
    │   ├── audience.py
    │   ├── statistics.py
    │   └── audit.py
    ├── services/
    │   ├── announcement_service.py
    │   ├── report_service.py
    │   ├── audience_service.py
    │   ├── statistics_service.py
    │   └── export_service.py
    ├── selectors/
    │   ├── announcement_selectors.py
    │   ├── report_selectors.py
    │   ├── audience_selectors.py
    │   └── statistics_selectors.py
    ├── integrations/
    │   ├── donations.py
    │   ├── smart_charity.py
    │   ├── accounts.py
    │   └── cooperative.py
    ├── api/
    │   ├── serializers/
    │   ├── views/
    │   ├── permissions.py
    │   └── urls.py
    ├── tests/
    └── apps.py
```

The application is divided into models, services, selectors, integrations, and API layers.

Business logic must be implemented in services rather than directly inside API views.

Integration modules must communicate with other applications through documented service interfaces. Direct access to another module's internal models is not permitted.

## 3. Database Design Overview

The main entities are:

| Model | Responsibility |
|---|---|
| Announcement | Stores announcement content and publication information |
| AnnouncementRead | Stores the read status of announcements for individual users |
| Report | Represents a financial or performance report |
| ReportVersion | Stores report content revisions |
| ReportAudience | Defines the intended audience of restricted content |
| ContentCategory | Manages announcement and report categories |
| ManualStatisticBox | Stores manually entered public statistics |
| AutomaticStatisticDefinition | Defines available automatically generated statistics |
| ReportsAuditEvent | Records important operations |

Notification delivery records and technical delivery attempts are owned by the shared notification infrastructure, not by this module.

## 4. Announcement Model

The Announcement model represents an announcement created by authorized staff.

### Main fields

- `id`: UUID primary key
- `title`: Required title
- `content`: Required content
- `category_id`: Nullable reference to ContentCategory
- `visibility`: Public or Restricted
- `status`: Published or Deleted
- `created_by`: Reference to the staff user
- `created_at`
- `updated_at`
- `published_at`
- `deleted_at`: Nullable timestamp

Announcements are published immediately after successful creation.

There is no scheduled publication, separate approval process, archive state, or unpublish workflow in the initial release.

### Content attachments

Announcement attachments are managed through the shared file-management infrastructure.

The announcement may reference multiple attachments, including supported image and PDF files.

Attachments must be validated before they are associated with an announcement.

### Editing and deletion

Authorized staff can edit and delete announcements.

Deletion should use soft deletion to preserve the audit trail and prevent accidental loss of historical information.

Deleted announcements must no longer be accessible to their intended audience.

## 5. AnnouncementRead Model

This model stores whether a user has read an announcement.

### Main fields

- `id`: UUID primary key
- `announcement_id`: Foreign key to Announcement
- `user_id`: Reference to Accounts
- `read_at`: Timestamp when the announcement was opened

### Constraints

A user can have only one read record for a particular announcement.

A unique database constraint must exist on:

```text
(announcement_id, user_id)
```

The system creates or updates the read record when an authorized user opens the announcement.

Read records must not grant access to an announcement. Access authorization is evaluated independently.

No administrative delivery or read-rate analytics are required in the initial release.

## 6. ContentCategory Model

This model manages categories used by announcements and reports.

### Main fields

- `id`: UUID primary key
- `name`: Category name
- `slug`: URL-friendly identifier
- `content_type`: Announcement or Report
- `created_at`
- `updated_at`

Categories are dynamically managed by authorized staff.

### Business rules

- Category names must be unique within their content type.
- Categories must not be assigned to incompatible content types.
- Deleting a category must not cause accidental deletion of associated announcements or reports.
- If a category is referenced by existing content, deletion must be handled through a safe relationship-management operation.

A category should be deactivated or detached from existing content where physical deletion would compromise historical integrity.

## 7. Report Model

The Report model represents a financial or performance report.

### Report types

- Financial
- Performance

### Main fields

- `id`: UUID primary key
- `report_type`: Financial or Performance
- `title`: Required title
- `category_id`: Nullable reference to ContentCategory
- `visibility`: Public or Restricted
- `status`: Published or Deleted
- `created_by`: Reference to staff user
- `current_version_id`: Reference to the active report version
- `created_at`
- `updated_at`
- `published_at`
- `deleted_at`: Nullable timestamp

Reports are published immediately after creation.

There is no separate approval, scheduling, archive, or unpublish workflow in the initial release.

The report type is fixed after creation.

## 8. ReportVersion Model

This model stores the actual report data and its revisions.

A new version is created when staff edits an existing report.

This preserves the previous report content and provides an auditable history of changes.

### Main fields

- `id`: UUID primary key
- `report_id`: Foreign key to Report
- `version_number`: Sequential version number
- `title`: Report title
- `data`: JSON field containing structured report data
- `description`: Optional explanatory content, depending on report type
- `created_by`
- `created_at`

### Financial report data

Financial reports contain numerical information, such as:

- Total financial contributions.
- Total expenses.
- Net financial summaries.
- Project-specific financial information.
- Activity-specific financial information.
- Other approved financial indicators.

Financial values must use exact monetary representations and must not rely on floating-point calculations.

The report data must identify its source and reporting period.

### Performance report data

Performance reports may combine:

- Quantitative indicators retrieved from other modules.
- Manually entered indicators.
- Project and activity information.
- Written explanations.
- Other approved performance information.

Manually entered information must be distinguishable from values retrieved from other modules.

### Version consistency

Each published report version represents a consistent report state.

When staff edits a report, the system creates a new version and updates the active version reference transactionally.

The previous version remains available to authorized staff for historical review.

Public and restricted users receive only the current active version.

## 9. Financial Data Ownership and Integration

This section defines an important module boundary.

### 9.1 Donations as the authoritative source

The Donations module owns all financial contribution and expense records, including:

- Successful online donations.
- Contributions received outside the platform.
- Expense records.
- Expense corrections and voids.
- Donation allocations.
- Financial status and history.

The Reports and Transparency module must not independently create or maintain duplicate financial transaction records.

Manual financial data entry is performed through the Donations module's authorized interfaces.

### 9.2 Financial information retrieval

Reports retrieves approved financial information through the Donations module's documented service interfaces.

Possible retrieved information includes:

- Total confirmed contributions.
- Total recorded expenses.
- Total allocated donation amounts.
- Remaining allocatable donation balance.
- Monthly contribution totals.
- Monthly expense totals.
- Project-specific or activity-specific financial summaries, when supported by Donations.

The exact indicators must respect the financial reporting rules and available data provided by Donations.

### 9.3 Preventing duplicate calculations

The module must not independently calculate donation allocation or consumption.

Financial totals must be based on the authoritative values provided by Donations.

Off-platform contributions must not be added manually in Reports because they are already recorded through Donations.

### 9.4 Historical report consistency

When a financial report is published, its numerical data must be stored as a report version.

This ensures that previously published reports remain historically consistent even if the underlying financial records are later corrected.

If staff needs to reflect corrected financial information, they must update and republish the report through a new version.

The report must retain enough source and reporting-period metadata to explain where its values came from.

## 10. Performance Report Data Integration

Performance reports may retrieve quantitative information from other modules.

### Smart Charity

Smart Charity is the authoritative source for non-financial contribution offers and their statuses.

Reports may retrieve approved indicators such as completed activities and contributions.

Reports must not independently manage or duplicate Smart Charity offer records.

### Charity Ecosystem

Charity Ecosystem owns organization profiles and representative relationships.

Reports may retrieve organization information when preparing organization-specific performance reports or resolving report audiences.

### Cooperative

Cooperative owns its own statistics and activity reports.

Reports must not create duplicate Cooperative statistics or activity-report records.

Relevant Cooperative information may be retrieved for organization-wide reporting when necessary.

### Accounts

Accounts owns user identity, public roles, and account-level information.

Reports uses the established Accounts interfaces for audience selection and authorization.

### Integration rules

- Each source module remains the owner of its primary data.
- Reports retrieves information through documented service interfaces.
- Reports must not write directly to another module's tables.
- Retrieved values must include sufficient source information for traceability.
- Aggregation must not expose personal or confidential information.

## 11. ReportAudience Model

This model defines the intended audience of restricted announcements and reports.

### Main fields

- `id`: UUID primary key
- `content_type`: Announcement or Report
- `content_id`: Reference to the relevant content record
- `audience_type`: All Registered Users, Public Role, Specific Organization, or All Organizations
- `role_id`: Nullable reference to Accounts role
- `organization_id`: Nullable reference to Charity Ecosystem organization
- `created_at`

The model supports multiple audience rules for one content item.

### Audience rules

Supported audience types:

1. All registered users.
2. Users with a specific public role.
3. Specific organizations.
4. All organizations.

Public content does not require audience records.

### Validation

The system must validate that:

- Role-based audiences reference valid roles.
- Organization-based audiences reference valid organizations.
- Required target identifiers are provided.
- Irrelevant target identifiers are not supplied.
- Duplicate audience rules are prevented.

### Access evaluation

Audience access must be evaluated on the backend.

The frontend must never be treated as an authorization boundary.

For users with role-based access, the current role assignment is evaluated.

For organization-based access, the current active representative relationship is evaluated through the Charity Ecosystem and Accounts interfaces.

When an organization's active representative changes, access to organization-specific content transfers to the new representative. The former representative loses access.

Audience membership must not be copied permanently into a static list of user IDs, because doing so would break the required dynamic organization-representative access behavior.

## 12. Notification Integration

The module defines notification recipients, content, and selected channels.

Actual delivery is handled by the shared notification infrastructure.

### Supported channels

- In-app notifications.
- SMS.
- Email.

### Notification triggers

Notifications may be requested when:

- A targeted announcement is published.
- A targeted report is published.

Public content does not require targeted notifications.

### Recipient resolution

At publication time, the module resolves the intended recipients based on the configured audience rules.

Recipient resolution must support:

- All registered users.
- Users with selected public roles.
- Specific organizations.
- All organizations.

For organization-specific notifications, the currently active representative is the recipient.

### Integration responsibilities

Reports is responsible for:

- Defining the notification event.
- Providing notification content.
- Identifying intended recipients.
- Selecting notification channels.
- Requesting delivery through the shared infrastructure.

The shared notification infrastructure is responsible for:

- Delivery through the selected channels.
- Provider integration.
- Delivery attempts.
- Retry handling.
- Technical delivery status.

### Reliability

Notification requests must not be lost if the database transaction that publishes content succeeds.

The implementation should use the platform's Transactional Outbox pattern.

Notification events are written to the outbox in the same transaction as the publication operation.

A background process then forwards events to the shared notification infrastructure.

The module must not implement independent SMS, email, or in-app delivery systems.

## 13. ManualStatisticBox Model

This model stores manually managed statistics displayed on the public website.

### Main fields

- `id`: UUID primary key
- `title`: Required title
- `value`: Required numerical value
- `display_order`: Integer controlling display order
- `created_by`
- `created_at`
- `updated_at`

### Business rules

Authorized staff can:

- Create statistical boxes.
- Edit titles and values.
- Delete statistical boxes.
- Change display order.

Only the latest value is maintained.

Historical values and trends are not required.

The display order must be unique or consistently resolved to prevent unpredictable ordering.

The public API returns active records ordered by `display_order`.

## 14. AutomaticStatisticDefinition Model

This model defines the automatically generated statistics available for public display.

### Main fields

- `id`: UUID primary key
- `key`: Unique stable identifier
- `title`: Public display title
- `source_module`: Identifier of the authoritative source module
- `is_visible`: Determines whether the statistic is displayed publicly
- `display_order`: Display order
- `created_at`
- `updated_at`

### Business rules

- Statistic definitions are created and maintained by the development team.
- Staff members cannot change the underlying numerical values.
- Authorized staff can enable or disable public visibility.
- Authorized staff can change display order.
- Values are retrieved from their authoritative source modules.

### Initial statistic definitions

Examples include:

- Total registered users.
- Users registered for Smart Charity.
- Other predefined platform-wide indicators.

The exact initial list must be defined during implementation according to available authoritative data.

### Retrieval and caching

Automatic statistics may be cached to reduce repeated cross-module queries.

Cached values must have a defined expiration period and must not become an independent source of truth.

The module should provide a reliable refresh mechanism.

When a source module is unavailable, the system must not silently display an invented or misleading value.

## 15. Business Services

The following services contain the module's business logic.

### AnnouncementService

Responsible for:

- Creating announcements.
- Editing announcements.
- Deleting announcements.
- Validating announcement data.
- Managing publication operations.

### ReportService

Responsible for:

- Creating financial reports.
- Creating performance reports.
- Editing reports.
- Creating report versions.
- Managing publication operations.
- Validating report data.

### AudienceService

Responsible for:

- Creating audience rules.
- Validating audience targets.
- Resolving intended recipients.
- Evaluating access to restricted content.
- Enforcing organization-representative access rules.

### StatisticsService

Responsible for:

- Managing manual statistic boxes.
- Managing automatic statistic visibility.
- Retrieving automatic statistic values.
- Managing display order.

### ExportService

Responsible for:

- Generating Excel exports.
- Validating export permissions.
- Preparing structured report data.
- Applying consistent column names and formats.

Services must enforce business rules independently of API endpoints.

## 16. Selectors and Read Operations

Selectors provide read-only database access.

They should include:

### Announcement selectors

- Public announcement list.
- Public announcement detail.
- Announcements accessible to the current user.
- Announcement read status.
- Staff announcement management list.

### Report selectors

- Public report list.
- Public report detail.
- Reports accessible to the current user.
- Reports targeted at the current organization.
- Staff report management list.
- Report version history.

### Statistics selectors

- Public manual statistic boxes.
- Public automatic statistics.
- Staff statistics management list.

### Access rules

Public selectors must return only published and non-deleted public content.

Restricted selectors must evaluate the current user's access before returning content.

A user must not gain access to restricted data by changing an identifier in a URL or API request.

## 17. API Design

API endpoints must follow the project's shared REST conventions.

### 17.1 Public endpoints

```text
GET /api/v1/reports/announcements/
GET /api/v1/reports/announcements/{announcement_id}/

GET /api/v1/reports/
GET /api/v1/reports/{report_id}/

GET /api/v1/reports/statistics/
```

These endpoints return public content only.

### 17.2 User dashboard endpoints

```text
GET  /api/v1/reports/my-announcements/
POST /api/v1/reports/announcements/{announcement_id}/read/

GET  /api/v1/reports/my-reports/
```

The backend must evaluate the user's current audience permissions.

### 17.3 Staff announcement endpoints

```text
GET    /api/v1/staff/reports/announcements/
POST   /api/v1/staff/reports/announcements/
GET    /api/v1/staff/reports/announcements/{announcement_id}/
PATCH  /api/v1/staff/reports/announcements/{announcement_id}/
DELETE /api/v1/staff/reports/announcements/{announcement_id}/
```

### 17.4 Staff report endpoints

```text
GET    /api/v1/staff/reports/
POST   /api/v1/staff/reports/
GET    /api/v1/staff/reports/{report_id}/
PATCH  /api/v1/staff/reports/{report_id}/
DELETE /api/v1/staff/reports/{report_id}/
GET    /api/v1/staff/reports/{report_id}/versions/
```

### 17.5 Category endpoints

```text
GET    /api/v1/staff/reports/categories/
POST   /api/v1/staff/reports/categories/
PATCH  /api/v1/staff/reports/categories/{category_id}/
DELETE /api/v1/staff/reports/categories/{category_id}/
```

### 17.6 Statistics management endpoints

```text
GET    /api/v1/staff/reports/statistics/manual/
POST   /api/v1/staff/reports/statistics/manual/
PATCH  /api/v1/staff/reports/statistics/manual/{statistic_id}/
DELETE /api/v1/staff/reports/statistics/manual/{statistic_id}/

GET    /api/v1/staff/reports/statistics/automatic/
PATCH  /api/v1/staff/reports/statistics/automatic/{statistic_id}/
```

Automatic statistic management endpoints must not allow staff to modify the retrieved numerical values.

### 17.7 Excel export endpoints

```text
GET /api/v1/staff/reports/{report_id}/export/excel/
```

The endpoint must verify staff permissions before generating the export.

All endpoints must use dedicated serializers and enforce the relevant authorization rules.

## 18. Authentication and Authorization

Authentication and user identity are owned by Accounts.

Reports must use the shared authentication and permission interfaces.

### Public access

Public visitors can access:

- Public announcements.
- Public financial reports.
- Public performance reports.
- Public statistical boxes.

### Registered user access

Registered users can access:

- Public content.
- Announcements targeted at all registered users.
- Content targeted at their current public roles.
- Other content for which they are authorized recipients.

### Organization representative access

Only the currently active representative can access reports and announcements targeted at their organization.

The authorization check must use the current representative assignment rather than a historical assignment.

### Staff permissions

Staff permissions must be granular.

Suggested permission groups include:

- Announcement management.
- Financial report management.
- Performance report management.
- Category management.
- Manual statistics management.
- Automatic statistics visibility management.
- Report export.
- Audience and targeting management.

The initial implementation may assign multiple permissions to one staff member.

The design must support separating these responsibilities in the future.

## 19. Excel Export

Authorized staff can export financial and performance reports to Excel.

### Export rules

- Exported values must correspond to the report version being exported.
- Financial amounts must use consistent currency units.
- Column names and number formats must be predictable.
- Export must not include internal or sensitive information that the staff member is not authorized to access.
- Beneficiary information must remain aggregated and non-identifying.
- Donor identities and individual payment details must not be exposed through public financial report exports.

Export generation must use the same validated report data as the corresponding API.

For large reports, generation may be handled asynchronously through shared background-processing infrastructure.

## 20. Transaction Management and Data Integrity

The following operations must be transactional:

- Announcement creation and audience assignment.
- Announcement editing.
- Announcement deletion.
- Report creation and initial version creation.
- Report editing and version creation.
- Report audience changes.
- Manual statistic creation and editing.
- Automatic statistic visibility changes.
- Publication and notification outbox event creation.

Database constraints must enforce:

- Valid content-type/category relationships.
- Valid report version numbering.
- Unique audience rules where applicable.
- Unique announcement/user read records.
- Unique automatic statistic keys.
- Valid display-order behavior.

The module must prevent:

- Publishing content with invalid audience configuration.
- Access to deleted content.
- Access to restricted content without authorization.
- Duplicate notification requests caused by repeated publication operations.
- Financial report values being stored as independent financial transactions.

## 21. Audit and Historical Records

The module must preserve a traceable history of important operations.

### ReportsAuditEvent

Suggested fields:

- `id`: UUID primary key
- `actor_id`: Reference to the user performing the action
- `content_type`: Announcement, Report, or Statistic
- `content_id`: Related record identifier
- `action`: Operation type
- `metadata`: JSON data containing relevant change information
- `created_at`

### Recorded operations

At minimum:

- Announcement creation.
- Announcement editing.
- Announcement deletion.
- Report creation.
- Report editing.
- Report deletion.
- Audience changes.
- Category changes.
- Manual statistic changes.
- Automatic statistic visibility changes.
- Excel export requests.

Audit events must be append-only through normal application operations.

Audit metadata must not contain unnecessary personal or sensitive information.

Report versions must preserve previous report content independently of audit events.

## 22. File Management and Security

The module uses the shared platform file-management infrastructure.

It does not implement a separate storage system.

Announcement attachments must be validated for:

- Allowed file types.
- File size limits.
- Actual file content.
- Safe file naming.
- Access restrictions.

Unpublished or restricted attachments must not be exposed through unrestricted public URLs.

Public financial and performance reports must not expose:

- Donor identities.
- Individual payment records.
- Private financial information.
- Beneficiary identities.
- Personal or identifying information about supported families.

All report data must be validated before publication.

## 23. Error Handling

The module must use the shared platform error-handling conventions.

Important business errors include:

- Content not found.
- Unauthorized content access.
- Invalid audience configuration.
- Invalid category assignment.
- Invalid report type.
- Invalid financial report data.
- Invalid performance report data.
- Unauthorized statistic modification.
- Invalid export request.
- Unsupported attachment type.
- Source module unavailable.
- Invalid or inaccessible report version.

Error responses must follow the shared API error format.

Integration failures must be logged and handled without exposing internal implementation details to users.

## 24. Testing Strategy

Tests must cover business logic, module boundaries, authorization, and data integrity.

### Model and database tests

- Announcement constraints.
- Report version numbering.
- Category relationships.
- Audience rule uniqueness.
- Announcement read uniqueness.
- Statistic key uniqueness.

### Announcement tests

- Public announcement creation.
- Restricted announcement creation.
- Audience assignment.
- Editing and deletion.
- Read status creation.
- Attachment validation.

### Report tests

- Financial report creation.
- Performance report creation.
- Report version creation.
- Editing and historical version preservation.
- Public and restricted visibility.
- Correct source-data handling.

### Integration tests

- Financial data retrieval from Donations.
- Prevention of duplicate financial records.
- Performance indicator retrieval from Smart Charity.
- Organization audience resolution through Charity Ecosystem.
- Role-based access through Accounts.
- Cooperative data retrieval without duplicating Cooperative records.
- Notification requests through shared infrastructure.

### Authorization tests

- Public access restrictions.
- Role-based audience access.
- Organization-specific access.
- Representative replacement and access transfer.
- Staff permission enforcement.
- Excel export authorization.

### Privacy and security tests

- No exposure of donor identities.
- No exposure of individual financial transactions.
- No exposure of beneficiary personal information.
- Restricted attachment access.
- Invalid audience requests.
- Unauthorized report access.

### Concurrency and reliability tests

- Simultaneous report updates.
- Duplicate publication prevention.
- Reliable outbox event creation.
- Repeated notification processing.
- Consistent report version references.

## 25. Implementation Order

Recommended implementation sequence:

1. Create the Django application and basic structure.
2. Implement ContentCategory.
3. Implement Announcement and AnnouncementRead.
4. Implement announcement audience management.
5. Implement public and dashboard announcement APIs.
6. Integrate announcement notifications with shared infrastructure.
7. Implement Report and ReportVersion.
8. Implement financial report integration with Donations.
9. Implement performance report integrations.
10. Implement report audience management.
11. Implement public and restricted report APIs.
12. Implement manual statistical boxes.
13. Implement automatic statistic definitions and retrieval.
14. Implement Excel export.
15. Implement audit events.
16. Complete authorization, integration, and security tests.

The sequence may be adjusted according to the overall project development plan.

## 26. Final Technical Decisions

The following decisions are part of the initial technical design:

1. Reports and Transparency owns announcements, report presentation, and platform-wide statistics.
2. Donations is the authoritative source for all financial contributions and expense records, including off-platform contributions and manually entered expenses.
3. Reports must never create duplicate financial transaction or expense records.
4. Financial information is retrieved through documented Donations interfaces.
5. Published financial report data is stored in report versions to preserve historical consistency.
6. Performance reports may combine source-module indicators and manually entered explanatory information.
7. Each source module remains the owner of its primary business data.
8. Cooperative-specific statistics and activity reports remain owned by Cooperative.
9. Restricted content uses dynamic audience rules.
10. Organization-specific access is based on the currently active representative.
11. Announcement and report publication is immediate.
12. There is no separate approval, scheduled publication, archive, or unpublish workflow in the initial release.
13. Announcement and report notifications use shared notification infrastructure.
14. Notification requests use the Transactional Outbox pattern.
15. Manual statistical boxes maintain only their latest values.
16. Automatic statistical values are retrieved from their authoritative sources and cannot be manually changed by staff.
17. Report and announcement edits preserve historical information.
18. Excel exports must respect the same privacy and authorization rules as API access.
19. Staff permissions are granular and independently assignable.
20. Beneficiary and donor personal information must not be exposed through public reports.

## 27. Completion Criteria

The Reports and Transparency backend module is considered technically complete when:

- Announcements can be created, edited, deleted, and accessed according to their visibility.
- Announcement read status is correctly recorded.
- Public and targeted audiences are enforced by the backend.
- Financial and performance reports can be created and managed.
- Report versions preserve historical content.
- Financial data is retrieved from Donations without duplication.
- Performance indicators are retrieved from their authoritative modules.
- Organization-specific access follows current representative assignments.
- Notifications are reliably requested through shared infrastructure.
- Manual and automatic statistical boxes work according to their defined responsibilities.
- Excel exports respect access and privacy rules.
- Staff permissions are enforced.
- Audit records preserve important operations.
- Automated tests cover the important business, integration, and security rules.

---

**End of Document**
