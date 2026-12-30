# Accounts Backend Technical Design
## BaHam Charity Platform

**Document Status:** Initial Technical Design — Owner Review  
**Module:** Accounts  
**Framework:** Django + Django REST Framework  
**Architecture:** Modular Monolith  
**Related Documents:**
- `docs/modules/accounts.md`
- `docs/03-cross-module-analysis.md`
- `docs/backend-development-guidelines.md`

---

## 1. Purpose and Scope

This document defines the technical design of the Accounts Django application.

It covers:

- Database models and relationships.
- Internal application structure.
- Business services and query selectors.
- Authentication and authorization.
- API endpoints and contracts.
- Security requirements.
- Cross-module integration.
- Transaction management.
- Testing strategy.

The Accounts application is responsible for identity, authentication, public role management, and account lifecycle.

It must not own business data belonging to other modules.

## 2. Application Structure

The Accounts application should use the following structure:

```text
apps/
└── accounts/
    ├── migrations/
    │
    ├── models/
    │   ├── __init__.py
    │   ├── user.py
    │   ├── role.py
    │   ├── verification.py
    │   ├── account_history.py
    │   ├── deletion.py
    │   └── volunteer_profile.py
    │
    ├── services/
    │   ├── registration.py
    │   ├── authentication.py
    │   ├── phone_verification.py
    │   ├── role_management.py
    │   ├── account_status.py
    │   ├── account_deletion.py
    │   └── password_management.py
    │
    ├── selectors/
    │   ├── users.py
    │   ├── roles.py
    │   └── account_history.py
    │
    ├── serializers/
    ├── views/
    ├── permissions.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    └── tests/
        ├── test_models.py
        ├── test_registration.py
        ├── test_authentication.py
        ├── test_roles.py
        ├── test_account_status.py
        ├── test_account_deletion.py
        ├── test_permissions.py
        └── test_api.py
```

The structure may be extended when justified by implementation complexity.

## 3. Database Design

PostgreSQL is the primary database.

UUID is used as the primary key for the Accounts domain models.

### 3.1 User Model

A custom Django User Model must be implemented using `AbstractBaseUser` and `PermissionsMixin`.

Proposed fields:

| Field | Type | Constraints / Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `phone_number` | CharField | Unique, nullable only after anonymization |
| `first_name` | CharField | Required during registration |
| `last_name` | CharField | Required during registration |
| `status` | CharField | Active, Deactivated, Blocked |
| `is_staff` | Boolean | Django Admin access eligibility |
| `is_superuser` | Boolean | Django superuser privilege |
| `date_joined` | DateTime | Account creation time |
| `last_login` | DateTime | Last successful login |

Implementation rules:

- `phone_number` is the authentication identifier.
- Phone numbers must be normalized to a consistent international format before storage.
- Password storage and verification must use Django's password hashing mechanisms.
- A custom UserManager must handle user creation and superuser creation.
- Account status is the authoritative account lifecycle state.
- The Django authentication integration must expose an appropriate `is_active` property derived from the account status.
- The authentication system must reject Deactivated and Blocked accounts.
- The phone number may become null during account anonymization. Deletion must use soft/anonymized deletion (keeping the User row in the database while clearing personal fields) so that PROTECT foreign-key constraints in financial and audit modules remain intact.

The User model must be configured as `AUTH_USER_MODEL` before the first database migration.

### 3.2 Role Model

Stores public platform roles.

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `code` | SlugField | Unique stable identifier |
| `name` | CharField | Display name |
| `description` | TextField | Role description |
| `is_active` | Boolean | Availability |
| `created_at` | DateTime | Creation time |

Initial role records:

- `donor`
- `volunteer`
- `organization_representative`

Roles are stored in the database and initialized through controlled data migrations or seed operations.

Although the model supports adding roles in the future, public users must never be allowed to create roles or grant themselves arbitrary permissions.

Role codes must remain stable and must not be used as substitutes for staff permissions.

