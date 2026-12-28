# Reports and Transparency Module
## BaHam Charity Platform

**Module Name:** Reports and Transparency  
**Document Status:** Revised Requirements Analysis

---

## 1. Overview and Purpose

The Reports and Transparency module is responsible for presenting BaHam's financial information, organization-wide performance reports, announcements, and platform-wide statistics.

Its primary goals are:

- Providing transparency regarding BaHam's financial activities.
- Communicating important announcements to users and organizations.
- Presenting performance reports about projects and activities.
- Displaying relevant platform-wide statistics.
- Providing authorized staff members with tools to manage and publish reports.
- Supporting public and restricted access to information.

This module retrieves relevant information from other modules when necessary. It does not replace the modules responsible for managing the original data.

---

## 2. Actors and Users

The module involves the following actors:

### 2.1. Authorized Staff Members

Staff members with appropriate permissions can:

- Create, edit, and delete announcements.
- Create, edit, and delete financial and performance reports.
- Manage report and announcement categories.
- Manage manually entered website statistics.
- Control the visibility of automatically generated statistics.
- Select announcement and report audiences.
- Select notification channels.
- Export reports to Excel.

Access to these operations is controlled by staff permissions.

### 2.2. Public Visitors

Public visitors can:

- View publicly available announcements.
- View published public financial reports.
- View published public performance reports.
- View public website statistics.

### 2.3. Registered Users

Registered users can:

- View public announcements and reports.
- Receive announcements and reports targeted at them.
- View their received announcements and reports through their dashboard.
- Access announcements and reports according to their assigned roles and permissions.

### 2.4. Organization Representatives

Organization representatives can:

- View public announcements and reports.
- Receive announcements and reports targeted at their organization.
- Access organization-specific reports through a dedicated section of their dashboard.

Only the currently active representative of an organization can access reports specifically targeted at that organization.

---

## 3. Content Types

The module manages three main types of content:

### 3.1. Announcements

Announcements are used to communicate important information, news, updates, and notices.

They can be:

- Public: Available to everyone.
- Targeted: Available only to selected users, roles, or organizations.

### 3.2. Financial Reports

Financial reports present information about BaHam's financial activities, including:

- Total financial contributions.
- Total expenses.
- Financial summaries.
- Project-specific and activity-specific financial breakdowns.

They can be public or restricted.

### 3.3. Performance Reports

Performance reports describe the activities, progress, and outcomes of BaHam's projects and initiatives.

They can include:

- Quantitative indicators.
- Project and activity information.
- Written explanations.
- Information about supported individuals and families, presented only in aggregated and non-identifying form.

They can be public or restricted.

---

## 4. Announcement Management

### 4.1. Announcement Creation

Authorized staff members can create announcements with the following information:

- Title.
- Content.
- Category.
- Audience type.
- Target audience, when applicable.
- Notification channels.
- Optional attachments, including images and PDF files.

### 4.2. Announcement Visibility

Announcements can have two visibility types:

**Public Announcements**

- Available to all website visitors.
- Do not require registration or authentication.

**Targeted Announcements**

- Available only to their selected audience.
- Require authentication.
- Must be accessible only to the intended recipients.

### 4.3. Target Audience Selection

For targeted announcements, authorized staff members can select one or more of the following audiences:

- All registered users.
- Users with a specific public role.
- Specific organizations.
- All organizations.

### 4.4. Publication

- Announcements are published immediately after creation.
- There is no scheduled publication feature.
- No separate approval process is required.
- Authorized staff members can edit or delete announcements.
- There is no separate archive or unpublish feature.

### 4.5. Announcement Display

- Announcements are displayed in a dedicated announcements section in the user's dashboard.
- They are not displayed directly on the main dashboard page.
- Public announcements are also accessible through the public website.

### 4.6. Notification Channels

Authorized staff members can select one or more notification channels for each announcement:

- In-app notifications.
- SMS.
- Email.

All three channels are included in the initial release.

### 4.7. Read Status

- The system automatically marks an announcement as read when the user opens it.
- No separate administrative statistics for delivery or read rates are required in the initial release.

### 4.8. Interaction

Announcements do not support:

- Comments.
- Replies.
- Reactions.

---

## 5. Category Management

Authorized staff members can manage categories used for announcements and reports.

They can:

- Create categories.
- Edit existing categories.
- Delete categories.

Categories are managed dynamically through the staff management panel.

---

## 6. Financial Reports

### 6.1. Purpose

Financial reports provide transparent information about BaHam's financial activities.

Reports can cover:

- Individual projects.
- Specific activities.
- The overall financial performance of BaHam.

### 6.2. Report Information

Financial reports can include:

- Total contributions.
- Total expenses.
- Net financial summaries.
- Project-specific financial information.
- Activity-specific financial information.
- Other relevant numerical financial indicators.

Financial reports are numerical in nature and do not require textual explanations in the initial release.

### 6.3. Financial Contribution Data Source

The Donations module is the official source of financial contributions recorded through the platform.

The Reports and Transparency module retrieves contribution data from Donations rather than independently recording the same transactions.

Manual contribution entry is permitted only for contributions received outside the platform that have not already been recorded in Donations.

The system must prevent duplicate calculation or reporting of the same contribution.

### 6.4. Expense Data

Expense information is entered manually by authorized staff members.

The module supports recording and managing expenses for financial reporting purposes.

### 6.5. Public and Restricted Financial Reports

Financial reports can be:

- Public.
- Restricted to selected audiences.

For restricted reports, authorized staff members can select:

- All registered users.
- Users with a specific public role.
- Specific organizations.
- All organizations.

### 6.6. Financial Privacy

Public financial reports must present aggregated financial information.

They must not expose:

- Individual financial transactions.
- Donor identities.
- Personal financial information.

### 6.7. Export

Authorized staff members can export financial reports to Excel.

---

## 7. Performance Reports

### 7.1. Purpose

Performance reports present the activities, progress, and outcomes of BaHam's projects and initiatives.

They provide an overview of the organization's performance and help communicate its activities to relevant audiences.

### 7.2. Report Information

Performance reports can include:

- Project and activity descriptions.
- Quantitative performance indicators.
- Activity outcomes.
- Written explanations.
- Information about supported individuals and families, where relevant.

### 7.3. Data Sources

Performance reports can combine two types of information:

**Automatically Retrieved Data**

Quantitative information already recorded in other modules can be retrieved and used in performance reports.

Examples include:

- Completed activities.
- Completed non-financial contributions.
- Other relevant module-specific performance indicators.

The original data remains managed by its respective module.

**Manually Entered Information**

Authorized staff members can provide additional written explanations, descriptions, and details about project activities and outcomes.

Manual entry can also be used for indicators that are not available in other modules.

The module must avoid duplicating primary information already maintained by other modules.

### 7.4. Public and Restricted Performance Reports

Performance reports can be:

- Public.
- Restricted to selected audiences.

For restricted reports, authorized staff members can select:

- All registered users.
- Users with a specific public role.
- Specific organizations.
- All organizations.

### 7.5. Beneficiary Privacy

Information about supported individuals and families must be presented only in aggregated and non-identifying form.

No personal or identifying information about beneficiary families may be exposed in public or restricted performance reports.

### 7.6. Export

Authorized staff members can export performance reports to Excel.

---

## 8. Statistical Boxes on the Public Website

The module provides statistical boxes on the public website to display important numerical information about BaHam's activities and platform.

There are two types of statistical boxes.

### 8.1. Manually Managed Statistical Boxes

Authorized staff members can create and manage manual statistical boxes.

Each box includes:

- Title.
- Numerical value.

Staff members can:

- Create statistical boxes.
- Edit their titles and values.
- Delete statistical boxes.
- Change their display order.

There is no predefined limit on the number of manual statistical boxes.

Only the latest value is maintained and displayed. Historical values, dates, and statistical trends are not required for these boxes.

### 8.2. Automatically Generated Statistical Boxes

Automatically generated boxes retrieve predefined statistics from their respective modules.

Examples include:

- Number of registered users.
- Number of users registered for Smart Charity.
- Other predefined platform-wide indicators.

Rules:

- The indicators are predefined during development.
- Authorized staff members cannot manually change their values.
- Staff members can enable or disable their visibility on the public website.
- The displayed values are retrieved from their original data sources.

### 8.3. Display Order

Authorized staff members can change the order of statistical boxes displayed on the public website.

### 8.4. Module Boundaries

Statistics and activity reports specifically belonging to the Cooperative module remain managed and published within that module.

The Reports and Transparency module does not independently create or manage duplicate versions of Cooperative statistics or activity reports.

However, relevant information from other modules may be retrieved and aggregated when preparing organization-wide reports or platform-wide statistics.

---

## 9. Targeted Report Notifications

The module supports notifications for reports published for specific audiences.

### 9.1. Notification Channels

Authorized staff members can select one or more of the following channels:

- In-app notifications.
- SMS.
- Email.

All three channels are included in the initial release.

### 9.2. Recipient Selection

Authorized staff members can select the intended recipients based on:

- All registered users.
- Specific public roles.
- Specific organizations.
- All organizations.

### 9.3. Report Access

- Reports are accessible through a dedicated reports section in the user's dashboard.
- Users can access only reports for which they are authorized recipients.
- Public reports remain accessible to everyone.

