# Cross-Module Analysis
## BaHam Charity Platform

**Document Status:** Draft — Cross-Module Requirements Review  
**Document Type:** System-Level Functional Analysis

---

## 1. Purpose

This document defines the responsibilities, boundaries, dependencies, and interactions between the modules of the BaHam platform.

Its primary objectives are to:

- Establish a clear ownership boundary for each type of data.
- Prevent duplicated business logic and conflicting responsibilities.
- Define how modules exchange and use information.
- Identify shared platform capabilities.
- Clarify cross-module workflows and access-control dependencies.

This document does not replace individual module requirements documents. Each module remains responsible for its own detailed functional requirements.

---

## 2. Architectural Context

BaHam follows a **Modular Monolith** architecture.

Each module has its own business responsibilities and internal logic while operating as part of one integrated application.

Modules may use information and services provided by other modules, but they must not independently duplicate another module's primary responsibilities.

The initial platform modules are:

1. Accounts
2. Donations
3. Smart Charity
4. Charity Ecosystem
5. Cooperative
6. Knowledge of Poverty Alleviation
7. Reports and Transparency

---

## 3. Module Ownership and Responsibilities

### 3.1. Accounts

The Accounts module is responsible for:

- User registration and authentication.
- User identity and account information.
- Public role management.
- Account status and lifecycle.
- Unified user dashboard.
- User-level access control.
- Staff permissions and internal administrative access.
- Displaying user-specific information retrieved from other modules.

Other modules must use the identity and access capabilities provided by Accounts rather than creating independent user-account systems.

**Important boundary:**

Accounts may display donation history, donation progress, volunteer participation, and other personal activities. However, the original records and business calculations remain owned by their respective modules.

### 3.2. Donations

The Donations module manages financial donations and their consumption tracking.

Its responsibilities include:

- Financial donation records.
- Successful payment verification and tracking.
- Donation consumption tracking.
- Expense records required for donation allocation.
- FIFO allocation of eligible expenses to donations.
- Donor-specific consumption information.
- Remaining donation balances.
- Donation-related completion events.

Donations is not intended to become a complete accounting or general financial-management system for BaHam.

Only expenses needed for donation consumption tracking are managed within this module.

### 3.3. Smart Charity

The Smart Charity module manages non-financial contributions.

Its responsibilities include:

- Submission of non-financial offers.
- Offer review and status management.
- Communication between offer providers and staff.
- Coordination of collaborations.
- Recording collaboration outcomes.
- User performance information related to non-financial contributions.

Offer providers must have registered user accounts.

A separate Volunteer role is not required to submit an offer. Any registered user can submit an offer, regardless of whether the contribution involves goods, services, time, equipment, or other resources.

### 3.4. Charity Ecosystem

The Charity Ecosystem module manages charitable and Jihadi organizations.

Its responsibilities include:

- Organization records.
- Organization registration and correction requests.
- Organization verification and publication.
- Representative-change requests.
- Organization activity categories.
- Geographic coverage information.
- Organization profile status and history.

The organization entity and its representative's user account are separate records.

The module owns organization information, while Accounts owns user identity and public roles.

### 3.5. Cooperative

The Cooperative module manages public information about the cooperative's activities.

Its responsibilities include:

- Cooperative introduction and information.
- Monthly coverage statistics.
- Cooperative activity reports.
- Publication of cooperative-specific statistics and reports.
- Historical records of cooperative statistics.

The Cooperative module does not manage financial donations or non-financial offer workflows.

Its in-kind contribution entry point redirects users to Smart Charity.

### 3.6. Knowledge of Poverty Alleviation

This module manages educational and practical content related to poverty alleviation.

Its responsibilities include:

- Articles submitted by authors selected by BaHam.
- Practical experiences submitted by registered users.
- Content review and publication.
- Content editing and deletion.
- Content tags.
- Saving and sharing published content.

Accounts provides user identity and authentication. The Knowledge module owns the submitted content and its publication workflow.