### 3.3 UserRole Model

Represents the many-to-many relationship between users and public roles.

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `user` | ForeignKey | User reference |
| `role` | ForeignKey | Role reference |
| `is_active` | Boolean | Role activation state |
| `assigned_at` | DateTime | Assignment time |
| `activated_at` | DateTime | Activation time |

Constraints:

- A user cannot have duplicate assignments of the same role.
- A unique constraint must exist on `(user, role)`.
- Role assignment must follow the activation rules defined in the Accounts requirements document.

Organization registration and approval remain separate from public role assignment.

### 3.4 PhoneVerification Model

Stores phone verification challenges.

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `phone_number` | CharField | Target phone number |
| `code_hash` | CharField | Hashed verification code |
| `purpose` | CharField | Verification purpose |
| `expires_at` | DateTime | Expiration time |
| `attempt_count` | PositiveInteger | Verification attempts |
| `consumed_at` | DateTime | Successful consumption time |
| `created_at` | DateTime | Creation time |

Rules:

- Raw verification codes must never be stored in the database.
- Codes must expire after a configurable period.
- Verification attempts and resend requests must be rate-limited.
- A successful verification challenge must be single-use.
- Verification challenges must be bound to their intended purpose.
- Registration verification must not be reusable for unrelated operations.

The SMS provider must be accessed through a dedicated service interface rather than directly from API views.

### 3.5 AccountStatusHistory Model

Stores account status changes.

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `user` | ForeignKey | Affected account |
| `old_status` | CharField | Previous status |
| `new_status` | CharField | New status |
| `changed_by` | ForeignKey | Responsible staff member, nullable for system operations |
| `reason` | TextField | Optional reason |
| `created_at` | DateTime | Change time |

Status changes and their history records must be created atomically.

History records must not be deleted merely because an account is anonymized.

### 3.6 AccountDeletionRequest Model

Tracks user-initiated deletion operations.

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `user` | ForeignKey | Account being deleted |
| `status` | CharField | Processing state |
| `requested_at` | DateTime | Request time |
| `processed_at` | DateTime | Processing start |
| `completed_at` | DateTime | Completion time |
| `failure_reason` | TextField | Internal processing error, when applicable |

Suggested processing states:

- Confirmed
- Processing
- Completed
- Failed

The request does not require staff approval.

The deletion service must disable authentication immediately after confirmed submission and then perform the required anonymization and retention operations.

Financial and legally necessary records must remain consistent.

### 3.7 VolunteerProfile Model

Role-specific information must remain separate from the general User model.

A VolunteerProfile may be implemented within Accounts for information specifically associated with the user's volunteer identity.

Its initial structure may include:

| Field | Type | Purpose |
|---|---|---|
| `id` | UUID | Primary key |
| `user` | OneToOneField | User reference |
| `profile_data` | JSONField | Approved volunteer-specific profile attributes |
| `created_at` | DateTime | Creation time |
| `updated_at` | DateTime | Last update |

The exact volunteer attributes must follow the approved role requirements.

Actual offers, resources submitted through Smart Charity, coordination records, and participation workflows remain owned by Smart Charity.

Organization profiles and representative relationships remain owned by Charity Ecosystem.

The JSON field must not become a general storage location for unrelated business data.

## 4. Model Relationships

The primary relationships are:

```text
User
 ├── UserRole
 │     └── Role
 │
 ├── AccountStatusHistory
 │
 ├── AccountDeletionRequest
 │
 └── VolunteerProfile
```

PhoneVerification remains independent because verification may occur before a User record exists.

## 5. Business Services

Business operations must be implemented through dedicated services.

### 5.1 RegistrationService

Responsibilities:

- Validate registration eligibility.
- Validate a successful, unused phone verification challenge.
- Create the User account.
- Consume the verification challenge.
- Initialize the account with the appropriate status.
- Ensure registration cannot be completed twice using the same verification challenge.

### 5.2 AuthenticationService

Responsibilities:

