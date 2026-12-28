# Reports and Transparency Module
## BaHam Charity Platform

**Module Name:** Reports and Transparency  
**Document Status:** Initial Requirements Analysis

---

## 1. Overview and Purpose

The Reports and Transparency module is responsible for presenting BaHam's activities, performance indicators, financial information, public announcements, and targeted reports.

The module aims to improve transparency, keep users and charitable organizations informed, and provide reliable information about the organization's activities and the use of donated resources.

The module supports both public content, which can be accessed by all website visitors, and restricted content, which is available only to selected registered users or organizations.

The module includes the following main capabilities:

- Public announcements.
- Targeted announcements.
- Public and restricted financial reports.
- Public and restricted performance reports.
- Manually managed statistical boxes on the website.
- Automatically calculated statistics received from other modules.
- Exporting reports to Excel.

---

## 2. Module Actors

### 2.1. BaHam Administrator

The BaHam administrator is responsible for managing the content and information handled by this module.

Capabilities include:

- Creating, editing, and deleting reports and announcements.
- Managing report and announcement categories.
- Defining target audiences for restricted content.
- Selecting notification delivery channels.
- Managing manually entered website statistics.
- Controlling the visibility of predefined automatic statistics.
- Managing the order of statistical boxes.
- Exporting reports to Excel.

Reports and announcements do not require a separate administrative approval process before publication.

### 2.2. Public Visitors

Public visitors include both registered and unregistered people who access the website.

They can:

- View public announcements.
- View public financial reports.
- View public performance reports.
- View public statistical boxes.

They cannot access restricted content.

### 2.3. Registered Users

Registered users can access public content and restricted content addressed to them.

Depending on their roles and organizational relationships, they may receive targeted announcements and reports.

### 2.4. Registered Organizations

Organizations approved and published through the Charity Ecosystem module can receive announcements and reports specifically addressed to them.

Only the organizations selected by the administrator, or the applicable organization audience group, can access the corresponding restricted content.

---

## 3. Content Types

The module manages three main types of content:

### 3.1. Announcements

Announcements are informational messages published by the administrator.

They can be:

- **Public announcements:** Available to all website visitors.
- **Targeted announcements:** Available only to selected registered users or organizations.

Announcements are displayed in the relevant announcements section.

### 3.2. Financial Reports

Financial reports present information about financial contributions and expenses.

They can be:

- **Public financial reports:** Available to all website visitors.
- **Restricted financial reports:** Available only to selected registered users or organizations.

Financial reports can be created independently for individual projects or activities.

### 3.3. Performance Reports

Performance reports describe the activities and outcomes of BaHam's projects and initiatives.

They can include:

- Quantitative performance indicators.
- Textual descriptions of completed activities.
- Information about supported individuals and families.
- Results and outcomes of projects.

Performance reports can also be public or restricted.

Financial reports and performance reports are independent content types. Creating, editing, or deleting one does not require creating or modifying the other.

---

## 4. Announcement Management

### 4.1. Announcement Creation

The administrator can create public or targeted announcements.

Announcements are published immediately after creation.

Future scheduled publication is not supported in the initial scope.

### 4.2. Public Announcements

Public announcements are displayed in the public announcements section of the website.

All visitors, including unregistered users, can access them.

Announcements are displayed in chronological order, with the newest announcements appearing first.

Public announcement search and filtering are not required in the initial scope.

### 4.3. Targeted Announcements

Targeted announcements are available only to selected audience groups.

The administrator can select one or more of the following audience groups:

- All registered users.
- Users with a specific public role.
- Specific organizations registered in the Charity Ecosystem module.
- All organizations registered in the Charity Ecosystem module.

Multiple audience groups can be selected simultaneously.

Targeted announcements are displayed only in the announcements section of the selected users' or organizations' dashboards.

They are not displayed on the main dashboard page.

### 4.4. Announcement Delivery Channels

For each announcement, the administrator can select one or more delivery channels:

- In-app notification and display in the user's announcements section.
- SMS.
- Email.

The administrator determines which channels are used for each announcement.

### 4.5. Announcement Read Status

When a user opens an announcement, the system automatically marks it as read.

Users do not need to manually change the read status.

The system does not need to provide the administrator with statistics or detailed reports about announcement delivery and read status.

### 4.6. Announcement Interaction

Announcements are informational content.

Users cannot:

- Comment on announcements.
- Reply to announcements.
- Submit reactions or other forms of interaction.

### 4.7. Announcement Attachments

Announcements can include:

- Images.
- PDF files.

Attachments are optional.

---

## 5. Category Management

The administrator can create and manage categories for reports and announcements.

Category management includes:

- Creating categories.
- Editing category information.
- Deleting categories.
- Assigning a category to a report or announcement.

Categories are not limited to a predefined list.

The administrator defines the categories according to the organization's needs.

---

## 6. Financial Reports

### 6.1. General Requirements

