

# Knowledge of Poverty Alleviation Module

**Document Status:** Revised Requirements Analysis — Owner Review
**Module:** Knowledge of Poverty Alleviation
**Platform:** BaHam

## 1. Introduction and Purpose

The Knowledge of Poverty Alleviation module provides a platform for sharing knowledge, articles, and practical experiences related to poverty alleviation, social support, and charitable activities.

Its purpose is to make useful knowledge and real-world experiences accessible to the public, encourage knowledge sharing, and support the charitable and social activities of BaHam.

The module supports two types of content:

- **Articles:** Formal or informative articles submitted by authors selected by BaHam.
- **Experiences:** Practical experiences and lessons learned from activities related to poverty alleviation and social support, submitted by registered users.

Both content types must be reviewed by BaHam staff before public publication.

## 2. Module Actors

### 2.1. Selected Article Authors

Articles are submitted by individuals selected by BaHam to contribute formal and informative content.

- Article authors do not require a separate public user role.
- Author selection and authorization take place outside this module.
- The module does not include an author-selection or author-management workflow in the initial release.
- Only individuals authorized by BaHam can submit articles.

### 2.2. Registered Users

Any registered user can:

- Submit practical experiences for review.
- Edit their submitted experiences.
- Delete their submitted content.
- Select relevant tags for their submissions.
- Save published articles and experiences.
- Share published articles and experiences.

Registered users cannot submit articles unless they have been selected by BaHam as article contributors.

### 2.3. BaHam Staff Members

Authorized BaHam staff members are responsible for:

- Reviewing submitted articles and experiences.
- Approving content for publication.
- Rejecting submitted content.
- Reviewing modifications to previously published content.
- Managing published articles and experiences.
- Creating and managing content tags.
- Managing the publication status of content.

Initially, one staff member may handle these responsibilities. The permission structure should support multiple staff members in the future.

## 3. Main Features

### 3.1. Article Submission

Selected authors can submit formal or informative articles related to poverty alleviation and social support.

- Articles must be reviewed before publication.
- Only authorized authors can submit articles.
- Submitted articles remain unavailable to the public until approved by BaHam staff.

### 3.2. Experience Submission

Any registered user can submit practical experiences related to poverty alleviation and social support.

Experiences may describe:

- Practical lessons learned from charitable activities.
- Experiences from supporting individuals and families.
- Challenges encountered during social and charitable activities.
- Effective approaches and solutions.
- Knowledge gained through field activities.

All submitted experiences must be reviewed before publication.

### 3.3. Content Review and Publication

All articles and experiences require staff approval before becoming publicly available.

Authorized staff members can:

- Review submitted content.
- Approve content for publication.
- Reject submitted content.
- Review updated versions of previously published content.

Rejected content must not be publicly displayed.

### 3.4. Content Editing

Users can edit their own submitted content.

Any modification to previously published content must go through staff review before the updated version becomes public.

**Published Content Update Policy:**

- The previously published version remains publicly available while the updated version is under review.
- The updated version replaces the previous version only after staff approval.
- If the updated version is rejected, the previous published version remains available.

### 3.5. Content Deletion

Users can delete content they have submitted whenever they choose.

- Users do not need staff approval to delete their own content.
- Users do not need to provide a reason for deletion.
- Users can delete both unpublished and previously published content.
- Deleted content is no longer publicly accessible.

The system should handle the deletion of related records consistently with the platform's general data and audit requirements.

### 3.6. Saving and Sharing Content

Published articles and experiences support:

- **Saving:** Registered users can save content to access it later through their personal dashboard.
- **Sharing:** Users can share published content through its public link.

### 3.7. Content Tags

BaHam staff members manage the available content tags.

When submitting an article or experience, users can select multiple relevant tags from the available tags.

Tags help organize content and make it easier for visitors to discover related materials.

## 4. User Workflows

### 4.1. Submitting an Article

1. An authorized author enters the article submission section.
2. The author provides the article content.
3. The author selects relevant tags.
4. The author submits the article.
5. The article enters the staff review process.
6. A staff member reviews the submission.
7. If approved, the article becomes publicly available.
8. If rejected, the article remains unpublished.

### 4.2. Submitting an Experience

1. A registered user enters the experience submission section.
2. The user provides their practical experience.
3. The user selects relevant tags.
4. The user submits the experience.
5. The experience enters the staff review process.
6. A staff member reviews the submission.
7. If approved, the experience becomes publicly available.
8. If rejected, the experience remains unpublished.

### 4.3. Editing Submitted Content

1. The user edits their previously submitted content.
2. The modified version enters the staff review process.
3. The modified version remains unpublished until approval.
4. If the content was already published, its previous version remains publicly available.
5. After approval, the updated version replaces the previous version.

### 4.4. Deleting Submitted Content

1. The user selects their own submitted content.
2. The user chooses the delete option.
3. The content is deleted without requiring staff approval or a deletion reason.
4. Deleted content is no longer publicly accessible.

### 4.5. Saving and Sharing Content

- Registered users can save published content to their personal saved-content list.
- Users can share published content through its public link.
- Saved content is accessible through the user's dashboard.