- Authenticate users using mobile number and password.
- Reject inactive accounts.
- Issue and manage authentication tokens.
- Handle logout and token revocation.
- Apply login protection and rate limiting.

### 5.3 PhoneVerificationService

Responsibilities:

- Generate verification codes.
- Store hashed codes.
- Request SMS delivery through the notification provider interface.
- Validate codes.
- Enforce expiration and attempt limits.
- Prevent reuse of consumed challenges.

### 5.4 RoleManagementService

Responsibilities:

- Retrieve available public roles.
- Assign roles to users.
- Validate role activation requirements.
- Prevent duplicate assignments.
- Prevent unauthorized role creation or privilege escalation.

Role-specific business data must be handled by its owning module or its designated profile component.

### 5.5 AccountStatusService

Responsibilities:

- Change account status.
- Validate permitted transitions.
- Record status history.
- Revoke active authentication sessions when required.
- Ensure status changes and history records are atomic.

### 5.6 AccountDeletionService

Responsibilities:

- Process confirmed deletion requests.
- Disable account authentication.
- Coordinate anonymization.
- Preserve required financial and legal records.
- Handle related records without violating other module ownership.
- Record completion or processing failure.

Deletion must not directly delete records owned by other modules.

Other modules must provide appropriate anonymization or retention operations through agreed interfaces.

### 5.7 PasswordManagementService

Responsibilities:

- Change an authenticated user's password.
- Initiate password recovery.
- Verify recovery challenges.
- Set a new password securely.
- Revoke existing sessions when required.

Password recovery must use a separate verification purpose and must not reuse registration verification challenges.

## 6. Selectors

Selectors are read-only query components.

| Selector | Responsibility |
|---|---|
| `users.py` | User lookup, search, and account information |
| `roles.py` | Available roles and assigned user roles |
| `account_history.py` | Account status history |

Selectors must not modify database records or implement business workflows.

The unified dashboard must not cause Accounts to duplicate information owned by Donations, Smart Charity, or other modules.

Each domain module remains responsible for providing its own activity data.

## 7. Authentication Architecture

### 7.1 Authentication Technology

Use Django REST Framework with Simple JWT.

JWT token management must be isolated behind the authentication service and API layer.

Other modules must not depend on token generation or token storage details.

### 7.2 Token Configuration

Use:

- Short-lived Access Tokens.
- Refresh Tokens.
- Refresh Token Rotation.
- Refresh Token Blacklisting.
- Configurable token lifetimes.

Exact token lifetimes must be configured centrally and can be adjusted without changing module business logic.

### 7.3 Browser Token Storage

For browser-based clients, tokens should be transported using secure cookies:

- `HttpOnly`
- `Secure` in production
- Appropriate `SameSite` configuration
- Appropriate cookie expiration

Because Simple JWT does not provide a complete cookie-based browser session implementation by itself, the project must implement a dedicated cookie integration layer.

CSRF protection must be enforced for state-changing requests when cookie authentication is used.

The design must support other clients, such as a future mobile application, without changing the Accounts business services.

## 8. Authorization Architecture

### 8.1 Public Roles

Public roles are managed through Role and UserRole.

They represent user participation capabilities and must not grant staff or technical privileges.

### 8.2 Staff Permissions

Use Django Groups and Permissions as the foundation of staff authorization.

Module-specific permissions must be defined by their owning Django applications.

Examples:

- `accounts.view_user`
- `accounts.block_user`
- `accounts.deactivate_user`
- `accounts.reactivate_user`
- `accounts.view_account_history`

Groups may collect multiple permissions according to staff responsibilities.

### 8.3 Technical Administration

Technical administration remains separate from operational staff permissions.

Django Admin is the initial technical administration interface.

The `is_staff` field controls eligibility for Django Admin access; it does not automatically grant unrestricted operational permissions.

Superuser access must be restricted to authorized technical administrators.

### 8.4 Object-Level Authorization

