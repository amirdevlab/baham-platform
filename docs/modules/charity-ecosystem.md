# Charity Ecosystem Module

**BaHam Charity Platform**

**Document Status:** Initial Requirements Analysis

---

## 1. Introduction and Purpose

The Charity Ecosystem module provides a public directory of charitable institutions and Jihadi organizations.

Its purpose is to introduce these organizations, present their fields of activity and geographic coverage, and help users discover organizations operating in different areas.

Organizations can submit their information through an Organization Representative account. All organization information must be reviewed and approved by BaHam staff before becoming publicly available.

The initial geographic scope of this module is limited to Shiraz, Iran.

---

## 2. Module Actors

### 2.1. Organization Representative

An Organization Representative is a registered platform user who represents a charitable institution or Jihadi organization.

The Organization Representative role is defined and managed by the Accounts module.

Capabilities within this module:

- Submit an organization registration request.
- Provide organization information and supporting documents.
- Specify the organization's fields of activity.
- Specify the organization's geographic coverage.
- Track the current registration request status.
- View the published organization profile after approval.
- Submit correction requests for the organization's information.
- View rejection messages and explanations.

Each Organization Representative can register only one organization.

Each organization can have only one representative in BaHam.

### 2.2. BaHam Staff Member

The BaHam Staff Member is responsible for reviewing organization registration requests and correction requests.

Capabilities:

- View submitted organization information.
- View uploaded supporting documents.
- Approve or reject registration requests.
- Provide an explanation when rejecting a request.
- Review and approve or reject correction requests.
- Deactivate approved organization profiles.
- Delete organization profiles.

In the initial release, one staff member handles all operational activities. The system should support multiple staff members and different permission levels in the future.

### 2.3. Public Visitors and Registered Users

Public visitors and registered users can:

- Browse approved organization profiles.
- Search for organizations.
- Filter organizations by name, organization type, field of activity, and geographic coverage.
- View publicly available organization information and contact details.

Public users cannot submit comments, ratings, messages, or other interactions through this module.

---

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
| Address | Required |
| Contact Information | Required |
| Logo | Required |
| Images | As applicable |
| Official Documents and Licenses | Required for administrative review |

Organization type distinguishes between charitable institutions and Jihadi organizations.

### 3.2. Public and Administrative Information

The submitted information is divided into two categories.

**Public information:**

- Organization name.
- Organization type.
- Description and objectives.
- Fields of activity.
- Geographic coverage.
- Address and contact information.
- Logo and images.

**Administrative verification documents:**

- Official documents.
- Licenses and other supporting evidence.

Official documents and licenses are provided only for administrative verification and must not be displayed on the public organization profile.

### 3.3. Fields of Activity

An organization can select multiple fields of activity.

The selected fields must represent the organization's actual activities.

The available fields of activity must be defined and managed consistently across the module.

The detailed list and management method of these fields remain subject to further specification.

### 3.4. Geographic Coverage

An organization can specify multiple geographic areas in which it operates.

For the initial release:

- Geographic coverage is limited to Shiraz.
- The organization must specify its operating areas using district numbers and/or neighborhood names.
- Coverage of other cities is outside the initial release scope.

The system should allow geographic coverage to be expanded in future versions.

---

## 4. Organization Registration Process

### 4.1. Registration Rules

The following rules apply:

- Each Organization Representative can register only one organization.
- Each organization can have only one representative.
- A representative cannot submit a new registration request while an existing request is awaiting review.
- A representative cannot submit another registration request after the organization has been approved.
- If a registration request is rejected, the representative can submit a new request.
- A representative cannot have multiple simultaneously pending organization registration requests.

### 4.2. Registration Workflow

The registration process is as follows:

1. The Organization Representative opens the organization registration section.
2. The representative enters the required organization information.
3. The representative uploads the required official documents and supporting evidence.
4. The representative submits the registration request.
5. The request becomes available in the staff dashboard.
6. The staff member reviews the submitted information and documents.
7. The staff member approves or rejects the request.

An organization must not be publicly displayed before administrative approval.

### 4.3. Approval

If the request is approved:

- The organization profile becomes publicly available.
- The submitted public information is displayed in the organization directory.
- The representative can view the published organization profile.
- The representative cannot submit another organization registration request.

