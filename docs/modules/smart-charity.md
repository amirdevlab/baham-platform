# Smart Charity Module – Requirements Analysis
## BaHam Charity Platform

**Module Name:** Smart Charity

**Document Status:** Initial Requirements Analysis

---

## 1. Introduction and Purpose

The Smart Charity module provides a platform for individuals to participate in charitable activities beyond financial donations.

Through this module, users can offer their skills, expertise, time, goods, equipment, facilities, and other non-financial resources to support BaHam's activities.

The primary goal is to identify and utilize community resources to address the needs of the organization and the families it supports.

The review, coordination, and utilization of submitted offers are managed by BaHam staff.

## 2. Module Actors

### 2.1. Offer Provider

A registered user who submits one or more offers to contribute to charitable activities.

### 2.2. BaHam Staff Member

Responsible for reviewing offers, communicating with providers, managing offer statuses, coordinating collaborations, and recording the results of completed activities.

In the initial release, one staff member handles all operational activities of this module. However, the design should support multiple staff members and different permission levels in the future.

### 2.3. Supported Families

Supported families are the final recipients of some services and contributions. However, they do not have accounts or direct roles in this module. They are managed through BaHam's internal processes.

## 3. Types of Contributions

Offers can be submitted under different categories. The initial suggested categories include:

1. **Professional Services:** Medical, psychological, legal, educational, programming, and other professional services.
2. **Human Resources and Time:** Participation in operational activities, packaging, distribution, and volunteer work.
3. **Goods and Products:** Food, clothing, stationery, and other donated goods.
4. **Facilities and Equipment:** Vehicles, physical spaces, tools, equipment, and other available resources.

These categories are initial examples and can be managed by BaHam staff.

## 4. Offer Submission

### 4.1. Number of Offers

- Each user can submit multiple independent offers.
- Every offer has its own identifier, information, status, and history.
- Submitting multiple offers within the same category is allowed.
- Each offer is reviewed and managed separately.

### 4.2. Offer Submission Form

The submission form includes the following fields:

| Field | Requirement |
|---|---|
| Offer Title | Required |
| Contribution Category | Required |
| Provider's Description | Required |
| Category-Specific Fields | Based on the selected category |
| Image or File Attachments | Optional |

The provider's description is the most important part of the form. Users must be able to explain their offer, conditions, capabilities, limitations, and other relevant details in their own words.

Category-specific fields are supplementary and must not replace the main description.

### 4.3. Category-Specific Fields

- Category-specific fields are initially defined by the development team.
- The structure of these fields remains fixed in the initial release.
- Staff members cannot create or modify these fields through their dashboard.
- Fields are displayed according to the selected category.

### 4.4. File Attachments

Users can upload images or files related to their offers.

File uploads are optional.

## 5. Offer Review Process

All submitted offers are initially reviewed by BaHam staff.

Offers are not publicly published after submission.

The general workflow is as follows:

1. The user submits an offer.
2. The offer appears in the staff dashboard.
3. The staff member reviews the submitted information.
4. If necessary, the staff member communicates with the provider through the internal messaging system.
5. The offer is approved, rejected, or assigned another appropriate status.
6. If conditions are suitable, the collaboration begins.
7. After the collaboration is completed, the staff member records its outcome.

Approving an offer does not mean that BaHam is obligated to use it immediately.

## 6. Offer Statuses

Each offer has its own independent status.

The required statuses are:

| Status | Description |
|---|---|
| Submitted | The user has submitted the offer. |
| Under Review | The staff member has started reviewing the offer. |
| Awaiting Coordination | Further coordination with the provider is required. |
| Approved | BaHam has confirmed that the offer is suitable for potential use. |
| In Progress | The collaboration or service delivery has started. |
| Completed | The collaboration has been successfully completed. |
| Rejected | The offer has not been accepted by BaHam. |
| Cancelled | The offer or collaboration has been discontinued. |

### 6.1. Status Management

- Staff members can manage offer statuses.
- Every status change must be recorded in the offer history.
- Explanations related to status changes can be recorded.
- When an offer is rejected, the reason must be available to the user.
- Explanations regarding delays or process-related issues can also be recorded and made visible to the user.
- Status history must not be deleted or overwritten.

### 6.2. Status Change History

The following information is recorded for each status change:

- Previous status
- New status
- Date and time of the change
- Staff member responsible for the change
- Explanation or reason, if provided

## 7. Internal Messaging System

Each offer has an independent conversation space between its provider and the BaHam staff member.

Main capabilities include:

- Sending and receiving text messages
- Viewing conversation history
- Displaying message timestamps
- Maintaining separate conversations for each offer

The messaging system is intended to provide a communication and coordination channel between users and the organization.

