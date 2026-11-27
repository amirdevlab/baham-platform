
# Accounts Module

## 1. Overview

The Accounts module manages user registration, authentication, account lifecycle, role management, user dashboards, and access control in the BaHam platform.

The module must support multiple roles for a single user account while maintaining a centralized identity and separate role-specific information.

### Main Design Principles

- Each person has only one user account.
- A single account can have multiple roles.
- Users can add new roles at any time after registration.
- Role-specific information is stored separately from general account information.
- Beneficiary families do not have accounts or roles in the platform.
- Staff access is separate from public user roles.
- Technical administration is separate from operational staff management.
- Important administrative actions must be logged.
- Financial and legally necessary records must remain reliable even when a user deletes their account.

---

## 2. User Types and Roles

The platform distinguishes between public participation roles and internal administrative access.

### 2.1 Public User Roles

#### Donor

A donor is a user who provides financial contributions to the organization.

Capabilities:

- Make financial contributions.
- View donation history.
- Track the progress of individual donations.
- View completed donation reports.
- View personal donation statistics.
- Receive donation-related notifications.

#### Volunteer

A volunteer is a user who offers non-financial resources or services.

Examples include:

- Professional skills.
- Time and voluntary work.
- Equipment and facilities.
- Goods and supplies.
- Other available resources.

Capabilities:

- Register skills and areas of expertise.
- Specify available resources.
- Submit collaboration requests.
- Track request statuses.
- View completed participation history.
- View personal performance statistics.

Volunteer coordination is initially handled by the organization's staff. Automatic matching is not required in the first version.

#### Organization Representative

An organization representative is an individual who represents a charitable or Jihadi organization.

Capabilities:

- Submit organization information.
- Specify activity areas and geographic coverage.
- Submit an organization registration request.
- Track the review status.
- View the published organization profile after approval.
- Submit correction requests when necessary.

Organization information must be reviewed by staff before publication.

### 2.2 Internal Administrative Access

Internal administrative access is not a public user role.

It includes:

- Staff: responsible for operational and content management.
- Technical Administrator: responsible for technical and system administration.

These permissions must be assigned internally and must not be selectable during public registration.

### 2.3 Beneficiary Families

Beneficiary families:

- Do not register on the platform.
- Do not have user accounts.
- Do not have platform roles.
- Are managed through the organization's internal processes.

---

## 3. Registration and Authentication

### 3.1 Registration

The initial registration process requires:

- First name.
- Last name.
- Mobile phone number.
- Password.
- Mobile phone verification through an SMS verification code.

The mobile phone number is the primary account identifier.

### 3.2 Initial Account Creation

After successful verification:

1. The system creates one user account.
2. The account becomes available for authentication.
3. The user can access the personal dashboard.
4. The user can add participation roles whenever needed.

Users are not required to select a role during registration.

### 3.3 Authentication

Users authenticate using their registered mobile phone number and password.

Additional security mechanisms, such as password recovery, session management, and login protection, must be considered during implementation.

---

## 4. Role Management

### 4.1 Multiple Roles per Account

A user can have multiple roles simultaneously.

For example, one account may have:

- Donor.
- Volunteer.
- Organization Representative.

The system must not require separate accounts for different roles.

### 4.2 Adding Roles

Users can add new roles at any time from their personal dashboard.

The process is:

1. The user selects a new role.
2. The system requests any role-specific information.
3. The user submits the required information.
4. The role becomes available according to its activation requirements.

### 4.3 Role Activation and Approval

Public roles do not require a separate staff approval process merely to be added to an account.

Initial activation rules:

- Donor: can be activated by the user without staff approval.
- Volunteer: can be activated after the user completes the required volunteer information.
- Organization Representative: the user can register the organization and submit its information without staff approval of the role itself.

Important distinction:

Organization registration and publication are separate from role activation.

An organization profile must be reviewed by staff before it is publicly published.

The staff member can approve, reject, or request corrections to organization information.

### 4.4 Role-Specific Information

General account information must be stored separately from role-specific information.

For example:

- General account information belongs to the user account.
- Volunteer skills belong to the volunteer profile.
- Organization details belong to the organization entity.
- The representative's relationship with an organization is stored separately.

This design avoids duplicating personal information and supports future expansion.

---

## 5. User Dashboard

### 5.1 Unified Dashboard

BaHam uses a unified user dashboard.

A user with multiple roles accesses one dashboard and can view activities associated with all active roles.

The dashboard displays only the sections relevant to the user's roles.

### 5.2 Shared Features

All users have access to:

- Main dashboard.
- Personal profile.
- Role management.
- Notifications.
- Personal performance reports.
- Account settings.
- Account deletion request.
- Secure logout.

### 5.3 Donor Features

- Donation history.
- Donation amounts and dates.
- Donation progress tracking.
- Completed donation reports.
- Total confirmed donation amount.
- Donation-related notifications.

Donors must not receive personal or identifying information about beneficiary families.

### 5.4 Volunteer Features

- Skills and expertise.
- Available time and resources.
- Collaboration requests.
- Request statuses.
- Participation history.
- Completed services.
- Personal performance statistics.

### 5.5 Organization Representative Features

- Organization registration requests.
- Organization information.
- Activity areas.
- Geographic coverage.
- Review status.
- Published organization profile.
- Correction requests.

### 5.6 Personal Performance Reports

Performance statistics must be generated from actual recorded platform activities.