Financial reports present the financial information of BaHam's projects and activities.

The module supports separate financial reports for individual projects or activities, as well as aggregated financial information across projects.

Examples include:

- Food package distribution projects.
- Stationery support projects.
- Medical assistance projects.

Each project or activity can have its own independent financial report.

### 6.2. Financial Report Visibility

Each financial report can be either:

- Public.
- Restricted to selected audiences.

The administrator determines the visibility of each report.

Restricted financial reports are displayed in a dedicated section of the selected users' or organizations' dashboards.

They are not displayed in the announcements section.

### 6.3. Financial Report Audience Selection

For restricted financial reports, the administrator can select one or more audience groups:

- All registered users.
- Users with a specific public role.
- Specific organizations registered in the Charity Ecosystem module.
- All organizations registered in the Charity Ecosystem module.

Multiple audience groups can be selected simultaneously.

### 6.4. Financial Report Data

Financial reports include information about:

- Financial contributions received.
- Expenses.
- Total amounts received.
- Total expenses.
- Financial information broken down by project or activity.

Financial information must be available both at the individual project level and in aggregated reports covering all projects.

### 6.5. Recording Financial Contributions

Financial contribution information can be obtained through two methods:

1. **Automatic retrieval:** Contribution information can be received from the Donations module.
2. **Manual entry:** The administrator can manually enter financial contribution information.

The Reports and Transparency module must not independently manage donation transactions or payment processing.

The Donations module remains responsible for donation transactions and their primary records.

### 6.6. Recording Expenses

Expenses are entered manually by the administrator.

The administrator can record expenses associated with individual projects or activities.

Expense information is managed within this module for reporting purposes.

### 6.7. Public Financial Information

Public financial reports must present aggregated financial amounts.

They must not expose:

- Individual donation transactions.
- Donor identities.
- Personal information of donors.

Financial information can be presented as totals and breakdowns for individual projects or activities.

### 6.8. Financial Report Content

Financial reports contain numerical financial information.

Textual explanations or additional narrative descriptions are not required for financial reports.

### 6.9. Financial Report Export

The administrator must be able to export financial reports to Excel files.

The export capability must support individual project reports and aggregated financial information.

---

## 7. Performance Reports

### 7.1. General Requirements

Performance reports describe the activities, achievements, and outcomes of BaHam's projects and initiatives.

They can be created independently of financial reports.

### 7.2. Performance Report Content

A performance report can include:

#### Quantitative Indicators

Examples include:

- Number of distributed food packages.
- Number of supported families.
- Number of supported individuals.
- Number of completed activities.

#### Textual Descriptions

The administrator can provide descriptions of:

- Activities performed.
- Services delivered.
- Project outcomes.
- Other relevant information about the project's performance.

### 7.3. Performance Report Visibility

Each performance report can be either:

- Public.
- Restricted to selected audiences.

The administrator determines the visibility when creating or managing the report.

### 7.4. Restricted Performance Reports

Restricted performance reports are displayed in a dedicated section of the selected users' or organizations' dashboards.

They are not displayed in the announcements section.

The administrator can select one or more audience groups:

- All registered users.
- Users with a specific public role.
- Specific organizations registered in the Charity Ecosystem module.
- All organizations registered in the Charity Ecosystem module.

### 7.5. Performance Report Export

The administrator must be able to export performance reports to Excel files.

---

## 8. Statistical Boxes on the Public Website

The module manages statistical boxes displayed in designated areas of the public website.

These boxes present selected indicators in a concise visual format.

Statistical boxes are divided into two types.

### 8.1. Manually Managed Statistical Boxes

The administrator can create any number of manually managed statistical boxes.

For each box, the administrator can:

- Define its subject or title.
- Enter the statistical value.
- Edit the title and value.
- Delete the box.
- Change its display order.

Only the latest manually entered value needs to be stored.

Historical values and change history are not required.

The last update date is not displayed to public visitors.

### 8.2. Automatically Calculated Statistical Boxes

Some statistical boxes are predefined and receive their values automatically from relevant platform modules.

For example:

- Number of users registered for Smart Charity.

The administrator cannot manually edit the values of these predefined automatic boxes.

The administrator can only enable or disable their visibility on the public website.

Their values are updated automatically using information provided by the relevant modules.

### 8.3. Statistical Box Ordering

The administrator can change the display order of statistical boxes.

The selected order determines how the boxes appear on the public website.

---

## 9. Targeted Report Notifications

When a restricted financial or performance report is published, the administrator can notify its selected audiences.

The available notification channels are:

- In-app notification.
- SMS.
- Email.

The administrator can select one or more channels for each report.

The report itself remains accessible through the dedicated reports section of the selected users' or organizations' dashboards.

Notifications inform recipients about the availability of the report; they do not replace the report's dedicated dashboard location.

---

## 10. Report and Announcement Management Rules

### 10.1. Editing and Deleting

The administrator can edit or delete reports and announcements.

