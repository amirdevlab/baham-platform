# Knowledge of Poverty Alleviation Module

## 1. Introduction and Purpose

The Knowledge of Poverty Alleviation module provides a platform for sharing knowledge, articles, and practical experiences related to poverty alleviation.

Its purpose is to make useful knowledge and real-world experiences accessible to the public, encourage knowledge sharing, and support the charitable and social activities of BaHam.

The module supports two types of user-submitted content:

- **Articles:** Formal or informative articles submitted by users for publication.
- **Experiences:** Practical experiences and lessons learned from activities related to poverty alleviation and social support.

Both content types follow the same submission and administrative review process.

## 2. Module Actors

### 2.1. Registered Users

Any registered user can:

- Submit an article for review.
- Submit an experience for review.
- Edit their submitted content.
- Delete their submitted content.
- Select relevant tags for their submissions.
- Comment on published articles and experiences.
- Like published content.
- Save published content.
- Share published content.

There is no separate author role. Article and experience submission is available to ordinary registered users.

### 2.2. Administrator

The administrator is responsible for:

- Reviewing submitted articles and experiences.
- Approving content for publication.
- Rejecting submitted content.
- Reviewing modifications to previously published content.
- Managing published articles and experiences.
- Creating and managing content tags.
- Managing comments and other content-related activities, subject to the applicable permissions and rules.

## 3. Main Features

### 3.1. Article Submission

Registered users can submit articles through the article-sharing section.

An article must be reviewed by the administrator before it becomes publicly available.

### 3.2. Experience Submission

Registered users can submit their practical experiences related to poverty alleviation and social support.

Submitted experiences follow the same administrative review process as articles.

### 3.3. Content Review and Publication

All submitted articles and experiences require administrative approval before publication.

The administrator can approve or reject submitted content.

### 3.4. Content Editing and Deletion

Users can edit and delete their submitted content.

Every modification to previously submitted content must be approved by the administrator before the modified version is published.

### 3.5. Comments

Registered users can submit comments under published articles and experiences.

### 3.6. Content Interaction

Published articles and experiences support the following interactions:

- Liking content.
- Saving content.
- Sharing content.
- Commenting on content.

### 3.7. Content Tags

The administrator manages the available tags.

When submitting an article or experience, users can select multiple relevant tags from the available tags.

Tags help organize content and make it easier to discover related materials.

## 4. User Workflows

### 4.1. Submitting an Article

1. The user enters the article-sharing section.
2. The user provides the article content and selects relevant tags.
3. The user submits the article.
4. The article enters the administrative review process.
5. The administrator approves or rejects the article.
6. If approved, the article becomes publicly available.
7. If rejected, the article is not published.

### 4.2. Submitting an Experience

1. The user enters the experience-sharing section.
2. The user provides the experience content and selects relevant tags.
3. The user submits the experience.
4. The experience enters the administrative review process.
5. The administrator approves or rejects the experience.
6. If approved, the experience becomes publicly available.
7. If rejected, the experience is not published.

### 4.3. Editing Submitted Content

1. The user edits their previously submitted article or experience.
2. The modified content is submitted for administrative review.
3. The modified version must be approved before publication.
4. Until approval, the previously published version and the modified version must be handled according to the final publication policy.

### 4.4. Deleting Submitted Content

Users can request or perform deletion of their submitted content. The exact deletion behavior and its effect on previously published content require further definition.

### 4.5. Interacting with Published Content

Users can interact with published articles and experiences by:

- Submitting comments.
- Liking content.
- Saving content.
- Sharing content.

## 5. Staff Workflows

### 5.1. Reviewing Submitted Content

The administrator can access submitted articles and experiences awaiting review.

For each submission, the administrator can:

- Review the content.
- Approve it for publication.
- Reject it.

### 5.2. Reviewing Content Modifications

When a user edits previously submitted content, the modified version must be reviewed by the administrator.

The modified version becomes eligible for publication only after approval.

### 5.3. Managing Tags

The administrator can create, edit, and manage the tags available to users when submitting content.