### 3.7. Reports and Transparency

This module manages organization-wide public information and transparency.

Its responsibilities include:

- Public and targeted announcements.
- Financial reports.
- Performance reports.
- Public statistical boxes.
- Aggregated platform statistics.
- Report publication and audience access.
- Announcement and report notification configuration.

It retrieves relevant information from other modules instead of duplicating their primary records.

---

## 4. Data Ownership Rules

The following ownership rules apply across the platform.

| Data Type | Owning Module |
|---|---|
| User accounts and identity | Accounts |
| Public user roles | Accounts |
| Staff permissions | Accounts |
| Financial donation records | Donations |
| Successful payment records | Donations |
| Donation consumption and allocation | Donations |
| Expenses used for donation allocation | Donations |
| Non-financial offers | Smart Charity |
| Offer status and collaboration history | Smart Charity |
| Organization profiles | Charity Ecosystem |
| Organization representatives' relationships | Charity Ecosystem |
| Cooperative statistics | Cooperative |
| Cooperative activity reports | Cooperative |
| Articles and practical experiences | Knowledge of Poverty Alleviation |
| Content tags | Knowledge of Poverty Alleviation |
| Announcements | Reports and Transparency |
| Financial and performance reports | Reports and Transparency |
| Public statistical boxes | Reports and Transparency |

Other modules may retrieve or display this information when necessary, but must not independently maintain competing versions of the same primary records.

---

## 5. Module Interactions

### 5.1. Accounts and Other Modules

Accounts provides shared identity and access capabilities to all modules.

Other modules rely on Accounts for:

- Identifying users.
- Authenticating requests.
- Checking account status.
- Checking public roles when relevant.
- Applying staff permissions.

Each module maintains its own domain records and user activities.

For example:

- Donations maintains donation records and provides donor-specific tracking information.
- Smart Charity maintains offers and collaboration history.
- Knowledge of Poverty Alleviation maintains submitted content.

Accounts can display these activities through the unified user dashboard without duplicating their underlying records.

### 5.2. Donations and Reports and Transparency

Donations is the authoritative source for platform-recorded financial donations and donation-consumption information.

Reports and Transparency retrieves aggregated financial information from Donations for public and restricted financial reports.

Potential information includes:

- Total confirmed donations.
- Total expenses covered by donations.
- Remaining allocatable donation balance.
- Monthly donation trends.
- Monthly donation-funded expense trends.

Reports and Transparency must not:

- Create duplicate donation records.
- Independently calculate donation consumption.
- Maintain a separate donation allocation mechanism.
- Manage expense records that belong to donation allocation.

Manual contribution entry in Reports and Transparency is permitted only for off-platform contributions that have not already been recorded in Donations.

Individual donor information and donor-specific allocation details must remain private.

### 5.3. Smart Charity and Accounts

Smart Charity uses Accounts for user identity and authentication.

It associates each offer with its registered provider.

Accounts may display Smart Charity information in the user's dashboard, including:

- Submitted offers.
- Offer statuses.
- Completed collaborations.
- Personal performance information.

Smart Charity remains the source of these records and calculations.

The Volunteer role is not a mandatory prerequisite for submitting an offer.

### 5.4. Smart Charity and Cooperative

The Cooperative module provides an entry point for individuals and factories interested in offering goods and products.

Users are redirected to Smart Charity to submit their offers.

Smart Charity owns the complete offer submission and management workflow.

Cooperative must not create a separate offer database or workflow.

### 5.5. Smart Charity and Reports and Transparency

Smart Charity provides relevant activity information to Reports and Transparency.

Examples include:

- Number of submitted offers.
- Number of approved offers.
- Number of completed collaborations.
- Other predefined non-financial contribution indicators.

Reports and Transparency may use these values in platform-wide performance reports and statistical boxes.

Smart Charity remains the authoritative source of offer and collaboration records.

### 5.6. Charity Ecosystem and Accounts

Accounts manages the user account and Organization Representative role.

