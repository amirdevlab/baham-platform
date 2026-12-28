# Charity Ecosystem Module

**BaHam Charity Platform**

**Document Status:** Revised Requirements Analysis — Owner Review
**Module:** Charity Ecosystem
**Implementation Status:** Not Started

---

## 1. Introduction and Purpose

The Charity Ecosystem module provides a public directory of charitable institutions and Jihadi organizations.

Its purpose is to introduce these organizations, present their fields of activity and geographic coverage, and help users discover organizations operating in different areas.

Organizations can submit their information through an Organization Representative account. All organization information must be reviewed and approved by BaHam staff before becoming publicly available.

The initial geographic scope of this module is limited to Shiraz, Iran.

The module is informational and does not provide a public service-matching, donation, or collaboration workflow.

## 2. Module Actors

### 2.1. Organization Representative

An Organization Representative is a registered platform user who represents a charitable institution or Jihadi organization.

The Organization Representative role is defined and managed by the Accounts module.

Capabilities within this module:

- Submit an organization registration request.
- Provide organization information and supporting documents.
- Specify the organization's fields of activity.
- Specify the organization's geographic coverage.
- Specify which contact and address information may be displayed publicly.
- Track registration and correction request statuses.
- View the published organization profile after approval.
- Submit correction requests for organization information.
- View rejection messages and explanations.
- View the history of previous registration and correction requests.
- Submit a request to change the organization's representative, when applicable.

Initial release restrictions:

- Each Organization Representative can represent only one organization at a time.
- Each organization can have only one active representative at a time.
- Multiple representatives for one organization and multiple organizations per representative are outside the initial release scope.

### 2.2. BaHam Staff Member

The BaHam Staff Member is responsible for reviewing organization registration requests, correction requests, and representative-change requests.

Capabilities:

- View submitted organization information.
- View uploaded supporting documents.
- Approve or reject registration requests.
- Provide explanations when rejecting requests.
- Request additional information or documents.
- Review and approve or reject correction requests.
- Review and approve or reject representative-change requests.
- Manage organization activity categories.
- Manage geographic reference data used by the module.
- Activate, deactivate, and reactivate organization profiles.
- Archive organization profiles.
- View organization and request histories.

In the initial release, one staff member handles all operational activities. The system should support multiple staff members and different permission levels in the future.

### 2.3. Public Visitors and Registered Users

Public visitors and registered users can:

- Browse approved and active organization profiles.
- Search for organizations.
- Filter organizations by name, organization type, field of activity, and geographic coverage.
- View publicly approved organization information and contact details.

Public users cannot submit comments, ratings, messages, or other interactions through this module.

## 3. Organization Information

### 3.1. Organization Registration Information

The organization registration form must include the following information:

| Field | Requirement |
|---|---|
| Organization Name | Required |
| Organization Type | Required |
| Description and Objectives | Required |
| Fields of Activity | One or more |
| Geographic Coverage | One or more areas |
| Registered Address | Required |
| Public Address | Optional |
| Internal Contact Information | Required |
| Public Contact Information | Optional |
| Logo | Required |
| Images | Optional |
| Supporting Documents and Evidence | Required for administrative review |

Organization type distinguishes between charitable institutions and Jihadi organizations.

The required supporting evidence may differ depending on the organization type and its legal or operational status.

### 3.2. Public and Administrative Information

Submitted information must be divided into public information and administrative information.

**Public information:**

- Organization name.
- Organization type.
- Description and objectives.
- Approved fields of activity.
- Approved geographic coverage.
- Public address, if provided and approved for publication.
- Public contact information, if provided and approved for publication.
- Logo and approved images.

**Administrative information:**

- Registered address.
- Internal contact information.
- Official documents, where available.
- Licenses, where available.
- Other supporting evidence required for verification.
- Internal staff notes and review decisions.

Official documents, licenses, internal contact information, and internal staff notes must not be displayed on public organization profiles.

The organization representative must be able to distinguish between information intended for public display and information submitted only for administrative review.

The staff member must review the information before publication.

### 3.3. Fields of Activity

An organization can select multiple fields of activity.

The selected fields must represent the organization's actual activities.

The available fields of activity are managed by authorized BaHam staff members through the staff management panel.

