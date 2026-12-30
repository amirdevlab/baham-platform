

# BaHam Product Backlog

**Document:** Product Backlog  
**Project:** BaHam Charity Platform  
**Version:** 0.1 — Initial Draft  
**Scope:** Minimum Viable Product (MVP)  
**Status:** Initial Product Backlog — Owner Review

---

## 1. Purpose

This document defines the prioritized Product Backlog for the initial release of the BaHam Charity Platform.

It translates the approved module requirements and cross-module analysis into structured Epics and User Stories.

The Product Backlog is intended to:

- Define the functional scope of the MVP.
- Describe requirements from the perspective of users and staff.
- Establish acceptance criteria for each User Story.
- Prioritize development work.
- Identify dependencies between features and modules.
- Provide a foundation for Sprint Planning and implementation.

This document does not define the technical implementation details of individual features.

## 2. Scope and Prioritization

### 2.1 MVP Scope

The initial release focuses on delivering the essential capabilities required for BaHam to operate its primary charitable activities through the platform.

Features that are not essential to the initial operation may be recorded in the Future Backlog.

### 2.2 Priority Definitions

| Priority | Meaning |
|---|---|
| Must Have | Essential for the initial release. |
| Should Have | Important, but the MVP can operate without it temporarily. |
| Could Have | Useful improvement with lower priority. |
| Won't Have for Now | Explicitly excluded from the initial release. |

Priorities may be revised by the Product Owner.

### 2.3 User Story Format

User Stories follow this format:

**As a [user type], I want [capability], so that [benefit].**

Each User Story includes acceptance criteria that define the expected behavior and conditions for completion.

---

# 3. Product Epics and User Stories

## EP-01 — Accounts and Authentication

**Objective:** Provide centralized user identity, authentication, account management, and public role management.

### US-001 — User Registration

**As a** visitor,  
**I want** to create a BaHam account,  
**so that** I can use the platform's registered-user features.

**Acceptance Criteria:**
- Registration requires first name, last name, mobile phone number, and password.
- The mobile phone number must be verified through an SMS verification code.
- A user account is created only after successful verification.
- The mobile phone number is the primary account identifier.
- A user cannot register multiple accounts using the same mobile phone number.

**Priority:** Must Have

### US-002 — User Authentication

**As a** registered user,  
**I want** to log in using my credentials,  
**so that** I can securely access my account.

**Acceptance Criteria:**
- Users can authenticate using their registered mobile phone number and password.
- Invalid credentials must not grant access.
- Users can securely log out.
- Inactive or blocked accounts cannot authenticate.

**Priority:** Must Have

### US-003 — Account Profile Management

**As a** registered user,  
**I want** to view and manage my personal account information,  
**so that** my account information remains accurate.

**Acceptance Criteria:**
- Users can view their personal account information.
- Users can update editable profile information.
- General account information is stored separately from role-specific information.
- Account information is accessible only to its owner and authorized staff according to permissions.

**Priority:** Must Have

### US-004 — Multiple Public Roles

**As a** registered user,  
**I want** to add multiple participation roles to my account,  
**so that** I can participate in different areas of BaHam using one account.

**Acceptance Criteria:**
- A user can have multiple public roles simultaneously.
- Users are not required to select a role during registration.
- Donor role activation does not require staff approval.
- Volunteer role activation requires completion of the required volunteer information.
- Organization Representative role activation is separate from organization profile approval.
- Beneficiary families are not assigned platform accounts or roles.

**Priority:** Must Have

### US-005 — Account Deletion

**As a** registered user,  
**I want** to request deletion of my account,  
**so that** I can stop using the platform and have eligible personal information removed.

**Acceptance Criteria:**
- Users can initiate account deletion from their dashboard.
- The system displays the consequences before confirmation.
- After confirmation, the account is disabled and cannot authenticate.
- Eligible personal information is deleted or anonymized.
- Financial, legal, and required audit records are retained when necessary.
- Related records must remain consistent.

**Priority:** Should Have

### US-006 — Account Status Management

**As an** authorized staff member,  
**I want** to block, deactivate, and reactivate user accounts,  
**so that** account access can be managed when necessary.