Charity Ecosystem manages the organization entity and its relationship with the active representative.

The following rules apply:

- An organization is not the same entity as its representative's account.
- Changing an organization's representative must not create a new organization.
- Deactivating or deleting a representative's account must not automatically delete the organization.
- Organization-specific access must follow the currently active representative relationship.

### 5.7. Charity Ecosystem and Reports and Transparency

Charity Ecosystem provides approved organization information when needed by Reports and Transparency.

Reports and Transparency uses organization information for:

- Selecting report recipients.
- Restricting reports to specific organizations.
- Displaying organization-related information where appropriate.

Organization-specific reports are accessible only to the organization's currently active representative.

When the representative changes, access must be transferred to the new active representative.

### 5.8. Cooperative and Reports and Transparency

Cooperative owns its own statistics and activity reports.

Reports and Transparency must not create duplicate versions of these records.

However, it may retrieve relevant cooperative information for broader organization-wide reporting and platform-wide statistical indicators.

### 5.9. Knowledge of Poverty Alleviation and Accounts

Accounts provides identity, authentication, and user-level access.

Knowledge of Poverty Alleviation uses these capabilities to associate submitted experiences and saved content with registered users.

Article submission authorization is based on selection by BaHam, not on a new public user role.

The Knowledge module remains responsible for content review, publication, and content management.

### 5.10. Knowledge of Poverty Alleviation and Reports and Transparency

Reports and Transparency may publish announcements or general information related to educational activities.

However, it does not manage articles, experiences, content tags, or their review workflow.

Knowledge of Poverty Alleviation remains the authoritative source for its content.

---

## 6. Shared Platform Capabilities

Some capabilities are used by multiple modules and should be treated as shared platform services rather than independently implemented business logic.

### 6.1. Authentication and Authorization

Accounts provides the platform-wide authentication and access-control foundation.

Each module must enforce its own business permissions using the shared identity and permission capabilities.

### 6.2. Staff Permissions

Staff permissions are managed centrally.

Individual modules define the actions that require specific permissions.

Examples include:

- Reviewing donations and donation-related expenses.
- Reviewing Smart Charity offers.
- Managing organization profiles.
- Managing cooperative statistics.
- Reviewing educational content.
- Publishing reports and announcements.

Technical administration remains separate from ordinary operational staff access.

### 6.3. Notification Infrastructure

Notification delivery is a shared platform capability.

The responsibility for defining notification events, recipients, and content belongs to the relevant business module.

Examples:

- Reports and Transparency manages announcement and targeted-report notifications.
- Donations may trigger a notification when a donation payment reaches full consumption.
- Smart Charity does not require a separate offer-status notification system in the initial release.

Accounts provides the user's dashboard notification experience, while actual delivery through in-app, SMS, and email channels uses shared notification infrastructure or integrated services.

A module must not introduce its own independent notification infrastructure when the shared capability can be used.

### 6.4. Audit Logging

Important administrative and business operations must be traceable.

Relevant modules must record the information necessary to identify:

- The responsible user or staff member.
- The affected record.
- The action performed.
- The timestamp.
- Previous and new values when applicable.

Audit requirements must be applied consistently across the platform.

### 6.5. File and Attachment Handling

Modules that support file uploads must follow common platform rules for:

- File validation.
- Allowed file types.
- File-size limits.
- Secure storage.
- Access control.
- File deletion and retention.

Each module remains responsible for the business meaning and access permissions of its own attachments.

---

## 7. Cross-Module Workflows

### 7.1. Financial Donation Tracking

1. A registered user initiates a financial donation.
2. Donations processes the payment through the external payment gateway.
3. Donations records the successful payment.
4. Authorized staff members record eligible expenses in Donations.
5. Donations calculates donation consumption using its allocation rules.
6. The donor views their own donation progress through the unified dashboard provided by Accounts.
7. Reports and Transparency retrieves aggregated financial information when preparing financial reports.

### 7.2. Non-Financial Contribution