Staff capabilities:

- Create activity categories.
- Edit category names and descriptions.
- Activate or deactivate categories.

Business rules:

- Representatives can select only active categories.
- Multiple categories may be selected for one organization.
- Deactivating a category must not delete it from existing organization records.
- Existing organizations retain their previously approved category associations.
- Changes to an organization's selected activity categories require an approved correction request.

The detailed list of initial activity categories remains subject to further specification.

### 3.4. Geographic Coverage

An organization can specify multiple geographic areas in which it operates.

For the initial release:

- Geographic coverage is limited to Shiraz.
- Geographic areas must be selected from a standardized list of districts and neighborhoods.
- Free-text geographic entries must not replace the standardized geographic selection.
- An organization can select multiple districts or neighborhoods.
- Coverage of other cities is outside the initial release scope.

Authorized staff members are responsible for managing the geographic reference data.

The system should allow geographic coverage to be expanded to other cities and provinces in future versions without changing the fundamental organization model.

### 3.5. Address and Contact Information

Address and contact information must be separated into internal and public fields.

**Internal information:**

- Registered or administrative address.
- Internal contact number.
- Other contact information required for administrative verification.

**Public information:**

- Public address, if the organization chooses to provide one.
- Public contact number or other approved contact methods.

Public information must be explicitly identified and approved for publication.

An organization must not be required to publish its exact administrative address or private contact information.

Changes to public address or contact information after publication require a correction request and administrative approval.

## 4. Organization Registration Process

### 4.1. Registration Rules

The following rules apply:

- Each Organization Representative can represent only one organization at a time.
- Each organization can have only one active representative at a time.
- A representative cannot submit a new registration request while an existing request is awaiting review.
- A representative cannot submit another registration request after an organization has been approved and remains associated with their account.
- If a registration request is rejected, the representative can submit a new registration request.
- A representative cannot have multiple simultaneously pending organization registration requests.
- A registration request must include the required organization information and supporting evidence.
- Submission of a registration request does not guarantee approval or publication.

### 4.2. Registration Workflow

The registration process is as follows:

1. The Organization Representative opens the organization registration section.
2. The representative enters the required organization information.
3. The representative selects the organization's fields of activity.
4. The representative selects geographic coverage from the available standardized areas.
5. The representative provides internal and optional public address and contact information.
6. The representative uploads the required supporting documents or evidence.
7. The representative submits the registration request.
8. The request becomes available in the staff dashboard.
9. The staff member reviews the submitted information and supporting evidence.
10. The staff member approves, rejects, or requests additional information.
11. The representative receives the decision and any relevant explanation.

An organization must not be publicly displayed before administrative approval.

### 4.3. Supporting Evidence and Verification

Supporting evidence is required for administrative review.

However, the exact type of required evidence depends on the organization's type, legal status, and operating structure.

Business rules:

- Official registration documents or licenses may be required when applicable.
- Organizations that do not possess a particular official license must not automatically be rejected solely because that document is unavailable.
- Alternative supporting evidence may be accepted when appropriate.
- The staff member may request additional documents or clarification.
- The staff member must record the review decision and relevant explanation.
- Supporting documents must remain private and must not be published.

Detailed verification criteria for each organization type will be defined in a separate administrative guideline.

### 4.4. Approval

If the request is approved:

- The organization profile becomes publicly available.
- Approved public information is displayed in the organization directory.
- The representative can view the published organization profile.
- The representative cannot submit another organization registration request while representing the approved organization.
- The approved organization information and its initial publication event are recorded in the organization's history.

### 4.5. Rejection

If the request is rejected:

- The organization is not published.
- The staff member must provide a rejection message and explanation.
- The representative can view the rejection message and explanation.
- The representative can submit a new registration request.
- The new request must follow the same review process.
- The rejected request and its review history must remain available to the representative and authorized staff.

A rejected request cannot be directly resubmitted as an editable correction request. A new registration request must be created.

### 4.6. Requesting Additional Information

The staff member may request additional information or supporting documents before making a final decision.

In this situation:

- The request remains under administrative review.
- The representative can view the requested corrections or missing information.
- The representative can provide the requested information.
- The request returns to the staff member for continued review.
- The request history must preserve the information request and the representative's response.