It is not intended to handle the entire collaboration process. Phone calls, in-person meetings, and other direct communication methods may also be used.

## 8. Offer Editing and Cancellation Rules

### 8.1. Editing Offers

- Users can edit their offers before the staff member starts reviewing them.
- Once the review process has started, direct editing by the user is disabled.
- Users must submit modification requests through the internal messaging system.
- After reviewing the request, the staff member can make the necessary changes.
- Important modifications must be recorded in the offer history.

### 8.2. Cancelling Offers

- Users can cancel their offers before the review process starts.
- After the review process has started, cancellation must be coordinated with a staff member.
- Staff members can mark an offer as cancelled if the offer or collaboration is discontinued.
- The cancellation reason can be recorded when necessary.

## 9. Approved Offers

Approved offers that have not yet entered the collaboration stage are stored in a separate section of the staff dashboard.

Staff members can review these offers whenever a relevant need arises. If the conditions are suitable, they can contact the provider to initiate a collaboration.

Approval does not imply immediate or guaranteed utilization of an offer.

The initial release does not require capacity management, remaining-capacity calculations, or tracking of utilized capacity.

## 10. Recording Collaboration Results

After a collaboration is completed, the staff member must record its final information.

The required information includes:

| Field | Description |
|---|---|
| Service Description | Description of the service or contribution provided |
| Completion Date | Date on which the service was performed or the contribution was delivered |
| Additional Notes | Any necessary supplementary information |

Recording this information by a staff member is a prerequisite for changing the offer status to **Completed**.

There is no need for success scoring, image documentation, or complex reporting in this section.

## 11. Category Management

BaHam staff members must be able to manage offer categories.

Required capabilities include:

- Creating new categories
- Editing category names and descriptions
- Activating categories
- Deactivating categories

Users can only see active categories when submitting an offer.

Deactivating a category must not delete or modify existing offers associated with it.

Category management is available through the staff dashboard. However, staff members cannot manage category-specific fields.

## 12. User Dashboard

Users can access their submitted offers through their personal dashboard.

Required capabilities include:

- Viewing all submitted offers
- Viewing the current status of each offer
- Viewing status change history
- Viewing explanations recorded by staff
- Accessing the independent conversation associated with each offer
- Editing offers that have not yet entered review
- Submitting modification requests
- Viewing completed collaboration history
- Viewing personal performance reports

## 13. User Performance Reports

Performance reports must be calculated using actual information recorded in the platform.

The report can include:

- Total number of submitted offers
- Number of approved offers
- Number of rejected offers
- Number of started collaborations
- Number of completed collaborations
- History of activities and completed services

Users cannot manually enter or modify their performance statistics.

## 14. Staff Dashboard

Staff members must have access to all submitted offers.

Required capabilities include:

- Viewing all offers
- Searching offers
- Filtering by category
- Filtering by status
- Filtering by submission date
- Viewing offer details
- Managing offer statuses
- Recording explanations and reasons
- Accessing each offer's conversation
- Managing categories
- Recording collaboration results
- Viewing approved offers that have not yet been utilized

## 15. Privacy and Security

- User offers are not publicly published.
- Each user can only access their own offers and related conversations.
- Staff members can access the information necessary to manage offers.
- Supported families do not have user accounts.
- The identities of supported families must not be disclosed to offer providers without proper authorization.
- Access controls must prevent users from viewing or modifying other users' offers.
- Important administrative changes must be recorded and traceable.

## 16. Initial Release Scope

The initial release includes the following capabilities:

1. Multiple independent offers per user
2. Offer categorization
3. Fixed category-specific fields
4. Required provider descriptions
5. Optional file attachments
6. Staff-managed offer reviews
7. Offer status management
8. Status change history
9. Independent internal messaging for each offer
10. Offer editing and cancellation rules
11. Storage of approved offers
12. Collaboration result recording
13. Category management
14. User performance reports
15. Offer search and filtering in the staff dashboard

## 17. Out of Scope for the Initial Release

The following features will not be implemented in the initial release:

- Public publication of offers
- Automatic matching of offers with organizational needs
- Capacity and remaining-capacity management
- A separate notification system for status changes
- SMS notifications for status changes
- Staff-managed category-specific fields
- Numerical collaboration success evaluation
- Image documentation in final collaboration reports

## 18. Open Decisions for Future Phases

The following topics require further analysis and decisions:

- Technical details of the messaging system and file attachments
- File size and allowed file type restrictions
- Exact category-specific fields
- Archiving and retention policies for old offers
- Permission details if multiple staff members are introduced
- Database design and API specifications

---

**End of Smart Charity Module Requirements Analysis**

This document will serve as the basis for the next stages of database design, API design, and module implementation.