Access to individual records must be checked where required.

For example, organization-specific report access must be validated against the active representative relationship owned by Charity Ecosystem.

Accounts provides identity information but must not independently implement another module's business authorization rules.

### 8.5 Security Defaults

- Deny access by default.
- Enforce permissions on the backend.
- Never trust frontend role or permission claims.
- Prevent public users from assigning staff privileges.
- Log sensitive administrative operations.
- Revoke access when staff privileges or account status change.

## 9. API Design

Base URL:

`/api/v1/accounts/`

### 9.1 Authentication and Registration

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register/` | Create an account after valid verification |
| POST | `/auth/request-verification/` | Request a verification code |
| POST | `/auth/verify-phone/` | Verify a phone number |
| POST | `/auth/resend-code/` | Request another code |
| POST | `/auth/login/` | Authenticate using phone and password |
| POST | `/auth/refresh/` | Refresh access token |
| POST | `/auth/logout/` | Revoke the current refresh session |

### 9.2 Account Management

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/me/` | Retrieve current account |
| PATCH | `/me/` | Update permitted profile fields |
| POST | `/me/password/change/` | Change password |
| POST | `/auth/password/reset/request/` | Initiate password recovery |
| POST | `/auth/password/reset/confirm/` | Complete password recovery |
| GET | `/me/roles/` | Retrieve assigned roles |
| POST | `/me/roles/` | Request assignment of a public role |
| POST | `/me/deletion-requests/` | Confirm account deletion |

