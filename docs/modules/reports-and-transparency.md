# Reports and Transparency Module
## BaHam Charity Platform

**Module Name:** Reports and Transparency  
**Document Status:** Aligned Requirements Analysis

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

### 3.1. Announcements

Announcements are used to communicate important information, news, updates, and notices. They can be:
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

Performance reports describe the activities, progress, and outcomes of BaHam's projects and initiatives. They can include quantitative indicators, project and activity information, written explanations, and aggregated non-identifying beneficiary information.

They can be public or restricted.

---

## 4. Announcement Management

### 4.1. Announcement Creation

Authorized staff members can create announcements with: Title, Content, Category, Audience type, Target audience (when applicable), Notification channels, and Optional attachments (images and PDF files).

### 4.2. Announcement Visibility

- **Public Announcements:** Available to all website visitors without authentication.
- **Targeted Announcements:** Available only to their selected audience and require authentication.

### 4.3. Target Audience Selection

For targeted announcements, authorized staff members can select:
- All registered users.
- Users with a specific public role.
- Specific organizations.
- All organizations.

### 4.4. Publication

- Announcements are published immediately after creation.
- There is no scheduled publication, separate approval, archive, or unpublish feature.
- Authorized staff members can edit or delete announcements.

### 4.5. Announcement Display

- Announcements are displayed in a dedicated announcements section in the user's dashboard (not directly on the main dashboard page).
- Public announcements are accessible through the public website.

### 4.6. Notification Channels

- In-app notifications, SMS, and Email (all three included in the initial release).

### 4.7. Read Status

- Automatically marked as read when the user opens the announcement.
- No separate administrative delivery or read-rate analytics are required in the initial release.

### 4.8. Interaction

Announcements do not support comments, replies, or reactions.

---

## 5. Category Management

Authorized staff members can dynamically create, edit, and delete categories used for announcements and reports.

---

## 6. Financial Reports

### 6.1. Purpose

Financial reports provide transparent information about BaHam's financial activities across individual projects, specific activities, or overall organizational performance.

### 6.2. Report Information

Financial reports include total contributions, total expenses, net financial summaries, and project/activity breakdowns. They are numerical in nature and do not require textual explanations in the initial release.

### 6.3. Financial Contribution and Expense Data Source

The **Donations** module is the single authoritative source for all financial contributions (including both online and off-platform contributions) and all donation-related expense records.

The Reports and Transparency module retrieves aggregated financial data from Donations rather than independently recording contributions or expenses. Duplicate calculation, manual contribution entry, or competing expense workflows inside Reports are not permitted.

### 6.4. Public and Restricted Financial Reports

Financial reports can be public or restricted to: all registered users, users with a specific public role, specific organizations, or all organizations.

### 6.5. Financial Privacy

Public financial reports present aggregated financial information and must not expose individual financial transactions, donor identities, or personal financial information.

### 6.6. Export

Authorized staff members can export financial reports to Excel.

---

## 7. Performance Reports

### 7.1. Purpose

Performance reports present the activities, progress, and outcomes of BaHam's projects and initiatives.

### 7.2. Data Sources

- **Automatically Retrieved Data:** Quantitative indicators already recorded in other modules (e.g., completed activities, non-financial contributions).
- **Manually Entered Information:** Written explanations, descriptions, and indicators not maintained in other modules.

### 7.3. Public and Restricted Performance Reports

Can be public or restricted to: all registered users, users with a specific public role, specific organizations, or all organizations.

### 7.4. Beneficiary Privacy

Information about supported individuals and families must be presented only in aggregated and non-identifying form.

### 7.5. Export

Authorized staff members can export performance reports to Excel.

---

## 8. Statistical Boxes on the Public Website

### 8.1. Manually Managed Statistical Boxes

Authorized staff can create, edit, delete, and reorder manual statistical boxes (title + numerical value). Only the latest value is maintained.

### 8.2. Automatically Generated Statistical Boxes

Retrieve predefined platform-wide indicators from their authoritative source modules. Staff can toggle visibility and change display order, but cannot manually edit values.

### 8.3. Module Boundaries

Cooperative-specific statistics and activity reports remain owned and published within the Cooperative module.

---

## 9. Targeted Report Notifications

- **Channels:** In-app, SMS, and Email.
- **Recipients:** All registered users, specific public roles, specific organizations, or all organizations.
- **Organization-Specific Access:** Accessible only to the currently active representative; access transfers upon approved representative change. Enforced on the backend.

---

## 10. Content Management Rules

- Immediate publication on creation.
- No separate approval workflow, scheduled publication, archive/unpublish feature, historical value tracking for manual stat boxes, or search/filtering in the initial release.

---

## 11. Module Boundaries and Responsibilities

- **Donations:** Single source of truth for all financial contributions (online and off-platform) and donation-related expenses.
- **Cooperative:** Owns cooperative-specific statistics and activity reports.
- **Smart Charity:** Owns non-financial contribution offers and statuses.
- **Charity Ecosystem:** Owns organization profiles and active representative relationships.
- **Accounts:** Owns user accounts, identity, and public roles.
- **Notification Services:** Shared infrastructure handles actual delivery across in-app, SMS, and email.

---

## 12. Access Control and Privacy

- Public content requires no authentication.
- Restricted and organization-specific content is enforced on the backend.
- Public reports must never expose donor identities, individual transactions, or beneficiary personal data.

---

## 13. Initial Release Scope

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
| Automatic contribution and expense data retrieval from Donations | Yes |
| Manual entry of off-platform contributions in Reports | No (managed in Donations) |
| Manual expense entry in Reports | No (managed in Donations) |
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

## 14. Current Status

Aligned with `docs/03-cross-module-analysis.md` and `docs/backend/reports-design.md`.