### 5.4. Managing Published Content

The administrator is responsible for managing published articles and experiences.

The detailed permissions and available management operations should follow the overall administrative permission model of the platform.

## 6. Business Rules

1. Any registered user can submit articles and experiences.
2. There is no separate author role.
3. Articles and experiences follow the same submission and review workflow.
4. Submitted articles and experiences must be approved by the administrator before publication.
5. The administrator can approve or reject submitted content.
6. Users can edit and delete their submitted content.
7. Every modification to submitted content requires administrative approval before the modified version is published.
8. Only tags created and managed by the administrator are available for selection.
9. Users can select multiple tags relevant to their content.
10. Only registered users can submit comments.
11. Published content supports comments, likes, bookmarks, and sharing.

## 7. Statuses and State Transitions

The following statuses represent the core content review lifecycle:

| Status | Description |
|---|---|
| Pending Review | Content has been submitted and is awaiting administrator review. |
| Published | Content has been approved and is publicly available. |
| Rejected | Content has been rejected and is not publicly available. |
| Pending Update Review | An edit to previously submitted content is awaiting administrator approval. |

Both articles and experiences use the same status model.

The exact handling of previously published content while an updated version is awaiting review remains an open decision.

## 8. User Dashboard

The user's dashboard should provide access to their submitted content and related activities.

Potential capabilities include:

- Viewing submitted articles.
- Viewing submitted experiences.
- Checking the review status of submissions.
- Editing submitted content.
- Deleting submitted content.
- Viewing and managing saved content.

The exact dashboard layout and additional capabilities can be defined during the relevant design phase.

## 9. Staff Dashboard

The administrator dashboard should provide tools for managing the module, including:

- Viewing articles awaiting review.
- Viewing experiences awaiting review.
- Approving or rejecting submissions.
- Reviewing content modifications.
- Managing published articles and experiences.
- Creating and managing tags.
- Managing comments and content interactions according to the platform's administrative policies.

## 10. Privacy and Security

1. Only registered users can submit articles, experiences, and comments.
2. Users must only be able to edit or delete their own submissions, unless an authorized administrator performs the operation.
3. Content must not become publicly available before administrative approval.
4. Modifications to published content must be reviewed before the modified version is published.
5. Administrative actions related to content review and management should be traceable.
6. The module must follow the platform-wide account, authentication, and permission rules.

## 11. Initial Release Scope

The initial release of this module includes:

- Public display of approved articles.
- Public display of approved experiences.
- Article submission by registered users.
- Experience submission by registered users.
- Administrative review and approval or rejection of submissions.
- Administrative review of content modifications.
- User editing and deletion capabilities.
- Administrator-managed tags.
- User selection of multiple tags for submitted content.
- Comments on published content.
- Likes.
- Saving and bookmarking.
- Sharing.
- Administrative tools for managing submitted and published content.

## 12. Out of Scope

The following items are not confirmed as part of the initial release and should not be assumed to be included:

- A separate author role or a dedicated author registration process.
- Automated content approval.
- Public discussion forums independent of articles and experiences.
- Advanced content recommendation mechanisms.
- Advanced editorial workflows involving multiple reviewers.

These items may be reconsidered in future development phases.

## 13. Open Decisions

The following details require further clarification:

1. **Comments moderation:** Are comments published immediately, or must the administrator approve them first?
2. **Rejected submissions:** Can users edit and resubmit rejected articles and experiences?
3. **Editing published content:** While an edited version awaits approval, should the previously published version remain publicly visible?
4. **Deletion policy:** Can users immediately delete published content, or must deletion be approved by the administrator?
5. **Review feedback:** Should the administrator provide a reason when rejecting a submission?
6. **User notifications:** Should users receive notifications when their submissions are approved, rejected, or require changes?
7. **Content authorship display:** Which user information should be publicly displayed alongside an article or experience?
8. **Likes and bookmarks:** Should these interactions be limited to registered users?
9. **Tag management:** Can the administrator rename or delete tags that are already associated with published content?

These decisions should be finalized before the detailed functional design of the module.