1. A registered user opens Smart Charity.
2. The user submits a non-financial offer.
3. Smart Charity associates the offer with the user's account.
4. Authorized staff members review and coordinate the offer.
5. Smart Charity records status changes and collaboration outcomes.
6. The user views the offer history through the unified dashboard.
7. Reports and Transparency may retrieve aggregated activity information.

### 7.3. Organization Registration

1. A registered user activates or adds the Organization Representative role through Accounts.
2. The user submits organization information through Charity Ecosystem.
3. Charity Ecosystem creates an organization registration request.
4. Authorized staff members review the request.
5. After approval, the organization profile becomes publicly available.
6. Accounts continues to manage the representative's user account and role.
7. Charity Ecosystem maintains the organization's profile and representative relationship.

### 7.4. Organization-Specific Report Access

1. Authorized staff members create a report in Reports and Transparency.
2. The report is targeted at a specific organization.
3. Reports and Transparency uses the organization-representative relationship provided by Charity Ecosystem and Accounts.
4. The currently active representative receives access.
5. If the representative changes, the previous representative loses access and the new active representative gains access.

### 7.5. Educational Content Publication

1. An authorized article author or registered user submits content.
2. Knowledge of Poverty Alleviation associates the submission with the appropriate author account.
3. Authorized staff members review the submission.
4. Approved content becomes publicly available.
5. Users can save or share published content.
6. Accounts provides access to each user's saved-content area.

---

## 8. Privacy and Cross-Module Data Access

The following rules apply throughout the platform:

- Beneficiary families do not have platform accounts or direct access.
- Personal and identifying beneficiary information must not be exposed through public reports or donor dashboards.
- Donors can access only their own donation details and allocated consumption information.
- Users can access only their own private records unless another explicit permission applies.
- Organization-specific information must be accessible only to authorized users.
- Public reports must use aggregated and non-identifying information where beneficiary data is involved.
- Each module must enforce backend access control rather than relying only on frontend visibility.
- Data retrieval between modules must respect the source module's privacy and permission rules.

---

## 9. Identified Alignment Requirements

The following points must be reflected consistently in the individual module documents and subsequent technical design:

1. **Donation information:** Accounts displays donor information retrieved from Donations and must not independently maintain donation records or consumption calculations.
2. **Expense ownership:** Donations manages expenses required for donation allocation. Reports and Transparency retrieves the necessary financial information instead of maintaining a competing expense workflow.
3. **Smart Charity eligibility:** Any registered user can submit a non-financial offer. The Volunteer role is not mandatory.
4. **Organization ownership:** Accounts owns user identity and roles; Charity Ecosystem owns organization records and representative relationships.
5. **Cooperative offers:** Cooperative redirects in-kind offer providers to Smart Charity instead of implementing another offer workflow.
6. **Cooperative reporting:** Cooperative-specific statistics and activity reports remain owned and published by Cooperative.
7. **Financial reporting:** Reports and Transparency uses Donations as the source of platform-recorded financial information.
8. **Shared notifications:** Notification delivery is shared infrastructure; business modules determine their own notification events and requirements.

These rules are intended to prevent conflicting responsibilities and duplicated data across the platform.

---

## 10. Scope and Limitations

This document defines functional relationships and responsibilities only.

The following topics belong to later detailed design documents:

- Database schemas and entity relationships.
- API endpoints and communication contracts.
- Internal module service interfaces.
- Transaction management and data consistency.
- Detailed staff permission matrices.
- Notification implementation and provider integration.
- File storage architecture.
- Error handling and inter-module failure recovery.
- Deployment and infrastructure details.

---

## 11. Conclusion

The BaHam platform is composed of independent but interconnected functional modules.

Each module owns its domain data and business rules. Shared platform capabilities such as authentication, authorization, notification delivery, and audit logging support the modules without replacing their responsibilities.

The primary goal of this separation is to maintain a clear, extensible, and consistent system while avoiding duplicated data, conflicting workflows, and unnecessary coupling.

**End of Cross-Module Analysis**