**Acceptance Criteria:**
- Authorized staff can view and search user accounts.
- Authorized staff can change account status.
- Staff cannot directly edit users' personal profile details.
- Important status changes are recorded with the responsible staff member and timestamp.
- The system supports recording a reason when provided.
- Inactive and blocked accounts cannot authenticate.

**Priority:** Must Have

---

## EP-02 — User Dashboard

**Objective:** Provide a unified dashboard that presents activities and information relevant to each user's active roles.

### US-007 — Unified User Dashboard

**As a** registered user,  
**I want** to access one unified dashboard,  
**so that** I can manage all my platform activities in one place.

**Acceptance Criteria:**
- Each user has one personal dashboard.
- Dashboard sections are displayed according to the user's active roles.
- Users with multiple roles can access the relevant sections without switching accounts.
- Users cannot access another user's private dashboard information.

**Priority:** Must Have

### US-008 — Donor Dashboard

**As a** donor,  
**I want** to view my donation history and consumption progress,  
**so that** I can understand how my financial contributions have been used.

**Acceptance Criteria:**
- The dashboard displays the user's successful donations.
- Each successful payment is displayed as an independent tracking item.
- The donor can view the original amount, payment date, consumed amount, remaining amount, and consumption percentage.
- The donor can view the expense portions attributed to their own payment.
- Other donors' identities and financial details are never exposed.
- Beneficiary identities and personal information are never exposed.

**Priority:** Must Have

### US-009 — Volunteer Dashboard

**As a** volunteer,  
**I want** to view my submitted offers and participation history,  
**so that** I can track my non-financial contributions.

**Acceptance Criteria:**
- The dashboard displays the user's relevant Smart Charity offers.
- Users can view the current status of each offer.
- Users can access their recorded participation history and completed activities when available.
- Users cannot modify calculated performance statistics manually.

**Priority:** Must Have

### US-010 — Organization Representative Dashboard

**As an** organization representative,  
**I want** to manage and track my organization's requests,  
**so that** I can follow its registration and profile-management process.

**Acceptance Criteria:**
- The dashboard displays organization registration requests and their statuses.
- The representative can view rejection explanations and requests for additional information.
- The representative can submit correction requests.
- The representative can view the history of relevant requests.
- Organization-specific reports are accessible only to the currently active representative.

**Priority:** Must Have

### US-011 — Personal Performance Statistics

**As a** registered user,  
**I want** to view statistics about my recorded platform activities,  
**so that** I can understand my participation.

**Acceptance Criteria:**
- Statistics are generated from recorded platform activities.
- Donors and volunteers see statistics relevant to their roles.
- Users cannot manually modify calculated statistics.
- Private information belonging to other users is not exposed.

**Priority:** Should Have

---

## EP-03 — Staff Management

**Objective:** Provide authorized staff with the operational access required to manage platform activities.

### US-012 — Staff Dashboard

**As a** staff member,  
**I want** to access a dedicated staff dashboard,  
**so that** I can perform my authorized operational responsibilities.

**Acceptance Criteria:**
- Staff access is separate from public user roles.
- Staff members can access only modules for which they have permission.
- The initial release supports one operational staff member.
- The design supports future multiple staff members and granular permissions.
- Technical administration remains separate from operational staff management.

**Priority:** Must Have

### US-013 — Staff Permission Enforcement

**As a** platform owner,  
**I want** staff permissions to be enforced across modules,  
**so that** sensitive operations are accessible only to authorized staff.

**Acceptance Criteria:**
- Permissions are checked on the backend.
- Unauthorized users cannot perform restricted operations by directly accessing API endpoints.
- Each module's management operations require appropriate permissions.
- Permission-sensitive actions are traceable.

**Priority:** Must Have

### US-014 — Administrative Activity History

**As an** authorized staff member,  
**I want** to inspect important administrative actions,  
**so that** operational changes can be traced.

**Acceptance Criteria:**
- Important administrative actions are recorded.
- Records include the responsible actor and timestamp.
- Relevant previous and new values are preserved when required.
- Audit records cannot be modified through ordinary operational interfaces.

**Priority:** Must Have

---

## EP-04 — Donations

**Objective:** Manage financial donation records, successful payment tracking, and donation consumption information.

### US-015 — Initiate Financial Donation

**As a** donor,  
**I want** to initiate a financial donation,  
**so that** I can contribute financially to BaHam.