The detailed status naming and transition rules will be finalized during workflow design.

## 5. Organization Information Corrections

### 5.1. Correction Submission

After an organization has been approved and published, its representative can submit correction requests to update the organization's information.

Only the authorized Organization Representative can initiate and submit these changes.

The staff member cannot directly edit organization information on behalf of the representative.

Correction requests may include changes to:

- Organization name.
- Description and objectives.
- Fields of activity.
- Geographic coverage.
- Public address.
- Public contact information.
- Logo and images.
- Administrative information and supporting documents.

### 5.2. Correction Review Process

All correction requests must be reviewed by BaHam staff before modified public information becomes available.

The workflow is as follows:

1. The representative proposes changes to the organization's information.
2. The representative submits the correction request.
3. The correction request becomes pending administrative review.
4. The staff member reviews the proposed changes.
5. The staff member approves or rejects the correction request.
6. The representative receives the decision and any relevant explanation.

### 5.3. Correction Approval

If the correction request is approved:

- The modified information replaces the previously approved information.
- The updated organization profile becomes publicly available.
- The previous approved information remains preserved in the organization's history.
- The approval decision and publication event are recorded.

### 5.4. Correction Rejection

If the correction request is rejected:

- The staff member must provide a rejection message and explanation.
- The representative can view the rejection message and explanation.
- The previously approved organization information remains publicly available.
- The rejected changes must not be published.
- The rejected request remains available in the request history.

### 5.5. Pending Correction Restrictions

A representative cannot submit multiple simultaneously pending correction requests for the same organization.

A new correction request can be submitted after the previous correction request has been approved or rejected.

## 6. Representative Change Process

### 6.1. General Rules

Each organization can have only one active representative at a time in the initial release.

The representative is associated with an individual BaHam user account.

Changing the representative must be handled through a formal request and must not be performed by directly replacing the account reference without an administrative record.

### 6.2. Representative Change Workflow

1. A representative-change request is submitted through the appropriate process.
2. The request identifies the organization and proposed new representative.
3. The proposed new representative must have a valid BaHam user account.
4. The staff member reviews the request and any required supporting evidence.
5. The staff member approves or rejects the request.
6. If approved, the new representative becomes the organization's active representative.
7. The previous representative's association is ended.
8. The change is recorded in the organization's history.

The exact verification documents and authorization requirements for representative changes will be defined in the administrative procedure.

### 6.3. Representative Account Status

If the current representative's account is deactivated, blocked, or deleted:

- The organization's profile must not be automatically deleted.
- The organization record and its public status must be handled separately from the representative account.
- Authorized staff must be able to review the situation and initiate a representative-change process when necessary.
- The organization must not be left without an identifiable administrative ownership history.

## 7. Request Statuses and State Transitions

### 7.1. Registration Request Statuses

| Status | Description |
|---|---|
| Pending Review | The registration request has been submitted and is awaiting staff review. |
| Awaiting Information | Additional information or documents have been requested from the representative. |
| Approved | The organization registration has been approved and the profile is published. |
| Rejected | The registration request has been rejected and an explanation is available. |

### 7.2. Correction Request Statuses

| Status | Description |
|---|---|
| Pending Review | The correction request is awaiting staff review. |
| Awaiting Information | Additional information or clarification has been requested. |
| Approved | The proposed changes have been approved and published. |
| Rejected | The proposed changes have been rejected. |

### 7.3. Representative Change Request Statuses

| Status | Description |
|---|---|
| Pending Review | The representative-change request is awaiting staff review. |
| Approved | The representative change has been approved. |
| Rejected | The representative-change request has been rejected. |

### 7.4. Organization Profile Statuses

| Status | Description |
|---|---|
| Pending Review | The organization has been submitted and has not yet been approved. |
| Active | The organization is approved and publicly visible. |
| Deactivated | The organization is temporarily or administratively inactive and is not publicly listed. |
| Archived | The organization has been formally removed from active operation in the directory while its historical records are retained. |

### 7.5. State Transition Rules

Registration requests:

- Pending Review → Approved
- Pending Review → Rejected
- Pending Review → Awaiting Information
- Awaiting Information → Pending Review
- Rejected → A new registration request may be submitted.

Correction requests:

- Pending Review → Approved
- Pending Review → Rejected
- Pending Review → Awaiting Information
- Awaiting Information → Pending Review
- After either final decision, another correction request may be submitted.

Representative-change requests:

- Pending Review → Approved
- Pending Review → Rejected

Organization profiles:

- Pending Review → Active, after approval.
- Active → Deactivated, by an authorized staff member.
- Deactivated → Active, after authorized reactivation.
- Active → Archived, by an authorized staff member.
- Deactivated → Archived, by an authorized staff member.

Approved organization information remains unchanged publicly until a correction request is approved.

## 8. User Dashboard

The Organization Representative section of the user dashboard must provide:

- Access to the current organization registration request.
- Current registration request status.
- Access to the published organization profile after approval.
- Access to the current correction request, when one exists.
- Rejection messages and explanations.
- Requests for additional information.
- The ability to provide requested information.
- The ability to submit a new registration request after rejection.
- The ability to submit correction requests for an approved organization.
- Access to previous registration and correction request history.
- Access to representative-change requests and their results, when applicable.

The representative must be able to view completed request records and their decisions.

The history is read-only. Previous requests and decisions must not be editable or removable by the representative.

## 9. Staff Dashboard

The staff dashboard must provide a section for managing organization-related requests and approved organization profiles.

### 9.1. Registration Requests

The staff member can:

- View all pending registration requests.
- View submitted organization information.
- View uploaded supporting documents and evidence.
- Approve a registration request.
- Reject a registration request.
- Request additional information.
- Enter rejection explanations.
- View previous registration requests and their decisions.

### 9.2. Correction Requests

The staff member can:

- View all pending correction requests.
- View proposed changes.
- Compare proposed information with previously approved information.
- Approve correction requests.
- Reject correction requests.
- Request additional information.
- Enter rejection explanations.
- View previous correction requests and their decisions.

### 9.3. Representative Change Requests

The staff member can:

- View pending representative-change requests.
- Inspect the organization and proposed representative.
- Review supporting evidence.
- Approve or reject the request.
- Record the decision and explanation.
- View previous representative changes.

### 9.4. Organization Profile Management

The staff member can:

- View all organization profiles.
- Search and filter organizations.
- View active, deactivated, and archived organizations.
- Deactivate an active organization.
- Reactivate a deactivated organization.
- Archive an organization.
- Record the reason for deactivation or archiving.
- View organization history.

### 9.5. Reference Data Management

Authorized staff members can manage:

- Organization activity categories.
- Geographic districts and neighborhoods available for selection.

Changes to reference data must not silently remove historical information from existing organization records.

### 9.6. Request History

The staff dashboard must provide access to completed registration, correction, and representative-change requests.

Completed requests must be removed from the pending operational queue but retained in historical records.

## 10. Public Organization Directory

### 10.1. Organization Listing

The public section displays approved and active organization profiles.

Only organizations that have completed administrative approval and currently have Active status can appear in the public directory.

Deactivated and archived organizations must not appear as active public listings.

### 10.2. Organization Profile

Each public organization profile displays approved public information:

- Organization name.
- Organization type.
- Description and objectives.
- Approved fields of activity.
- Approved geographic coverage.
- Public address, if available.
- Public contact information, if available.
- Logo and approved images.

Official verification documents, internal addresses, private contact information, and internal staff notes must never be displayed publicly.

### 10.3. Search and Filtering

Users must be able to search and filter organizations using:

- Organization name.
- Organization type.
- Field of activity.
- Geographic coverage.

Only active organizations are included in public search and filtering results.

### 10.4. Public Interaction Restrictions

The public directory is an informational section.

In the initial release, users can only view organization information.

The following features are not included:

- Comments.
- Ratings and reviews.
- Direct messaging.
- Public interaction with organization profiles.
- Public organization registration without an authenticated representative account.

## 11. Organization Profile Management

### 11.1. Deactivation

Authorized staff members can deactivate an approved organization profile.

Deactivation requirements:

- A reason must be recorded.
- The organization must no longer appear as an active organization in the public directory.
- The organization's historical information must be retained.
- The representative must be notified of the status change and its explanation.
- The action must be recorded in the organization audit history.

Deactivation does not physically delete the organization or its related records.

