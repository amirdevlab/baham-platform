# Knowledge of Poverty Alleviation — Backend Technical Design

**Project:** BaHam Charity Platform
**Module:** Knowledge of Poverty Alleviation
**Document Type:** Backend Technical Design
**Architecture:** Modular Monolith
**Backend Framework:** Django REST Framework
**Database:** PostgreSQL
**Document Status:** Initial Technical Design

---

## 1. Purpose and Scope

This document defines the backend technical design of the Knowledge of Poverty Alleviation module.

It describes the application structure, database models, content versioning, review workflow, tag management, saved content, API boundaries, authorization, file management, and integration with other modules.

The implementation must follow the general rules defined in:

- `docs/backend-development-guidelines.md`
- `docs/backend/accounts-design.md`

The module is responsible for managing knowledge articles and user-submitted experiences. It does not own user identity, authentication, or the platform-wide permission system.

## 2. Application Structure

The module will be implemented as an independent Django application:

```text
apps/
└── knowledge/
    ├── models/
    │   ├── __init__.py
    │   ├── content.py
    │   ├── version.py
    │   ├── tag.py
    │   ├── bookmark.py
    │   └── audit.py
    ├── services/
    │   ├── content_service.py
    │   ├── review_service.py
    │   ├── tag_service.py
    │   └── bookmark_service.py
    ├── selectors/
    │   ├── content_selectors.py
    │   └── tag_selectors.py
    ├── api/
    │   ├── serializers/
    │   ├── views/
    │   ├── permissions.py
    │   └── urls.py
    ├── tests/
    └── apps.py
```

The application is divided into models, services, selectors, and API layers.

Business rules must be implemented in services rather than directly inside API views.

## 3. Database Design Overview

The main database entities are:

| Model | Responsibility |
|---|---|
| KnowledgeContent | Main record representing an article or experience |
| KnowledgeContentVersion | Stores each submitted or edited version |
| KnowledgeTag | Stores content tags |
| KnowledgeBookmark | Stores users' saved content |
| KnowledgeAuditEvent | Records important administrative and content operations |

The design separates the permanent identity of a content item from its individual versions.

This separation allows a published version to remain publicly available while a new version is being reviewed.

## 4. KnowledgeContent Model

This model represents the main content record.

### Main fields

- `id`: UUID primary key
- `content_type`: Article or Experience
- `author_id`: Reference to the Accounts module user
- `status`: Current content workflow status
- `published_version_id`: Reference to the currently published version, if available
- `pending_version_id`: Reference to the version currently awaiting review, if available
- `show_author_publicly`: Determines whether author information can be displayed publicly
- `created_at`
- `updated_at`
- `deleted_at`: Nullable timestamp for soft deletion

### Content types

- Article
- Experience

The content type is fixed when the content is created and cannot be changed later.

Article submission authorization must be checked against the authorization information supplied by the responsible platform process. The module does not implement the author-selection process itself.

### Status values

- `PENDING_REVIEW`
- `PUBLISHED`
- `REJECTED`
- `PENDING_UPDATE_REVIEW`

The status describes the overall state of the content item.

For a published item undergoing an update review, the current published version remains available publicly.

## 5. KnowledgeContentVersion Model

This model stores the actual content data.

Every initial submission or subsequent edit creates a new version.

### Main fields

- `id`: UUID primary key
- `content_id`: Foreign key to KnowledgeContent
- `version_number`: Sequential version number within the content item
- `title`: Required title
- `summary`: Optional short description
- `body`: Required rich-text content
- `featured_image`: Optional image reference
- `review_status`: Pending, Approved, or Rejected
- `reviewed_by`: Nullable reference to the reviewing staff member
- `reviewed_at`
- `rejection_reason`: Optional text
- `created_at`

The version model must preserve the submitted content as it existed at the time of review.

Once a version has been submitted for review, its content must not be modified in place. Any further edit creates another version.

### Rich-text content

The body supports:

- Headings
- Paragraphs
- Ordered and unordered lists
- Links
- Inline images

The backend must validate and sanitize submitted rich-text content before publication.

Arbitrary HTML, scripts, unsafe attributes, and unsupported embedded content must not be accepted.

The initial implementation should use a controlled rich-text format rather than allowing unrestricted HTML.

## 6. Content Versioning and Review Workflow

Version management is one of the most important parts of this module.

### 6.1 Initial submission

1. The user submits an article or experience.
2. The system creates a KnowledgeContent record.
3. The submitted data is stored as the first KnowledgeContentVersion.
4. The content status becomes `PENDING_REVIEW`.
5. The version is not publicly accessible.