### 4.4. Rejection

If the request is rejected:

- The organization is not published.
- The staff member must provide a rejection message and explanation.
- The representative can view the rejection message and its explanation.
- The representative can submit a new registration request.
- The new request must follow the same review process.

A rejected request cannot be directly resubmitted as an editable correction request. A new registration request must be created.

---

## 5. Organization Information Corrections

### 5.1. Correction Submission

After an organization has been approved and published, its representative can submit correction requests to update the organization's information.

Only the Organization Representative can initiate and submit these changes.

The staff member cannot directly edit organization information on behalf of the representative.

### 5.2. Correction Review Process

All correction requests must be reviewed by BaHam staff before the modified information becomes publicly available.

The workflow is as follows:

1. The representative edits the organization's information.
2. The representative submits the correction request.
3. The correction request becomes pending administrative review.
4. The staff member reviews the proposed changes.
5. The staff member approves or rejects the correction request.

### 5.3. Correction Approval

If the correction request is approved:

- The modified information replaces the previously published information.
- The updated organization profile becomes publicly available.

### 5.4. Correction Rejection

If the correction request is rejected:

- The staff member must provide a rejection message and explanation.
- The representative can view the rejection message and explanation.
- The previously approved organization information remains publicly available.
- The rejected changes must not be published.

### 5.5. Pending Correction Restrictions

A representative cannot submit multiple simultaneously pending correction requests for the same organization.

A new correction request can be submitted after the previous correction request has been approved or rejected.

---

## 6. Request Statuses and State Transitions

### 6.1. Registration Request Statuses

| Status | Description |
|---|---|
| Pending Review | The registration request has been submitted and is awaiting staff review. |
| Approved | The organization registration has been approved and the profile is published. |
| Rejected | The registration request has been rejected and a rejection explanation is available. |

### 6.2. Correction Request Statuses

| Status | Description |
|---|---|
| Pending Review | The correction request is awaiting staff review. |
| Approved | The proposed changes have been approved and published. |
| Rejected | The proposed changes have been rejected. |

### 6.3. State Transition Rules

Registration requests:

- Pending Review → Approved
- Pending Review → Rejected
- Rejected → A new registration request may be submitted.

Correction requests:

- Pending Review → Approved
- Pending Review → Rejected
- After either decision, another correction request may be submitted.

Approved organization information remains unchanged publicly until a correction request is approved.

---

## 7. User Dashboard

The Organization Representative section of the user dashboard must provide:

- Access to the current organization registration request.
- Current request status.
- Access to the published organization profile after approval.
- Access to the current correction request, when one exists.
- Rejection messages and explanations when a request is rejected.
- The ability to submit a new registration request after rejection.
- The ability to submit correction requests for an approved organization.

The representative dashboard must not provide a history list of previously completed registration or correction requests.

Only the current request and its relevant status or result need to be displayed.

---

## 8. Staff Dashboard

The staff dashboard must provide a section for managing pending organization-related requests.

### 8.1. Pending Registration Requests

The staff member can:

- View all registration requests awaiting review.
- View submitted organization information.
- View uploaded official documents and supporting evidence.
- Approve a registration request.
- Reject a registration request.
- Enter a rejection explanation.

### 8.2. Pending Correction Requests

The staff member can:

- View all correction requests awaiting review.
- View the proposed changes.
- Review the existing approved organization information.
- Approve the correction request.
- Reject the correction request.
- Enter a rejection explanation.

### 8.3. Request Visibility

The staff dashboard displays only requests awaiting administrative review.

After a request is approved or rejected, it is removed from the current pending-request list.

Completed requests are not required to remain visible in the operational request list.

---

## 9. Public Organization Directory

### 9.1. Organization Listing

The public section displays approved and active organization profiles.

Only organizations that have completed the administrative approval process can appear in the public directory.

### 9.2. Organization Profile

Each public organization profile displays:

- Organization name.
- Organization type.
- Description and objectives.
- Fields of activity.
- Geographic coverage.
- Address and contact information.
- Logo and images.

Official verification documents and licenses must never be displayed publicly.

### 9.3. Search and Filtering

Users must be able to search and filter organizations using:

- Organization name.
- Organization type.
- Field of activity.
- Geographic coverage.

### 9.4. Public Interaction Restrictions