### 11.2. Reactivation

An authorized staff member can reactivate a deactivated organization when the reasons for deactivation have been resolved.

Reactivation requirements:

- The staff member must record the reason for reactivation.
- The organization's information must be reviewed when necessary.
- The reactivation event must be recorded.
- The representative must be notified.
- The organization becomes publicly visible again only after its status returns to Active.

### 11.3. Archiving

An authorized staff member can archive an organization when it is no longer intended to remain in the active directory.

Archiving requirements:

- A reason must be recorded.
- The organization must be removed from public listings.
- Historical organization information must be retained.
- Previous representatives, requests, decisions, and administrative actions must remain traceable.
- The representative must be notified when appropriate.

Archived organizations are not displayed in the public directory.

### 11.4. Deletion Restrictions

Physical deletion of an organization profile is not a normal staff operation.

The organization must be deactivated or archived instead.

The organization record and its historical relationships must be preserved for operational traceability and future auditing.

Any exceptional legal or data-protection deletion requirements must be handled through a separately defined policy and must not be treated as ordinary organization management.

### 11.5. Representative Restrictions

The representative is responsible for submitting organization information and correction requests.

The representative cannot directly:

- Approve or reject organization requests.
- Activate or deactivate an organization.
- Archive an organization.
- Change the organization's active representative without the required review.
- Delete the organization profile.

## 12. Business Rules

The following rules must be enforced:

1. Each Organization Representative can represent only one organization at a time in the initial release.
2. Each organization can have only one active representative at a time.
3. Organization registration and publication require administrative approval.
4. A representative cannot submit a new registration request while another registration request is pending.
5. A representative cannot register another organization while already representing an approved organization.
6. A rejected registration request allows the representative to submit a new request.
7. Every rejection must include an explanation.
8. Supporting evidence is required for administrative review.
9. Specific official licenses are required only when applicable to the organization's type and legal status.
10. The staff member may request additional documents or clarification.
11. Only the authorized representative can submit organization information corrections.
12. Every correction request requires administrative approval.
13. A representative cannot have multiple simultaneously pending correction requests.
14. Previously approved public information remains available until a correction request is approved.
15. Official verification documents and internal information must not be publicly displayed.
16. Only approved and active organizations appear in the public directory.
17. Public users can only view organization information and cannot interact with organization profiles.
18. The initial geographic scope is limited to Shiraz.
19. Geographic coverage must use standardized geographic reference data.
20. Activity categories must be managed through authorized staff operations.
21. Deactivated activity categories must not be selectable for new submissions.
22. Deactivating an activity category must not delete historical associations.
23. Organization deactivation requires a recorded reason.
24. Deactivated organizations can be reactivated by authorized staff.
25. Organization archiving must preserve historical information.
26. Physical deletion of organization profiles is not permitted as a normal operational action.
27. Representative changes require administrative review.
28. Changes to organization representatives must be historically traceable.
29. Completed registration, correction, and representative-change requests must remain accessible in historical records.
30. Important administrative actions must be traceable.

## 13. Privacy and Security

The module must follow the platform's general access control and privacy principles.

Requirements include:

- Only the authorized representative can manage the organization's submitted information.
- Only authorized staff members can review and decide on organization requests.
- Supporting documents must be accessible only to authorized staff and the relevant representative where appropriate.
- Administrative rejection explanations must be visible to the relevant representative.
- Verification documents must not be exposed through public organization pages.
- Internal addresses and private contact information must not be exposed publicly.
- Public information must be explicitly approved for publication.
- Important administrative actions, including approval, rejection, deactivation, reactivation, archiving, and representative changes, must be recorded.
- Organization records must remain separate from the personal account status of their representatives.
- Historical organization and request records must not be removed through ordinary profile-management operations.
- Access to organization records and supporting documents must follow role-based permissions.

## 14. Module Boundaries and Interactions

### 14.1. Accounts Module

The Accounts module is responsible for:

- User registration and authentication.
- Organization Representative role management.
- User account status.
- Unified user dashboard.
- User account permissions.

The Charity Ecosystem module is responsible for:

- Organization records.
- Organization registration requests.
- Organization correction requests.
- Representative-change requests.
- Organization verification and publication.
- Organization activity categories.
- Organization geographic coverage.
- Organization profile status and history.