Separate deactivation or unpublishing functionality is not required.

### 10.2. Publication

Reports and announcements are published immediately after creation.

A separate administrative approval workflow is not required.

### 10.3. Historical Records

A separate archive of previous reports and announcements is not required.

Only current and published content needs to be available through the module's management interface.

Historical versions of manually entered statistical values are also not required.

### 10.4. Search and Filtering

Search and filtering are not required for public announcements or the initial management scope of this module.

Public announcements are displayed in chronological order, with the newest items first.

---

## 11. Module Boundaries and Dependencies

The Reports and Transparency module is responsible for presenting and managing reporting content. It must not take ownership of the primary business data managed by other modules.

### 11.1. Donations Module

The Donations module remains responsible for:

- Donation transactions.
- Payment processing.
- Primary donation records.

The Reports and Transparency module can retrieve contribution information from Donations for financial reporting.

It can also accept manually entered contribution amounts for reporting purposes.

### 11.2. Smart Charity Module

The Smart Charity module remains responsible for managing non-financial contributions and related registration information.

The Reports and Transparency module can receive relevant statistics automatically, such as the number of users registered for Smart Charity.

### 11.3. Charity Ecosystem Module

The Charity Ecosystem module remains responsible for organization registration, review, publication, and organization information.

The Reports and Transparency module uses the organizations and their registered status to determine eligible audiences for targeted announcements and reports.

### 11.4. Accounts Module

The Accounts module remains responsible for user accounts, authentication, and public user roles.

The Reports and Transparency module uses account and role information to determine access to targeted content.

The module must not create or independently manage user roles.

### 11.5. Notification Delivery

The module determines the content, recipients, and selected delivery channels for announcements and report notifications.

Actual SMS, email, and in-app notification delivery should use the platform's appropriate notification capabilities or services.

---

## 12. Access Control and Privacy

The module must enforce access restrictions for targeted content.

The main rules are:

- Public content is accessible to all website visitors.
- Restricted content is accessible only to the selected audience groups.
- Users must not be able to access reports or announcements addressed to other users or organizations.
- Organization-targeted content must be accessible only to the selected eligible organizations.
- Public financial reports must not expose individual donor identities or individual donation transactions.
- Beneficiary information must be handled responsibly and must not be unnecessarily exposed through public reports.

Access control must be enforced by the backend, not only by hiding content in the frontend.

---

## 13. Initial Scope Summary

| Capability | Initial Requirement |
|---|---|
| Public announcements | Supported |
| Targeted announcements | Supported |
| Public financial reports | Supported |
| Restricted financial reports | Supported |
| Public performance reports | Supported |
| Restricted performance reports | Supported |
| Audience group selection | Multiple selections supported |
| In-app notifications | Supported |
| SMS notifications | Supported |
| Email notifications | Supported |
| Announcement read status | Automatically updated when opened |
| Announcement comments and replies | Not supported |
| Announcement delivery/read statistics for administrator | Not required |
| Announcement and report attachments | Images and PDF files |
| Dynamic category management | Supported |
| Public announcement search and filtering | Not required |
| Chronological announcement display | Supported |
| Manual statistical boxes | Supported |
| Automatic statistical boxes | Supported |
| Statistical box ordering | Supported |
| Manual expense entry | Supported |
| Automatic and manual contribution amount entry | Supported |
| Financial reports by project/activity | Supported |
| Aggregated financial reports | Supported |
| Financial report textual explanations | Not required |
| Excel export | Supported |
| PDF export | Not required |
| Scheduled publication | Not supported |
| Historical report archive | Not required |
| Historical statistical values | Not required |

---

## 14. Future Technical Design

The following details must be addressed during technical design and implementation:

- Database schema for reports, announcements, categories, and statistical boxes.
- API endpoints and access-control rules.
- Integration interfaces for retrieving data from Donations and Smart Charity.
- Notification delivery integration for SMS, email, and in-app notifications.
- Excel export structure and formatting.
- File upload validation and storage for images and PDF documents.
- Handling of deleted categories that are already assigned to existing content.
- Validation of manually entered financial and statistical values.

These details are implementation concerns and do not change the confirmed business requirements in this document.

---

## 15. Current Module Status

| Area | Status |
|---|---|
| Module purpose and responsibilities | Defined |
| Public announcements | Defined |
| Targeted announcements | Defined |
| Audience selection rules | Defined |
| Notification channels | Defined |
| Announcement read status | Defined |
| Category management | Defined |
| Financial report requirements | Defined |
| Financial data sources | Defined |
| Expense management | Defined |
| Performance report requirements | Defined |
| Public and restricted report visibility | Defined |
| Statistical box management | Defined |
| Automatic statistics integration | Defined |
| Excel export | Defined |
| Module boundaries and dependencies | Defined |
| Database schema | Pending |
| API design | Pending |
| Notification service integration | Pending |
| Detailed implementation | Pending |