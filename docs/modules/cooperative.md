# Cooperative Module

## 1. Introduction and Purpose

The Cooperative module provides public information about the cooperative's activities, including its mission, goals, coverage statistics, and completed activity reports.

Its primary purpose is to keep the public informed about the cooperative's performance and activities through transparent, periodically updated information.

This module does not collect or manage the needs of beneficiary families.

## 2. Actors

### 2.1. Public Visitors
Public visitors can:
- View the cooperative's introduction, mission, goals, and areas of activity.
- View published coverage statistics.
- View published activity reports and their images.
- Filter activity reports by month and year.
- Access the Smart Charity section to offer in-kind goods and products.

### 2.2. Staff Members
Staff members with Cooperative module management permissions can:
- Manage the cooperative's introduction.
- Add and edit monthly statistics.
- Review and publish statistics.
- Create, edit, publish, and archive activity reports.
- Archive previously published statistics.
- View historical records and changes.

Initially, one staff member may have all Cooperative management permissions. The system should support multiple staff members with different permissions in the future.

## 3. Public Cooperative Page

The public Cooperative page consists of the following sections:

### 3.1. Cooperative Introduction
This section presents:
- Mission
- Goals
- Areas of activity

Authorized staff members can edit this content through the Staff Dashboard.

### 3.2. Coverage Statistics
This section displays the cooperative's published monthly statistics, including:
- Total number of people covered.
- Number of newly covered people during the month.
- Monthly trend charts for both indicators.

Only published statistics are visible to the public.

### 3.3. Activity Reports
This section displays published reports about completed cooperative activities.

Visitors can:
- Browse the list of published reports.
- Open individual report details.
- View related images.
- Filter reports by month and year.

Draft and archived reports must not be visible to public visitors.

### 3.4. Offer In-Kind Contributions
The Cooperative page provides an entry point for individuals and factories interested in offering goods or products.

This entry point redirects users to the Smart Charity module, where they can submit and manage their offers.

The Cooperative module does not implement a separate offer submission or management workflow.

## 4. Monthly Statistics Management

### 4.1. Statistical Indicators

The system must maintain two separate statistical indicators:

1. **Total Covered People:** The total number of people covered by the cooperative at the end of the relevant month.
2. **Newly Covered People:** The number of people newly brought under the cooperative's coverage during that month.

Example:

| Month | Total Covered People | Newly Covered People |
|---|---:|---:|
| Mehr | 1,100 | 100 |
| Aban | 1,180 | 80 |
| Azar | 1,250 | 70 |

These two indicators must be recorded and displayed separately.

### 4.2. Monthly Records

- Statistics must be recorded periodically, by month and year.
- Historical monthly records must be retained.
- Staff members can edit previously recorded statistics.
- Changes to historical statistics must be recorded in a change history.
- Each change must include its timestamp and the responsible staff member.
- The latest corrected value is considered the official value.

### 4.3. Publication Status

Monthly statistics have the following statuses:

- **Draft:** Statistics are saved but are not publicly visible.
- **Published:** Statistics are publicly visible.
- **Archived:** Statistics are removed from public display but remain available in the management system.

Only published statistics are displayed on the public page and included in public statistical charts.

## 5. Activity Reports

### 5.1. Report Information

Each activity report contains:

- Title
- Description and activity details
- Activity date
- Related images
- Publication status

### 5.2. Publication Status

Activity reports have three statuses:

- **Draft:** The report is being prepared and is not publicly visible.
- **Published:** The report is visible to the public.
- **Archived:** The report is no longer publicly visible but remains stored in the management system.

### 5.3. Public Access

Public visitors can:
- View published reports.
- Open report details.
- View related images.
- Filter reports by month and year.

There are no report categories in the initial version.

## 6. Staff Dashboard

Authorized staff members can manage the following information:

### 6.1. Introduction Management
- View and edit the cooperative's introduction.
- Update its mission, goals, and areas of activity.

### 6.2. Statistics Management
- Add monthly statistical records.
- Edit existing monthly records.
- View historical statistics.
- Review change history.
- Publish draft statistics.
- Archive published statistics.

### 6.3. Activity Report Management
- Create activity reports.
- Edit existing reports.
- Add related images.
- Save reports as drafts.
- Publish reports.
- Archive published reports.

## 7. Permissions and Access Control

- Only staff members with the appropriate Cooperative management permissions can manage this module's information.
- Public visitors have read-only access to published content.
- Draft and archived information must not be accessible through public pages.
- The system must retain historical statistical changes and the identity of the staff member responsible for each change.
- The permission structure should support multiple staff members with different responsibilities in the future.

## 8. Privacy and Security

- The Cooperative module must not store beneficiary family needs or personal information as part of its statistical records.
- Public statistics must contain aggregate figures rather than personally identifiable beneficiary information.
- Only authorized staff members can access management functions.
- Historical changes to statistics must remain traceable.

## 9. Initial Release Scope

The initial release includes:

- Public cooperative introduction.
- Staff-managed introduction content.
- Monthly coverage statistics.
- Separate total-covered and newly-covered indicators.
- Monthly trend charts for both indicators.
- Draft, published, and archived statistics.
- Activity reports with images.
- Draft, published, and archived activity reports.
- Filtering activity reports by month and year.
- Historical statistical change tracking.
- A link from the Cooperative page to Smart Charity for in-kind contribution offers.
- Permission-based staff management.

## 10. Out of Scope

The following are not part of this module's initial scope:

- Recording beneficiary family needs.
- Managing beneficiary family records.
- Managing in-kind contribution offers directly.
- A separate offer submission workflow.
- Public report categories.
- Public access to draft or archived content.

In-kind contribution offers are handled by the Smart Charity module.

## 11. Open Technical Decisions

The following details can be finalized during technical design:

- Database structure for monthly statistics and change history.
- API endpoints for public and staff operations.
- Image storage and upload restrictions.
- Exact chart presentation and user interface.
- Detailed permission configuration for multiple staff members.