Examples:

For donors:
- Number of successful donations.
- Total confirmed donation amount.
- Number of completed donation cases.
- Current donation statuses.

For volunteers:
- Number of completed participations.
- Services provided.
- Recorded hours of collaboration.
- Pending and completed requests.

Users must not be able to manually modify their calculated performance statistics.

---

## 6. Staff Dashboard

### 6.1 Staff Structure

The initial version assumes only one staff member.

This staff member is responsible for all operational areas of the platform.

The architecture must nevertheless support adding more staff members and assigning different permissions in the future.

### 6.2 Staff Capabilities

The staff dashboard provides access to all operational modules, including:

- User management.
- Donation management.
- Volunteer management.
- Organization review and management.
- Content management.
- Knowledge and experience management.
- Cooperative management.
- Reports and transparency management.
- Planning and support programs.

### 6.3 User Management Permissions

The staff member can:

- Search for users.
- View user accounts.
- View relevant user activities.
- Block user accounts.
- Deactivate user accounts.
- Reactivate accounts when authorized.

The staff member cannot:

- Edit users' personal profile information.
- Change users' names.
- Change users' mobile phone numbers.
- Modify other personal information on behalf of users.

Users can manage their own editable profile information.

### 6.4 Account Status Management

User accounts must support these statuses:

- Active: the user can access the platform.
- Deactivated: access is temporarily disabled.
- Blocked: access is restricted due to an administrative decision.

Changes to account status must be recorded in the audit log.

The system should record:

- The responsible staff account.
- The previous status.
- The new status.
- The date and time.
- The reason for the change, when provided.

---

## 7. Technical Administration

Technical administration is separate from the staff dashboard.

In the initial implementation, Django Admin can be used as the technical and internal administration interface.

Technical administration may include:

- Administrative account management.
- Permission configuration.
- Inspection of system records.
- Technical logs and error investigation.
- System maintenance.
- Technical configuration.

Django Admin is not itself a complete infrastructure monitoring or backup solution.

Technical access must be protected and separated from ordinary operational staff access.

---

## 8. Access Control and Security

### 8.1 Separation of Responsibilities

The system must distinguish between:

- Public user roles.
- Staff permissions.
- Technical administrative permissions.

A public user must never be able to grant themselves staff or technical privileges.

### 8.2 Role-Based Access Control

The platform should use Role-Based Access Control (RBAC).

Roles represent responsibilities, while permissions define specific actions.

The initial system can provide one staff member with all required operational permissions.

However, the permission structure must support future separation of responsibilities.

### 8.3 Audit Logging

Important administrative actions must be recorded.

Examples:

- Blocking or deactivating an account.
- Reactivating an account.
- Approving or rejecting an organization.
- Changing donation progress.
- Publishing or archiving content.

Audit records should identify the actor, action, affected record, and timestamp.

### 8.4 Privacy

- Beneficiary identities must not be exposed to donors.
- Users can only access their own personal dashboard and records.
- Staff access must be limited to operational requirements.
- Technical access must be protected.
- Sensitive operations must be logged.

---

## 9. Account Deletion and Data Retention

### 9.1 User-Initiated Account Deletion

Users must be able to request deletion of their own accounts.

The deletion process must include:

1. The user initiates an account deletion request.
2. The system displays a clear warning about the consequences.
3. The user confirms the request.
4. The account is disabled and can no longer be used for authentication.
5. Personal information eligible for deletion is deleted or anonymized.
6. Financial and legally necessary records are retained when required.

### 9.2 Financial Record Preservation

Deleting an account must not destroy essential financial and accounting records.

Examples of records that may need to be retained:

- Confirmed donation transactions.
- Payment references.
- Accounting records.
- Financial reports.
- Required audit records.

Retained records must not unnecessarily expose the identity of the deleted user.

### 9.3 Anonymization

Where retention is necessary, personal identifiers should be removed or replaced with anonymized references whenever legally and operationally appropriate.

The system must preserve the integrity of financial records while minimizing retained personal information.

### 9.4 Related Records

Account deletion must be handled carefully when the account is associated with:

- Donations.
- Volunteer participation.
- Organization representation.
- Published content.
- Audit logs.

Related records must follow the appropriate retention, ownership, and anonymization rules.

Permanent deletion must not break financial reports, historical statistics, or required audit trails.

Detailed retention periods and legal requirements must be determined before implementation.

---

## 10. Future Extensibility

The module should support future requirements without requiring major architectural changes.

Potential future capabilities:

- Multiple staff members.
- Fine-grained staff permissions.
- Multiple organizations managed by one representative.
- Additional public participation roles.
- More advanced account verification.
- Enhanced security and authentication mechanisms.

These features do not all need to be implemented in the first release.

---

## 11. Current Module Status

| Area | Status |
|---|---|
| Account structure | Defined |
| Public user roles | Defined |
| Multiple roles per account | Defined |
| Registration flow | Initially defined |
| Role activation rules | Defined |
| Organization publication approval | Defined |
| Unified user dashboard | Defined |
| Staff dashboard | Defined |
| Technical administration separation | Defined |
| User account permissions | Defined |
| Account deletion policy | Defined |
| Financial record preservation | Defined |
| Audit logging requirements | Defined |
| Detailed database schema | Pending |
| API design | Pending |
| Detailed retention periods | Pending |
| Implementation | Pending |