**Acceptance Criteria:**
- Registered users can initiate a financial donation.
- The user can specify the donation amount.
- The system directs the user to the external payment gateway.
- A donation is not considered successful merely because the user returns to the website.
- Payment success must be verified through the payment process.

**Priority:** Must Have

### US-016 — Verify and Record Successful Payments

**As a** donor,  
**I want** successful payments to be recorded accurately,  
**so that** my donation history reflects confirmed transactions.

**Acceptance Criteria:**
- Successful payment outcomes are verified.
- Each successful payment has an independent record.
- Gateway transaction references are recorded.
- Duplicate successful payment registration is prevented.
- Payment status history is retained.
- Confirmed payment reversals are handled as traceable financial events.

**Priority:** Must Have

### US-017 — Donation Consumption Tracking

**As a** donor,  
**I want** to track how my donation is consumed,  
**so that** I can understand its progress.

**Acceptance Criteria:**
- Each successful donation payment is tracked independently.
- Consumed amount, remaining amount, and consumption percentage are calculated.
- Allocation follows the agreed FIFO rule.
- One expense may be funded by multiple donations.
- One donation may contribute to multiple expenses.
- Allocation history is preserved.
- Donors can view only their own allocated portions.

**Priority:** Must Have

### US-018 — Record Donation-Related Expenses

**As an** authorized staff member,  
**I want** to record expenses required for donation consumption tracking,  
**so that** donation allocations can be calculated accurately.

**Acceptance Criteria:**
- Authorized staff can record relevant expense information.
- Actual purchase date and report-entry date are distinguished.
- Expense records can be corrected or voided without erasing their history.
- Supporting information can be attached when applicable.
- Expenses not related to donation tracking are not automatically treated as part of this module's responsibility.

**Priority:** Must Have

### US-019 — Recalculate Donation Allocations

**As an** authorized staff member,  
**I want** allocation results to be recalculated after relevant financial corrections,  
**so that** current donation consumption information remains accurate.

**Acceptance Criteria:**
- Corrections, voided expenses, and backdated entries trigger the required recalculation.
- Affected allocation records are updated.
- Historical changes remain traceable.
- Staff cannot manually override FIFO priority in the initial release.
- The system prevents negative donation balances.

**Priority:** Must Have

### US-020 — Donation Completion Notification

**As a** donor,  
**I want** to receive a notification when my donation is fully consumed,  
**so that** I know when its consumption has been completed.

**Acceptance Criteria:**
- The system detects when a donation first reaches 100% consumption.
- A one-time completion event is generated.
- Duplicate completion notifications are prevented.
- The notification does not expose another donor's information.

**Priority:** Should Have

---

## EP-05 — Smart Charity

**Objective:** Enable registered users to offer non-financial resources and allow staff to review and coordinate those offers.

### US-021 — Submit Non-Financial Offer

**As a** registered user,  
**I want** to submit an offer of non-financial assistance,  
**so that** BaHam can evaluate and coordinate the use of my available resources.

**Acceptance Criteria:**
- Any registered user can submit an offer.
- Having the Volunteer role is not mandatory.
- Each offer requires a title, category, and description.
- Attachments are optional.
- Users can submit multiple independent offers.
- Offers are not automatically published publicly.

**Priority:** Must Have

### US-022 — Manage Offer Categories

**As an** authorized staff member,  
**I want** to manage Smart Charity offer categories,  
**so that** users can classify their offers appropriately.

**Acceptance Criteria:**
- Staff can create, activate, and deactivate categories.
- Users can select active categories only.
- Deactivating a category does not remove historical associations.
- Category-specific form fields follow the initially defined structure.
- Staff cannot dynamically modify category-specific fields in the initial release.

**Priority:** Must Have

### US-023 — Review and Manage Offers

**As an** authorized staff member,  
**I want** to review and manage submitted offers,  
**so that** suitable contributions can be coordinated.

**Acceptance Criteria:**
- Staff can view submitted offers.
- Offers can be assigned the defined workflow statuses.
- Rejection requires an explanation.
- Status changes are historically recorded.
- Offers remain unavailable for public browsing.
- Staff can view previous offer status changes.

**Priority:** Must Have

### US-024 — Communicate About an Offer