## 5. Staff Workflows

### 5.1. Reviewing Submitted Content

Authorized staff members can access submitted articles and experiences awaiting review.

For each submission, staff members can:

- View the complete content.
- Review its associated tags.
- Approve it for publication.
- Reject it.

### 5.2. Reviewing Content Modifications

When a user modifies previously published content:

- The updated version enters the review queue.
- Staff members review the modified version.
- The previous published version remains available until the new version is approved.
- After approval, the updated version becomes the public version.

### 5.3. Managing Tags

Authorized staff members can:

- Create new tags.
- Edit existing tags.
- Manage the available tags.
- Control which tags are available for new submissions.

The handling of tags already associated with published content must be defined in the detailed design.

### 5.4. Managing Published Content

Authorized staff members can manage published articles and experiences according to their assigned module permissions.

Important staff actions related to content review and publication should be traceable.

## 6. Business Rules

1. Articles and experiences are two distinct content types.
2. Articles can only be submitted by authors selected by BaHam.
3. The initial release does not include an in-platform author-selection or author-management feature.
4. Any registered user can submit practical experiences.
5. Both articles and experiences must be reviewed before publication.
6. Only approved content can be publicly displayed.
7. Users can edit their own submitted content.
8. Modifications to previously published content require staff approval before replacing the published version.
9. The previous published version remains available while an updated version is awaiting review.
10. Users can delete their own submitted content at any time without staff approval or providing a reason.
11. Only tags managed by authorized staff members are available for selection.
12. Users can select multiple relevant tags for their submissions.
13. The initial release does not include comments or likes.
14. Registered users can save published content.
15. Published content can be shared through public links.
16. The module must follow the platform-wide account and permission rules.

## 7. Statuses and State Transitions

The following statuses represent the core content review lifecycle:

| Status | Description |
|---|---|
| Pending Review | Content has been submitted and is awaiting staff review. |
| Published | Content has been approved and is publicly available. |
| Rejected | Content has been rejected and is not publicly available. |
| Pending Update Review | An updated version of previously submitted content is awaiting staff approval. |

Both articles and experiences use the same content review status model.

For previously published content, the Pending Update Review status applies to the new version while the existing published version remains available.

## 8. User Dashboard

The user's dashboard should provide access to their submitted content and related activities.

Potential capabilities include:

- Viewing submitted experiences.
- Viewing articles submitted by the user, if authorized to submit articles.
- Checking the review status of submissions.
- Editing submitted content.
- Deleting submitted content.
- Viewing and managing saved content.

The dashboard should display the relevant content management options based on the user's permissions.

## 9. Staff Dashboard

The staff dashboard should provide tools for managing this module, including:

- Viewing articles awaiting review.
- Viewing experiences awaiting review.
- Approving or rejecting submissions.
- Reviewing content modifications.
- Managing published articles and experiences.
- Creating and managing tags.
- Viewing relevant content history and review actions.

Access to these capabilities must follow the platform's staff permission model.

## 10. Privacy and Security

1. Only authorized article authors can submit articles.
2. Only registered users can submit experiences.
3. Users must only be able to edit or delete their own submissions.
4. Content must not become publicly available before staff approval.
5. Modifications to published content must be reviewed before replacing the published version.
6. Users must only be able to access and manage their own saved-content lists.
7. Administrative actions related to content review and publication should be traceable.
8. The module must follow the platform-wide account, authentication, and permission rules.
9. Content must not expose personal or identifying information about supported families without appropriate authorization.

## 11. Initial Release Scope

The initial release of this module includes:

- Public display of approved articles.
- Public display of approved experiences.
- Article submission by authors selected by BaHam.
- Experience submission by registered users.
- Staff review and approval or rejection of submissions.
- Staff review of content modifications.
- User editing and deletion capabilities.
- Administrator-managed content tags.
- User selection of multiple tags for submitted content.
- Saving published content.
- Sharing published content.
- User dashboard features for submitted and saved content.
- Staff dashboard tools for reviewing and managing content.

## 12. Out of Scope

The following features are excluded from the initial release:

- Public comments on articles and experiences.
- Likes and reactions.
- Public discussion forums.
- A full social networking system.
- Automated content approval.
- Automated content recommendation mechanisms.
- In-platform author selection and author management.
- Advanced editorial workflows involving multiple reviewers.

These features may be reconsidered in future development phases.

## 13. Open Decisions

The following details require further clarification during the functional design phase:

1. **Rejected Submissions:** Can users edit and resubmit rejected experiences, and can selected authors resubmit rejected articles?
2. **Review Feedback:** Must staff provide a reason when rejecting a submission?
3. **User Notifications:** Should users receive platform notifications when their submissions are approved, rejected, or require changes?
4. **Content Authorship Display:** Which author information should be publicly displayed alongside articles and experiences?
5. **Tag Management:** How should tags be handled when they are renamed or deactivated after being associated with published content?
6. **Content Structure:** What specific fields and formatting options should be available when submitting articles and experiences?

These decisions should be finalized before the detailed functional and technical design of the module.
