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
- View donation history and progress of individual donations.
- View completed donation reports and personal donation statistics.
- Receive donation-related notifications.

#### Volunteer

A volunteer is a user who chooses to maintain an optional volunteer profile listing their skills, expertise, and available resources.

Important clarification:
- Having the **Volunteer** role is **optional** and is **not a prerequisite** for submitting non-financial offers in the **Smart Charity** module. Any registered user can submit offers in Smart Charity.

Capabilities:
- Register skills, areas of expertise, and available resources.
- Submit collaboration offers and track statuses.
- View completed participation history and personal performance statistics.

#### Organization Representative

An organization representative is an individual who represents a charitable or Jihadi organization.

Capabilities:
- Submit organization information, activity areas, and geographic coverage.
- Submit and track an organization registration request.
- View the published organization profile after approval and submit correction requests.

Organization information must be reviewed by staff before publication.

### 2.2 Internal Administrative Access

- **Staff:** responsible for operational and content management.
- **Technical Administrator:** responsible for technical and system administration.

These permissions must be assigned internally and must not be selectable during public registration.

### 2.3 Beneficiary Families

Beneficiary families do not register on the platform, do not have user accounts or roles, and are managed through the organization's internal processes.

---

## 3. Registration and Authentication

### 3.1 Registration

Requires first name, last name, mobile phone number, password, and mobile phone verification via SMS verification code. The mobile phone number is the primary account identifier.

### 3.2 Initial Account Creation

After successful verification, the system creates one user account available for authentication and dashboard access. Users are not required to select a role during registration.

### 3.3 Authentication

Users authenticate using their registered mobile phone number and password.

---

## 4. Role Management

### 4.1 Multiple Roles per Account

A user can hold Donor, Volunteer, and Organization Representative roles simultaneously on one account.

### 4.2 Role Activation and Approval

- **Donor:** can be activated by the user without staff approval.
- **Volunteer:** optional role activated after completing the required volunteer profile information (not mandatory for Smart Charity offers).
- **Organization Representative:** role activation is separate from organization profile approval and publication.

### 4.3 Role-Specific Information

General account information belongs to the user account; volunteer skills belong to the volunteer profile; organization details belong to the organization entity owned by Charity Ecosystem.

---

## 5. User Dashboard

BaHam uses a unified user dashboard displaying sections relevant to each user's active roles, including personal profile, role management, notifications, personal performance reports, account settings, account deletion request, and secure logout.

---

## 6. Staff Dashboard

- Initially one operational staff member; architecture supports multiple staff members with granular permissions.
- Staff can search/view users and block, deactivate, or reactivate accounts (with audit history).
- Staff cannot edit users' personal profile information (name, mobile number, etc.).

---

## 7. Technical Administration

Separate from the staff dashboard (initially Django Admin). Protected and restricted to authorized technical administrators.

---

## 8. Access Control and Security

- RBAC separating public user roles, staff permissions, and technical admin permissions.
- Sensitive administrative actions are recorded in audit logs.
- Beneficiary identities are never exposed to donors.

---

## 9. Account Deletion and Data Retention

- User-initiated deletion disables authentication immediately and performs soft/anonymized deletion so foreign-key integrity and required financial/legal/audit records remain preserved.

---

## 10. Current Module Status

Aligned with `docs/03-cross-module-analysis.md`, `docs/backend/accounts-design.md`, and implemented in `backend/apps/accounts/`.