**As a** staff member or offer provider,  
**I want** to communicate through the offer's internal conversation,  
**so that** I can clarify information and coordinate the contribution.

**Acceptance Criteria:**
- Each offer has its own conversation.
- Messages are associated with the relevant offer.
- Message history and timestamps are retained.
- Only the offer provider and authorized staff can access the conversation.
- The conversation supplements other communication methods such as phone or in-person coordination.

**Priority:** Must Have

### US-025 — Record Collaboration Completion

**As an** authorized staff member,  
**I want** to record the result of a completed collaboration,  
**so that** the platform maintains a record of the contribution.

**Acceptance Criteria:**
- Staff can record a service or contribution description.
- Staff can record the completion date.
- Additional notes can be recorded.
- The completion information is recorded before the offer is marked Completed.
- The completed activity becomes available in relevant user history and statistics.

**Priority:** Must Have

---

## EP-06 — Charity Ecosystem

**Objective:** Provide a public directory of charitable institutions and Jihadi organizations operating within the initial geographic scope.

### US-026 — Submit Organization Registration

**As an** organization representative,  
**I want** to submit my organization's information and supporting evidence,  
**so that** the organization can be reviewed and potentially introduced on BaHam.

**Acceptance Criteria:**
- The representative must have a registered account.
- Required organization information is collected.
- Supporting evidence is submitted for administrative review.
- Public and internal information are distinguished.
- The initial geographic scope is limited to Shiraz.
- One representative can represent only one organization at a time in the initial release.

**Priority:** Must Have

### US-027 — Review Organization Registration

**As an** authorized staff member,  
**I want** to review organization registration requests,  
**so that** only approved organizations become publicly visible.

**Acceptance Criteria:**
- Staff can review submitted information and supporting documents.
- Staff can approve or reject requests.
- Staff can request additional information.
- Rejection requires an explanation.
- Request history is preserved.
- Only approved and active organizations are publicly listed.

**Priority:** Must Have

### US-028 — Browse Organizations

**As a** public visitor,  
**I want** to browse and search approved organizations,  
**so that** I can discover organizations and understand their activities.

**Acceptance Criteria:**
- Only approved and active organizations are publicly visible.
- Visitors can search organizations.
- Visitors can filter by organization name, type, field of activity, and geographic coverage.
- Only approved public information is displayed.
- Internal contact details and supporting documents are not exposed.

**Priority:** Must Have

### US-029 — Request Organization Information Correction

**As an** organization representative,  
**I want** to request corrections to my organization's information,  
**so that** its public profile remains accurate.

**Acceptance Criteria:**
- The active representative can submit a correction request.
- Staff reviews the requested changes.
- Approved changes update the organization profile.
- Rejected changes include an explanation.
- Request history is retained.

**Priority:** Must Have

### US-030 — Change Organization Representative

**As an** organization representative,  
**I want** to request a change of the organization's representative,  
**so that** organizational representation can be transferred when necessary.

**Acceptance Criteria:**
- Representative changes require staff review.
- Only one active representative is allowed per organization in the initial release.
- The former representative loses organization-specific access after the change is approved.
- The new representative gains the appropriate access.
- Representative-change history is retained.

**Priority:** Should Have

---

## EP-07 — Cooperative

**Objective:** Publish information, monthly coverage statistics, and completed activity reports about the cooperative.

### US-031 — View Cooperative Information

**As a** public visitor,  
**I want** to view the cooperative's mission, goals, and activities,  
**so that** I can understand its purpose and work.

**Acceptance Criteria:**
- The public page displays the cooperative introduction.
- Authorized staff can manage the introduction.
- Only public information is displayed.

**Priority:** Must Have

### US-032 — Manage Monthly Statistics

**As an** authorized staff member,  
**I want** to record and publish monthly cooperative statistics,  
**so that** the public can follow the cooperative's coverage.

**Acceptance Criteria:**
- Statistics include total covered people and newly covered people.
- Both indicators are recorded separately.
- Historical monthly records are retained.
- Staff can correct historical records.
- Changes are recorded with timestamps and responsible staff members.
- Only published statistics are displayed publicly.

**Priority:** Must Have

### US-033 — View Cooperative Statistics

**As a** public visitor,  
**I want** to view published cooperative statistics and their trends,  
**so that** I can understand changes in cooperative coverage over time.