The organization profile must not be treated as identical to the representative's user account.

A representative account being deactivated or deleted must not automatically delete the organization record.

### 14.2. Reports and Transparency Module

The Charity Ecosystem module may provide approved public organization information to other platform sections when required.

The Reports and Transparency module remains responsible for public activity reports and aggregate transparency information.

The Charity Ecosystem module does not independently manage the platform's general reports or financial transparency data.

### 14.3. Smart Charity Module

The Charity Ecosystem module introduces charitable and Jihadi organizations.

Smart Charity manages non-financial offers and their review and coordination workflows.

The organization directory does not automatically create Smart Charity offers or collaboration records.

Any future organization-to-offer relationship must be explicitly defined without duplicating organization information.

### 14.4. Cooperative Module

The Cooperative module manages cooperative information, statistics, and activity reports.

The Charity Ecosystem module does not manage cooperative statistics or cooperative activity reporting.

## 15. Initial Release Scope

The initial release includes:

- Organization registration.
- One organization per representative.
- One representative per organization.
- Submission of organization information and supporting evidence.
- Separate internal and public address and contact information.
- Multiple fields of activity per organization.
- Staff-managed activity categories.
- Multiple geographic areas within Shiraz.
- Standardized geographic reference data.
- Administrative review and approval or rejection.
- Requests for additional information.
- Rejection messages and explanations.
- New registration after rejection.
- Organization profile publication.
- Organization information correction requests.
- Administrative review of correction requests.
- Representative-change requests and administrative review.
- Representative request history.
- Staff access to completed request history.
- Public organization directory.
- Search and filtering.
- Organization profile deactivation and reactivation.
- Organization profile archiving.
- Audit history for important administrative actions.
- Representative and staff dashboard features described in this document.

## 16. Out of Scope for the Initial Release

The following features are not included in the initial release:

- Organization registration outside Shiraz.
- Multiple active representatives for one organization.
- Multiple organizations registered by one representative.
- Public comments, ratings, reviews, or messaging.
- Direct public editing of organization profiles.
- Direct staff editing of organization information on behalf of representatives.
- Public access to official verification documents.
- Multiple simultaneously pending registration or correction requests from the same representative.
- Automatic matching of donors or volunteers with organizations.
- Organization-specific donation management.
- Organization-specific Smart Charity offer workflows.
- Automatic verification through external government databases.
- Advanced organization analytics and ranking.

## 17. Open Decisions and Future Specification

The following details require further specification:

- The complete list of organization activity categories.
- The authoritative list of Shiraz districts and neighborhoods.
- Detailed verification criteria for different organization types.
- Accepted alternative supporting evidence when official licenses are unavailable.
- Exact supporting documents required for representative changes.
- Exact process for handling organizations whose representatives become unavailable.
- Detailed notification channels and notification preferences.
- Data-retention periods and exceptional deletion requirements.
- Detailed archival and reactivation procedures.
- Whether additional organization profile fields will be required in future versions.
- Detailed database schema.
- API design.
- Fine-grained staff permission definitions.

## 18. Current Module Status

| Area | Status |
|---|---|
| Module purpose and boundaries | Defined |
| Organization representative rules | Defined |
| Organization registration information | Defined |
| Public and administrative information separation | Defined |
| Registration workflow | Defined |
| Approval and rejection rules | Defined |
| Additional information request workflow | Defined |
| Correction workflow | Defined |
| Representative change process | Defined |
| Request statuses and transitions | Defined |
| Representative dashboard | Defined |
| Staff dashboard | Defined |
| Request history | Defined |
| Public organization directory | Defined |
| Search and filtering | Defined |
| Geographic scope | Defined |
| Activity category management | Defined |
| Deactivation and reactivation | Defined |
| Archiving and deletion restrictions | Defined |
| Privacy and security requirements | Defined |
| Detailed activity categories | Pending |
| Detailed geographic data | Pending |
| Verification criteria | Pending |
| Representative change verification details | Pending |
| Notification details | Pending |
| Data-retention policy | Pending |
| Detailed database schema | Pending |
| API design | Pending |
| Implementation | Pending |

---

**End of Charity Ecosystem Module Requirements Analysis**