### 9.4. Organization-Specific Access

When a report is targeted at a specific organization:

- Only the organization's currently active representative can access it.
- The report is displayed in the representative's dedicated dashboard section.
- Other organizations and users cannot access it.
- When the organization's representative changes, access is transferred to the new active representative.
- The former representative loses access to organization-specific reports.

Access control must be enforced by the backend, not merely by hiding information in the frontend.

---

## 10. Content Management Rules

The following rules apply to announcements and reports:

- Authorized staff members can edit existing content.
- Authorized staff members can delete existing content.
- Announcements and reports are published immediately after creation.
- No separate approval process is required.
- No scheduled publication is supported.
- There is no separate archive feature.
- There is no separate unpublish or deactivate feature.
- No historical statistical value tracking is required for manually managed statistical boxes.
- Search and filtering capabilities are not included in the initial release.

---

## 11. Module Boundaries and Responsibilities

The Reports and Transparency module depends on information maintained by other modules.

Each module remains responsible for managing its own primary data.

### 11.1. Donations Module

- Owns financial contribution and payment records.
- Provides financial contribution data to Reports and Transparency.
- Does not transfer ownership of financial transactions to this module.

### 11.2. Cooperative Module

- Owns cooperative-specific statistics.
- Owns cooperative activity reports.
- Manages and publishes its own statistics and reports.
- Can provide relevant data for organization-wide aggregated reporting when necessary.

Reports and Transparency must not duplicate the management of Cooperative's own reports and statistics.

### 11.3. Smart Charity Module

- Owns non-financial contribution offers and their statuses.
- Provides relevant activity data for performance reporting.

### 11.4. Charity Ecosystem Module

- Owns organization profiles and their information.
- Provides organization-related information when required for reports and audience selection.

### 11.5. Accounts Module

- Owns user accounts and public roles.
- Provides user and role information for audience selection and access control.
- Provides the relationship between organization representatives and their organizations.

### 11.6. Notification Services

The Reports and Transparency module defines:

- Notification recipients.
- Notification content.
- Notification channels.

The actual delivery of notifications through in-app, SMS, and email is handled through the platform's notification infrastructure or integrated services.

---

## 12. Access Control and Privacy

The module must enforce access control for all reports and announcements.

Key requirements:

- Public content is accessible without authentication.
- Restricted content is accessible only to authorized recipients.
- Organization-specific reports are accessible only to the active representative of the relevant organization.
- Access permissions must be checked on the backend.
- Users must not be able to access restricted content by manipulating frontend requests or URLs.
- Financial reports must not expose individual donor identities or private transaction information.
- Beneficiary information must remain aggregated and non-identifying.
- Staff operations must be limited according to assigned permissions.

---

## 13. Initial Release Scope

The initial release includes:

| Feature | Initial Release |
|---|---|
| Public announcements | Yes |
| Targeted announcements | Yes |
| In-app notifications | Yes |
| SMS notifications | Yes |
| Email notifications | Yes |
| Announcement attachments | Yes |
| Dynamic categories | Yes |
| Public financial reports | Yes |
| Restricted financial reports | Yes |
| Automatic contribution data retrieval | Yes |
| Manual entry of off-platform contributions | Yes |
| Manual expense entry | Yes |
| Public performance reports | Yes |
| Restricted performance reports | Yes |
| Automatic performance data retrieval | Yes |
| Manual performance descriptions | Yes |
| Excel export | Yes |
| Manual statistical boxes | Yes |
| Automatically generated statistical boxes | Yes |
| Statistical box ordering | Yes |
| Organization-specific report access | Yes |
| Comments and reactions | No |
| Scheduled publication | No |
| Separate approval workflow | No |
| Archive and unpublish functionality | No |
| Historical values for manual statistical boxes | No |
| Search and filtering | No |

---

## 14. Future Technical Design Considerations

The following matters will be addressed during technical design:

- Database models for announcements, reports, categories, and statistical boxes.
- Integration with Donations and other modules.
- Reliable aggregation of data from multiple modules.
- Prevention of duplicate financial contribution calculations.
- Role-based and organization-based access control.
- Integration with SMS and email providers.
- In-app notification infrastructure.
- Excel export implementation.
- Backend validation and privacy enforcement.
- Efficient retrieval and display of public statistics.

These considerations do not represent finalized technical implementation decisions.

---

## 15. Current Status

The Reports and Transparency module requirements have been reviewed and revised.

The module is responsible for organization-wide announcements, financial reports, performance reports, and platform-wide statistics.

It relies on other modules as the authoritative sources of their respective data and avoids duplicating their responsibilities.

The detailed technical design and implementation will be addressed in later project phases.