**Acceptance Criteria:**
- Both statistical indicators are displayed separately.
- Monthly trend charts are available for both indicators.
- Draft and archived statistics are excluded from public display.
- Only published records are included in public charts.

**Priority:** Must Have

### US-034 — Publish Cooperative Activity Reports

**As an** authorized staff member,  
**I want** to create and publish reports about completed cooperative activities,  
**so that** the public can learn about the cooperative's work.

**Acceptance Criteria:**
- Reports include a title, description, activity date, and optional images.
- Staff can save reports as drafts.
- Staff can publish and archive reports.
- Draft and archived reports are not publicly visible.
- Historical records are retained.

**Priority:** Must Have

### US-035 — Browse Cooperative Activity Reports

**As a** public visitor,  
**I want** to browse published cooperative activity reports,  
**so that** I can learn about completed activities.

**Acceptance Criteria:**
- Visitors can browse published reports.
- Visitors can open report details and view related images.
- Visitors can filter reports by month and year.
- No report categories are required in the initial release.

**Priority:** Must Have

---

## EP-08 — Knowledge of Poverty Alleviation

**Objective:** Provide access to educational articles and practical experiences related to poverty alleviation and charitable activities.

### US-036 — Submit an Article

**As an** authorized article contributor,  
**I want** to submit an educational article,  
**so that** useful knowledge can be shared with the public.

**Acceptance Criteria:**
- Only individuals selected and authorized by BaHam can submit articles.
- Article submission requires staff review.
- Submitted articles are not publicly visible before approval.
- Author selection is handled outside this module.

**Priority:** Must Have

### US-037 — Submit a Practical Experience

**As a** registered user,  
**I want** to submit a practical experience,  
**so that** useful lessons from charitable and social activities can be shared.

**Acceptance Criteria:**
- Any registered user can submit an experience.
- Submitted experiences require staff review.
- Rejected experiences are not publicly visible.
- Users can manage their own submissions according to the module's editing rules.

**Priority:** Must Have

### US-038 — Review and Publish Content

**As an** authorized staff member,  
**I want** to review articles and experiences,  
**so that** only approved content becomes publicly available.

**Acceptance Criteria:**
- Staff can review submitted content.
- Staff can approve or reject submissions.
- Rejection explanations are available where required.
- Updated versions of published content require review.
- The previous published version remains visible while an update is under review.
- If an update is rejected, the previous published version remains available.

**Priority:** Must Have

### US-039 — Browse and Save Published Content

**As a** public visitor or registered user,  
**I want** to browse published articles and experiences,  
**so that** I can access useful knowledge.

**Acceptance Criteria:**
- Only published content is publicly accessible.
- Users can save published content.
- Users can share published content.
- Users can select relevant tags when submitting content.
- Staff can manage content tags.
- Public comments and likes are not included in the initial release.

**Priority:** Should Have

### US-040 — Delete Submitted Content

**As a** content contributor,  
**I want** to delete my own submitted content,  
**so that** I can remove content I no longer wish to share.

**Acceptance Criteria:**
- Users can delete their own content without staff approval.
- Users do not need to provide a deletion reason.
- Both unpublished and published content can be deleted by its owner.
- Deleted content is no longer publicly accessible.

**Priority:** Must Have

---

## EP-09 — Reports and Transparency

**Objective:** Provide public transparency information, organization-wide reports, platform statistics, and targeted announcements.

### US-041 — Publish Public Announcements

**As an** authorized staff member,  
**I want** to publish public announcements,  
**so that** visitors and users can receive important information.

**Acceptance Criteria:**
- Staff can create, edit, and delete announcements.
- Announcements are published immediately after creation.
- Public announcements are accessible without authentication.
- Announcement content is displayed through the public website.

**Priority:** Must Have

### US-042 — Publish Public Reports

**As an** authorized staff member,  
**I want** to publish public reports,  
**so that** BaHam can share its activities and performance with the public.

**Acceptance Criteria:**
- Staff can create, edit, and delete reports.
- Reports are published immediately after creation.
- Public reports are accessible to everyone.
- Reports can include manually written explanations and relevant information from other modules.
- Primary data owned by other modules is not duplicated.

**Priority:** Must Have

### US-043 — Prepare Organization-Wide Reports