### 9.3 Staff Account Management

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/staff/users/` | Search and list accounts |
| GET | `/staff/users/{id}/` | Retrieve account details |
| GET | `/staff/users/{id}/history/` | Retrieve account status history |
| POST | `/staff/users/{id}/block/` | Block an account |
| POST | `/staff/users/{id}/deactivate/` | Deactivate an account |
| POST | `/staff/users/{id}/reactivate/` | Reactivate an account |

All staff endpoints require explicit backend permission checks.

Staff must not receive API operations for editing personal profile fields on behalf of users.

### 9.4 API Contract Rules

- Use JSON request and response bodies.
- Use UUID resource identifiers.
- Use appropriate HTTP status codes.
- Validate all incoming data.
- Do not expose password hashes, verification hashes, tokens, or internal security data.
- Use a consistent documented error structure.
- Paginate potentially large list responses.
- Keep API serializers separate from database model definitions.
- Generate OpenAPI documentation.

Authentication cookies must be handled according to the authentication configuration rather than exposed as ordinary response fields.

## 10. Cross-Module Integration

### 10.1 Donations

Accounts provides:

- User identity.
- Authentication context.
- Public role information.

Donations owns payment records, donation tracking, allocation, and donor-specific financial information.

Accounts must not duplicate donation calculations.

### 10.2 Smart Charity

Accounts provides user identity and public role information.

Smart Charity owns offers, coordination workflows, and participation records.

The VolunteerProfile must not duplicate offer or coordination data.

### 10.3 Charity Ecosystem

Accounts owns the representative's user identity and public role.

Charity Ecosystem owns:

- Organization records.
- Representative-to-organization relationships.
- Organization registration and review.
- Representative changes.

### 10.4 Reports and Transparency

Accounts provides identity and role information for audience selection and access control.

Reports owns announcements and reports.

Organization-specific access must use the active representative relationship supplied by Charity Ecosystem.

### 10.5 Shared Notifications

Accounts uses shared notification infrastructure for phone verification and password recovery.

It must not implement an independent SMS delivery system.

Notification delivery must be accessed through a provider interface so that the SMS provider can be changed without rewriting registration and authentication services.

## 11. Transaction Management

Use Django `transaction.atomic` for operations that must succeed or fail together.

Examples:

- User creation and verification challenge consumption.
- Role assignment.
- Account status change and history creation.
- Account deletion request confirmation and account deactivation.

External operations, such as SMS delivery, must not be executed inside long-running database transactions.

Use transaction commit hooks or a suitable background task mechanism to trigger external delivery after successful database commits.

Operations that may be retried must be designed to avoid duplicate accounts, role assignments, or deletion requests.

## 12. Error Handling

Use consistent application-level error codes.

Examples:

| Error Code | Meaning |
|---|---|
| `INVALID_CREDENTIALS` | Invalid phone number or password |
| `PHONE_ALREADY_REGISTERED` | Phone number already belongs to an account |
| `INVALID_VERIFICATION_CODE` | Verification failed |
| `VERIFICATION_EXPIRED` | Verification challenge expired |
| `VERIFICATION_LIMIT_EXCEEDED` | Too many attempts |
| `ACCOUNT_BLOCKED` | Account is blocked |
| `ACCOUNT_DEACTIVATED` | Account is deactivated |
| `PERMISSION_DENIED` | User lacks required permission |
| `ROLE_ALREADY_ASSIGNED` | Role already exists on account |
| `INVALID_ROLE` | Role is unavailable or invalid |

Error messages must not reveal whether an arbitrary phone number belongs to an account when doing so could expose private account information.

## 13. Security Requirements

The implementation must include:

- Secure password hashing.
- Phone verification expiration and attempt limits.
- Login rate limiting.
- Password recovery protection.
- Secure cookie configuration.
- CSRF protection for cookie-authenticated state-changing requests.
- Refresh token rotation and revocation.
- Backend authorization checks.
- Protection against user enumeration.
- Safe handling of account deletion.
- No secrets or credentials in source control.
- No sensitive values in application logs.

SMS provider credentials and other secrets must be stored in environment-based configuration.

## 14. Testing Strategy

### 14.1 Model Tests

Test:

- User creation and phone uniqueness.
- Phone normalization.
- Role assignment uniqueness.
- Account status behavior.
- Account history creation.
- Deletion request lifecycle.

### 14.2 Service Tests

Test:

- Successful registration.
- Reuse of consumed verification challenges.
- Invalid and expired verification codes.
- Successful and unsuccessful authentication.
- Role activation rules.
- Invalid account status transitions.
- Account anonymization and retention behavior.
- Password recovery and session revocation.

### 14.3 API Tests

Test:

- Authentication requirements.
- Request validation.
- Response contracts.
- Cookie and CSRF behavior.
- Staff permission restrictions.
- User access to only their own account.
- Protection against unauthorized role assignment.

### 14.4 Integration Tests

Test interactions with:

- Shared notification infrastructure.
- Charity Ecosystem representative relationships.
- Donations account references.
- Other modules that consume account identity and role information.

## 15. Implementation Order

The Accounts application should be implemented in this order:

1. Custom User Model and UserManager.
2. Role and UserRole models.
3. PhoneVerification model and verification service.
4. Registration and authentication services.
5. JWT and secure cookie integration.
6. Profile and role APIs.
7. Staff Groups and Permissions integration.
8. Account status management and history.
9. Password management and recovery.
10. Account deletion and anonymization.
11. API documentation.
12. Automated tests and integration tests.

The Custom User Model must be completed before the first project database migration.

## 16. Design Constraints

The following constraints must be preserved:

- Accounts owns identity and authentication.
- Other modules own their domain-specific records.
- Public roles and staff permissions remain separate.
- Role-specific data must not be mixed into general user information.
- Token implementation details must remain isolated.
- Cross-module operations must use explicit interfaces.
- Account deletion must preserve required records.
- Authorization must be enforced server-side.

## 17. Completion Criteria

The Accounts implementation is considered ready for integration when:

- The custom user model is operational.
- Registration and phone verification work correctly.
- Authentication and token revocation work correctly.
- Public roles can be assigned according to their activation rules.
- Staff permissions are enforced.
- Account status changes are auditable.
- Account deletion preserves required historical records.
- API documentation is available.
- Automated tests pass.
- Cross-module interfaces are documented and tested.

---

**End of Document**