### 6.2 Initial approval

1. Staff reviews the submitted version.
2. The version is marked as Approved.
3. The version becomes the published version.
4. The content status changes to `PUBLISHED`.

### 6.3 Initial rejection

1. Staff rejects the submitted version.
2. The version is marked as Rejected.
3. The content status becomes `REJECTED`.
4. The optional rejection reason is stored.
5. The content remains unavailable publicly.

### 6.4 Resubmission after rejection

A user may edit rejected content and submit it again.

The system creates a new version rather than overwriting the rejected version.

The content status returns to `PENDING_REVIEW`.

The previous rejected version and its review history remain preserved.

### 6.5 Editing published content

When the author edits published content:

1. A new version is created.
2. The new version enters review.
3. The content status changes to `PENDING_UPDATE_REVIEW`.
4. The existing published version remains publicly available.

If the new version is approved, it replaces the previous published version.

If it is rejected, the previous published version remains active and the content status returns to `PUBLISHED`.

The rejected candidate version and its rejection reason remain available in the internal history.

### 6.6 Review consistency

Review operations must be implemented transactionally.

The system must prevent:

- Two staff members approving conflicting versions simultaneously.
- A version being reviewed after it has already been processed.
- An outdated candidate version replacing a newer version.
- A deleted content item being published through an ongoing review operation.

Use database transactions and row-level locking where necessary.

## 7. KnowledgeTag Model

Tags are managed by staff.

### Main fields

- `id`: UUID primary key
- `name`: Tag name
- `slug`: Unique URL-friendly identifier
- `description`: Optional description
- `is_active`: Indicates whether the tag is available for new content
- `created_at`
- `updated_at`

### Tag behavior

- Tag names must be unique.
- Inactive tags cannot be selected for new submissions or edits.
- Existing content keeps its relationship with inactive tags.
- Renaming a tag changes its displayed name wherever that tag is used.
- Tags must not be physically deleted while associated content depends on them.

The relationship between KnowledgeContentVersion and KnowledgeTag is many-to-many.

Tags are associated with versions so that each reviewed version preserves its own tag selection.

## 8. Content and Author Management

The module must distinguish between content ownership and content review authority.

### Author permissions

Authors can:

- Create content when authorized for its content type.
- View their own submissions.
- Edit their own content.
- Delete their own content.
- View the review status of their submissions.
- View their saved content.

A user cannot modify or delete another user's content through author-level operations.

### Article submission authorization

Only users authorized through the platform's article-author selection process may submit articles.

This module consumes the result of that authorization process but does not manage author selection.

Experience submissions are available to registered users.

### Public author information

The `show_author_publicly` field controls whether author information is displayed publicly.

The default value is `false`.

When enabled, only approved and explicitly permitted author information may be exposed.

Private account information, phone numbers, and other sensitive user data must never be exposed through public content APIs.

## 9. Content Deletion

Authors may delete their own content without staff approval.

Deletion must immediately remove the content from public access.

The initial implementation should use soft deletion for the main content record.

This approach preserves version history and audit information while making the content unavailable to public queries.

When content is deleted:

- Public content queries must exclude it.
- Pending review operations must no longer be able to publish it.
- Associated bookmarks must no longer appear in users' saved-content lists.
- Historical versions and review records must remain available to authorized staff.
- The deletion operation must be recorded in the audit log.

Deletion of uploaded files should follow the platform's file lifecycle and retention rules. Files must not be deleted while still referenced by another valid record.

## 10. KnowledgeBookmark Model

This model stores users' saved articles and experiences.

### Main fields

- `id`: UUID primary key
- `user_id`: Reference to Accounts
- `content_id`: Reference to KnowledgeContent
- `created_at`

### Constraints

A user can save a content item only once.

A unique database constraint must exist on:

```text
(user_id, content_id)
```

Only published, non-deleted content can be saved.

When content becomes unavailable or is deleted, it must no longer appear in the user's saved-content list.

The initial implementation does not require separate bookmark categories or folders.

## 11. KnowledgeAuditEvent Model

This model records important operations for accountability and troubleshooting.

### Main fields

- `id`: UUID primary key
- `actor_id`: Nullable reference to the user performing the action
- `content_id`: Nullable reference to KnowledgeContent
- `version_id`: Nullable reference to KnowledgeContentVersion
- `action`: Action type
- `metadata`: JSON data containing relevant operation details
- `created_at`

### Recorded operations

At minimum:

- Content creation
- Content editing and version submission
- Content approval
- Content rejection
- Content deletion
- Tag creation
- Tag modification
- Tag deactivation
- Tag reactivation

Audit records must be append-only through normal application operations.

They must not contain unnecessary personal or sensitive information.

## 12. Business Services

The following services should contain the module's business logic.

### ContentService

Responsible for:

- Creating content.
- Creating new content versions.
- Editing content.
- Deleting content.
- Validating content ownership.
- Validating content-type submission authorization.

### ReviewService

Responsible for:

- Approving submitted versions.
- Rejecting submitted versions.
- Updating the main content status.
- Managing published-version references.
- Preventing conflicting review operations.

### TagService

Responsible for:

- Creating tags.
- Renaming tags.
- Activating and deactivating tags.
- Validating tag availability during submission.

### BookmarkService

Responsible for:

- Saving content.
- Removing saved content.
- Retrieving a user's saved content.
- Preventing duplicate bookmarks.

Business services must enforce the module's rules regardless of which API endpoint calls them.

## 13. Selectors and Read Operations

Selectors provide read-only database access.

They should include:

- Public published content list.
- Public content detail.
- Public content filtered by type.
- Public content filtered by tag.
- Public content search.
- Author's own content list.
- Author's content detail and version history.
- Staff review queue.
- Staff content detail and review history.
- Active tags.
- User's saved content.

Public selectors must always return the currently published version rather than a pending or rejected candidate version.

Deleted content must be excluded from all public and author-facing active-content queries.

## 14. API Design

API endpoints must follow the project's shared REST API conventions.

Suggested endpoint structure:

### Public endpoints

```text
GET /api/v1/knowledge/
GET /api/v1/knowledge/{content_id}/
GET /api/v1/knowledge/tags/
```

Public listing supports filtering by:

- Content type
- Tag
- Search term
- Pagination

Only published and non-deleted content may be returned.

### Author endpoints

```text
POST   /api/v1/knowledge/my-content/
GET    /api/v1/knowledge/my-content/
GET    /api/v1/knowledge/my-content/{content_id}/
PATCH  /api/v1/knowledge/my-content/{content_id}/
DELETE /api/v1/knowledge/my-content/{content_id}/
GET    /api/v1/knowledge/my-content/{content_id}/versions/
```

These endpoints must enforce ownership and content-type authorization.

### Bookmark endpoints

```text
GET    /api/v1/knowledge/bookmarks/
POST   /api/v1/knowledge/bookmarks/
DELETE /api/v1/knowledge/bookmarks/{content_id}/
```

### Staff endpoints

```text
GET    /api/v1/knowledge/staff/review-queue/
GET    /api/v1/knowledge/staff/{content_id}/
POST   /api/v1/knowledge/staff/{content_id}/approve/
POST   /api/v1/knowledge/staff/{content_id}/reject/
GET    /api/v1/knowledge/staff/tags/
POST   /api/v1/knowledge/staff/tags/
PATCH  /api/v1/knowledge/staff/tags/{tag_id}/
```

Staff endpoints must use dedicated serializers and permission checks.

The API must not expose internal review information through public serializers.

## 15. Authentication and Authorization

Authentication is owned by the Accounts module.

The Knowledge module must use the platform's existing authentication and authorization interfaces.

Authorization must be checked at both endpoint and object levels.

### Authorization rules

- Public users can read published content.
- Registered users can submit experiences.
- Authorized article authors can submit articles.
- Authors can manage their own content.
- Staff with the appropriate permission can review content.
- Staff with tag-management permission can manage tags.
- Staff with content-management permission can manage published content.

Staff permissions should be granular so that future staff responsibilities can be separated without redesigning the module.

The module must not create its own user or authentication system.

## 16. Cross-Module Integration

### Accounts

Accounts owns:

- User identity
- Authentication
- Account status
- Platform-wide roles and permissions

Knowledge references users through the established Accounts interface.

### Reports and Transparency

Reports and Transparency may consume published knowledge content for public reporting or content presentation.

The Knowledge module remains the authoritative source for its content and publication status.

### Common Infrastructure

The module uses shared platform infrastructure for:

- File management
- Permissions
- Standard exceptions
- Audit conventions where applicable

No beneficiary-family account or direct beneficiary interaction is required.

## 17. Transaction Management and Data Integrity

The following operations must be transactional:

- Initial content creation and first-version creation.
- New version submission.
- Review approval.
- Review rejection.
- Content deletion.
- Bookmark creation and removal.