**As an** authorized staff member,  
**I want** to prepare reports using information from multiple modules,  
**so that** BaHam's overall activities can be presented coherently.

**Acceptance Criteria:**
- Reports can combine information from relevant modules.
- Aggregated data is retrieved from its authoritative module.
- Narrative explanations can be written manually.
- Cooperative-specific reports remain managed by Cooperative.
- Donation-related financial data is retrieved from Donations.
- Private or identifying beneficiary information is not publicly exposed.

**Priority:** Must Have

### US-044 — Display Platform Statistics

**As a** public visitor,  
**I want** to view platform-wide statistics,  
**so that** I can understand BaHam's overall activities.

**Acceptance Criteria:**
- Statistics can retrieve information from relevant modules.
- Staff can control the visibility of supported statistical items.
- Staff can change the display order.
- Staff cannot manually modify values that are calculated from authoritative source data.
- Cooperative statistics are not independently duplicated.

**Priority:** Should Have

### US-045 — Publish Targeted Reports

**As an** authorized staff member,  
**I want** to publish reports for specific audiences,  
**so that** relevant users and organizations receive information intended for them.

**Acceptance Criteria:**
- Staff can select recipients based on registered users, public roles, or organizations.
- Reports are accessible only to authorized recipients.
- Organization-specific reports are accessible only to the currently active representative.
- Former representatives lose access after an approved representative change.
- Backend authorization is enforced.

**Priority:** Must Have

### US-046 — Send Report Notifications

**As an** authorized staff member,  
**I want** to select notification channels for targeted reports,  
**so that** recipients can be informed through appropriate channels.

**Acceptance Criteria:**
- Staff can select in-app notifications, SMS, and email.
- More than one channel can be selected.
- Notifications are sent to the intended recipients.
- Notification delivery is handled through shared platform infrastructure.
- Sensitive report content is not exposed to unauthorized recipients.

**Priority:** Should Have

---

## EP-10 — Shared Platform Capabilities

**Objective:** Provide shared technical and operational capabilities used by multiple modules.

### US-047 — Shared Notification Infrastructure

**As a** platform user,  
**I want** to receive relevant platform notifications,  
**so that** I can stay informed about important activities.

**Acceptance Criteria:**
- The platform supports in-app, SMS, and email notification channels where required.
- Modules define their relevant notification events and recipients.
- Notification infrastructure is shared rather than independently duplicated.
- Notification access follows user permissions.
- Smart Charity offer status changes do not generate a separate notification workflow in the initial release.

**Priority:** Must Have

### US-048 — File and Attachment Management

**As a** registered user or authorized staff member,  
**I want** to upload and access permitted files,  
**so that** supporting documents and images can be used in relevant workflows.

**Acceptance Criteria:**
- Modules can use shared file-handling capabilities.
- Access to uploaded files follows the permissions of the owning module.
- Private documents are not publicly accessible.
- File associations remain connected to their relevant records.
- Publicly displayed images and files must be explicitly permitted for publication.

**Priority:** Must Have

### US-049 — Shared Geographic Reference Data

**As an** authorized staff member,  
**I want** organization geographic information to use standardized reference data,  
**so that** organization search and filtering remain consistent.

**Acceptance Criteria:**
- The initial geographic scope is Shiraz.
- Geographic areas use standardized reference data.
- Organizations can specify multiple coverage areas.
- Historical geographic associations remain valid when reference data changes.

**Priority:** Should Have

### US-050 — Public Website Navigation

**As a** public visitor,  
**I want** to navigate between the main sections of BaHam,  
**so that** I can discover the platform's services and information.

**Acceptance Criteria:**
- The public website provides access to the main platform sections.
- Visitors can access publicly available content without registration.
- Features requiring authentication direct visitors to the appropriate authentication flow.
- Navigation between Cooperative and Smart Charity supports the agreed redirection for in-kind offers.

**Priority:** Must Have

---

# 4. Future Backlog

The following capabilities are recognized as potential future improvements but are not commitments for the initial release.