The public directory is an informational section.

In the initial release, users can only view organization information.

The following features are not included:

- Comments.
- Ratings and reviews.
- Direct messaging.
- Public interaction with organization profiles.

---

## 10. Organization Profile Management

The staff member must be able to deactivate or delete an approved organization profile.

### 10.1. Deactivation

The staff member can deactivate an organization profile.

A deactivated organization must not be displayed as an active organization in the public directory.

### 10.2. Deletion

The staff member can delete an organization profile.

The detailed behavior of deletion, including data retention and the treatment of related records, must be specified during detailed design.

### 10.3. Representative Restrictions

The representative is responsible for submitting organization information and correction requests.

The representative cannot directly approve, reject, deactivate, or delete an organization profile.

---

## 11. Business Rules

The following rules must be enforced:

1. Each Organization Representative can register only one organization.
2. Each organization can have only one representative.
3. Organization registration and publication require administrative approval.
4. A representative cannot submit a new registration request while another registration request is pending.
5. A representative cannot register another organization after approval.
6. A rejected registration request allows the representative to submit a new request.
7. Every rejection must include an explanation.
8. Only the representative can submit organization information corrections.
9. Every correction request requires administrative approval.
10. A representative cannot have multiple simultaneously pending correction requests.
11. Previously approved public information remains available until a correction request is approved.
12. Official verification documents must not be publicly displayed.
13. Only approved and active organizations appear in the public directory.
14. Public users can only view organization information and cannot interact with organization profiles.
15. The initial geographic scope is limited to Shiraz.
16. Important administrative actions must be traceable.

---

## 12. Privacy and Security

The module must follow the platform's general access control and privacy principles.

Requirements include:

- Only the authorized representative can manage the organization's submitted information.
- Only authorized staff members can review and decide on organization requests.
- Official documents and licenses must be accessible only to authorized staff and the relevant representative where appropriate.
- Administrative rejection explanations must be visible to the relevant representative.
- Verification documents must not be exposed through public organization pages.
- Important administrative actions, including approval, rejection, deactivation, and deletion, must be recorded.

---

## 13. Initial Release Scope

The initial release includes:

- Organization registration.
- One organization per representative.
- One representative per organization.
- Submission of organization information and verification documents.
- Multiple fields of activity per organization.
- Multiple geographic areas within Shiraz.
- Administrative review and approval or rejection.
- Rejection messages and explanations.
- New registration after rejection.
- Organization profile publication.
- Organization information correction requests.
- Administrative review of correction requests.
- Public organization directory.
- Search and filtering.
- Organization profile deactivation and deletion.
- Representative and staff dashboard features described in this document.

---

## 14. Out of Scope for the Initial Release

The following features are not included in the initial release:

- Organization registration outside Shiraz.
- Multiple representatives for one organization.
- Multiple organizations registered by one representative.
- Public comments, ratings, reviews, or messaging.
- Direct public editing of organization profiles.
- Direct staff editing of organization information.
- Public access to official verification documents.
- Multiple simultaneously pending registration or correction requests from the same representative.

---

## 15. Open Decisions

The following details require further specification:

- The complete list of organization activity categories.
- The authoritative list of Shiraz districts and neighborhoods.
- Exact validation requirements for official documents and licenses.
- Whether organization deactivation requires a reason or notification to the representative.
- The exact data-retention and related-record handling rules after permanent deletion.
- Whether a deactivated organization can later be reactivated and under what conditions.

---

## 16. Current Module Status

| Area | Status |
|---|---|
| Module purpose and boundaries | Defined |
| Organization representative rules | Defined |
| Organization registration information | Defined |
| Public and administrative information separation | Defined |
| Registration workflow | Defined |
| Approval and rejection rules | Defined |
| Correction workflow | Defined |
| Request status transitions | Defined |
| Representative dashboard | Defined |
| Staff dashboard | Defined |
| Public organization directory | Defined |
| Search and filtering | Defined |
| Geographic scope | Defined |
| Deactivation and deletion capabilities | Defined |
| Detailed activity categories | Pending |
| Detailed geographic data | Pending |
| Document validation rules | Pending |
| Deletion and data-retention policy | Pending |
| Detailed database schema | Pending |
| API design | Pending |
| Implementation | Pending |