Database constraints should enforce:

- Unique tag names and slugs.
- Unique content version numbers within each content item.
- Unique user/content bookmark pairs.
- Valid version references.
- Valid relationships between content and its versions.

Review services must lock the relevant content record when changing published and pending version references.

The system must prevent invalid states such as:

- A pending version being published without approval.
- A rejected initial submission being publicly accessible.
- A published content item referencing a deleted version.
- A deleted content item remaining publicly accessible.

## 18. File Management and Security

Images must use the platform's shared file-management infrastructure.

The module must not implement an independent file-storage system.

File validation must include:

- Allowed file types.
- File size limits.
- Actual file-content validation rather than trusting file extensions.
- Safe file naming.
- Image processing and metadata handling where required.
- Access restrictions for unpublished content.

Featured images and inline images must be associated with the relevant content version.

Unpublished content images must not be exposed through unrestricted public file URLs.

Rich-text content must be sanitized on the backend to prevent XSS and unsafe external content.

## 19. Error Handling

The module must use the platform's standard error-handling conventions.

Important business errors include:

- Content not found.
- Unauthorized content submission.
- User does not own the content.
- Content is not editable in its current state.
- Content is already under review.
- Version is no longer available for review.
- Content has been deleted.
- Inactive tag selected.
- Duplicate bookmark.
- Invalid rich-text content.

Error responses must be consistent with the shared API error format.

## 20. Testing Strategy

Tests must cover the module's business rules and security boundaries.

### Model and database tests

- Content-type validation.
- Version-number uniqueness.
- Tag uniqueness.
- Bookmark uniqueness.
- Valid version references.

### Workflow tests

- Initial submission.
- Initial approval.
- Initial rejection.
- Editing rejected content and resubmitting.
- Editing published content.
- Approval of an update.
- Rejection of an update while preserving the previous published version.
- Deletion of pending content.
- Deletion of published content.

### Authorization tests

- Public access to published content.
- Prevention of public access to unpublished content.
- Author ownership enforcement.
- Article submission authorization.
- Staff review permissions.
- Tag-management permissions.

### Security tests

- Rich-text sanitization.
- File validation.
- Prevention of unauthorized file access.
- Prevention of personal information exposure.

### Concurrency tests

Use PostgreSQL and transaction-aware tests to verify that simultaneous review operations cannot produce inconsistent publication states.

## 21. Implementation Order

Recommended implementation sequence:

1. Create the Django application and its basic structure.
2. Implement KnowledgeContent and KnowledgeContentVersion.
3. Implement content submission and version creation.
4. Implement review and publication workflows.
5. Implement tag management.
6. Implement public content APIs.
7. Implement author content-management APIs.
8. Implement bookmark functionality.
9. Implement staff review APIs and granular permissions.
10. Implement audit events.
11. Integrate shared file management.
12. Complete automated tests and security checks.

The implementation sequence may be adjusted to match the overall project development plan.

## 22. Final Technical Decisions

The following decisions are considered part of the initial technical design:

1. Articles and experiences use a shared content-management structure with a fixed content type.
2. Content data is stored in separate immutable versions.
3. A published version remains public while a new version is under review.
4. Rejected submissions can be edited and resubmitted.
5. Rejection reasons are optional.
6. User notifications for review results are not included in the initial release.
7. Public author information is optional and disabled by default.
8. Renaming a tag changes its displayed name on existing content.
9. Deactivated tags remain associated with existing content but cannot be selected for new submissions.
10. Both content types use the same initial content fields: title, optional summary, rich-text body, optional featured image, and optional inline images.
11. Users can delete their own content without staff approval.
12. Deleted content is removed from public access while historical records are retained.
13. Comments, likes, public forums, automated recommendations, and advanced multi-reviewer workflows are outside the initial scope.
14. The author-selection process for articles is outside this module.
15. User identity and platform-wide authorization remain owned by Accounts.

## 23. Completion Criteria

The Knowledge of Poverty Alleviation backend module is considered technically complete when:

- The application follows the shared backend architecture.
- Content types and versioning work correctly.
- Initial submissions and updates follow the review workflow.
- Published content remains available during update review.
- Rejected submissions can be corrected and resubmitted.
- Tag management follows the defined behavior.
- Public and private content access are properly separated.
- Bookmark functionality works correctly.
- Author ownership and staff permissions are enforced.
- Deletion preserves required historical records.
- File and rich-text security requirements are implemented.
- Cross-module boundaries are respected.
- Automated tests cover the important business and security rules.

---

**End of Document**