| ID | Future Capability | Related Epic |
|---|---|---|
| FB-001 | Multiple active representatives for one organization | Charity Ecosystem |
| FB-002 | One representative managing multiple organizations | Charity Ecosystem |
| FB-003 | Organization-to-offer collaboration workflows | Smart Charity |
| FB-004 | Automatic matching of donors, volunteers, and organizations | Smart Charity / Charity Ecosystem |
| FB-005 | Advanced organization analytics and ranking | Charity Ecosystem |
| FB-006 | Public comments and likes for educational content | Knowledge |
| FB-007 | Staff-configurable category-specific offer fields | Smart Charity |
| FB-008 | Advanced volunteer coordination and scheduling | Smart Charity |
| FB-009 | Expanded geographic coverage beyond Shiraz | Charity Ecosystem |
| FB-010 | Advanced staff management and permission administration | Accounts / Staff Management |

Future Backlog items may be refined and prioritized in later product planning.

---

# 5. Cross-Module Dependencies

| User Story / Epic | Dependency | Description |
|---|---|---|
| EP-02 | EP-01 | User dashboard depends on account identity and role information. |
| EP-03 | EP-01 | Staff access depends on centralized authentication and permissions. |
| EP-04 | EP-01 | Donation records must be associated with user accounts. |
| EP-04 | External Payment Gateway | Successful payment verification depends on gateway integration. |
| EP-05 | EP-01 | Offer providers must have registered accounts. |
| EP-06 | EP-01 | Organization representatives must have registered accounts and the appropriate role. |
| EP-07 | EP-10 | Public pages and image handling use shared platform capabilities. |
| EP-08 | EP-01 | User-submitted experiences and article contributor access depend on account identity and authorization. |
| EP-09 | EP-04, EP-07, EP-10 | Public reports may retrieve financial and cooperative information and use shared notifications. |
| EP-10 | Shared platform | Notification, file, audit, and geographic capabilities are used by relevant modules. |

Dependencies identify relationships between capabilities. They do not necessarily dictate the exact development order.

---

# 6. MVP Scope Summary

The MVP is expected to provide:

1. User registration, authentication, and account management.
2. Multiple public roles and a unified user dashboard.
3. Staff access and permission enforcement.
4. Financial donation processing and consumption tracking.
5. Non-financial contribution submission and coordination.
6. Organization registration, review, and public directory.
7. Cooperative statistics and activity reports.
8. Educational articles and practical experiences.
9. Public transparency reports and targeted announcements.
10. Shared notification, file, and audit capabilities.

The MVP does not require every future enhancement listed in this document.

---

# 7. Definition of Done

A User Story is considered Done when:

- Its acceptance criteria are satisfied.
- The implementation follows the approved module boundaries.
- Required authorization and privacy rules are enforced.
- Relevant tests have passed.
- No unresolved critical defects remain.
- The feature is integrated into the appropriate application workflow.
- Relevant documentation is updated when necessary.

---

# 8. Backlog Management Rules

- The Product Owner is responsible for backlog prioritization and scope decisions.
- User Stories may be refined as requirements become clearer.
- New requirements must be reviewed before being added to the MVP scope.
- Stories may be divided into smaller stories when necessary.
- Dependencies must be considered during Sprint Planning.
- Future Backlog items must not automatically become MVP commitments.
- Technical implementation tasks may be added beneath User Stories during detailed design and Sprint Planning.

---

# 9. Open Questions and Items Requiring Further Refinement

The following topics require additional specification before their related work can be fully estimated or implemented:

1. Detailed password recovery and account security rules.
2. Exact volunteer profile fields and information requirements.
3. Exact notification events, recipient rules, and delivery failure handling.
4. Payment gateway selection and integration details.
5. Detailed expense information and donation allocation edge cases.
6. Exact organization verification criteria and supporting documents.
7. Author authorization mechanism for article submission.
8. Detailed report templates and statistical definitions.
9. Exact staff permission matrix.
10. Data retention periods and legal requirements.
11. Detailed database models and API contracts.

These questions should be resolved during backlog refinement and detailed system design, as appropriate.

---

# 10. Document Status

| Area | Status |
|---|---|
| Epic identification | Initial Draft |
| User Stories | Initial Draft |
| Acceptance Criteria | Initial Draft |
| MVP prioritization | Initial Draft |
| Cross-module dependencies | Initial Draft |
| Future Backlog | Initial Draft |
| Owner approval | Pending |
| Sprint allocation | Not Started |
| Technical estimation | Not Started |

