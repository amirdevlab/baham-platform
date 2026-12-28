# Donations Module — Requirements Analysis

## Document Status

- **Status:** Project Owner Reviewed — Requirements Baseline
- **Module:** Donations
- **Document Type:** Business Requirements
- **Implementation Status:** Not Started
- **Architecture:** Modular Monolith

---

## 1. Introduction and Purpose

The Donations module manages the complete lifecycle of financial donations made to BaHam, from payment confirmation to the allocation of donated funds to charitable expenses.

Its primary objectives are:

- Recording and tracking successful financial donations.
- Maintaining an independent record for every successful payment.
- Automatically allocating eligible donations to recorded expenses using a chronological First-In, First-Out (FIFO) rule.
- Providing donors with transparent, payment-specific information about how their contributions are consumed.
- Maintaining accurate, traceable financial records.
- Providing aggregated financial information to the Reports and Transparency module.

Successful donations are received into a central organizational account. The system maintains a logical record of each donation and determines how recorded expenses are attributed to individual donation payments.

The allocation performed by the system is an accounting and transparency mechanism. It does not mean that each donor's money is physically held in a separate account or transferred independently to a specific beneficiary.

The Donations module is the single owner of:

- Financial donation records.
- Payment confirmation records.
- Expense records.
- Donation-to-expense allocations.
- Donation consumption calculations.
- Donor-specific consumption details.
- Donation-related completion events.

Donation tracking is part of this module and is not a separate business module.

## 2. Module Actors

### 2.1 Donor

A donor is a registered platform user who makes one or more financial donations.

The donor can:

- Make a financial donation through the external payment gateway.
- View each successful payment separately in their personal dashboard.
- View the amount consumed from each payment.
- View the remaining amount and consumption percentage.
- View the expense portions attributed to their individual payments.
- Receive a notification when an individual payment is fully consumed for the first time.

A donor must not be able to access another donor's payment or allocation information.

### 2.2 BaHam Staff Member

An authorized staff member manages expense records and related financial operations.

The staff member can:

- Record a charitable expense.
- View expense records and their allocation details.
- Correct an expense when necessary.
- Void an incorrect or invalid expense while preserving its history.
- Record the actual purchase date and time.
- View allocation results and funding-coverage warnings.
- View the history of financial changes.
- Record the funding source or explanation for any amount not covered by eligible donations.

Only staff members with the appropriate Donations management permissions may perform these actions.

Initially, one staff member may handle these operations. The design must support multiple staff members and granular permissions in the future.

### 2.3 External Payment Gateway

Donation payments are processed outside the BaHam website through an external payment gateway.

The Donations module must use a verified payment outcome rather than relying solely on the donor's browser redirection or a client-side success message.

Only confirmed successful payments enter the donation allocation queue.

The module must also recognize payment reversals or confirmed payment cancellations after an initially successful transaction, while preserving the original payment record and its history.

Detailed gateway integration protocols are outside the scope of this business requirements document.

### 2.4 Beneficiary Families

Beneficiary families are recipients of charitable support.

They:

- Do not have platform accounts.
- Do not have direct roles in the Donations module.
- Do not interact directly with the platform through this module.

Their identities and personal information must not be disclosed to donors.

---

## 3. Main Features

### 3.1 Donation Initiation and Payment Records

A registered donor can initiate a financial donation through the BaHam website.

The initial release requires the donor to be authenticated before making a donation.

The donation process includes:

1. The donor selects the desired donation amount.
2. The system creates a payment attempt.
3. The donor is redirected to the external payment gateway.
4. The payment gateway processes the transaction.
5. The system verifies the payment result.
6. If the payment is confirmed successful, the system creates or finalizes the corresponding successful donation record.
7. The successful payment becomes eligible for the donation allocation queue.

Each successful payment must have an independent donation record, even when multiple payments belong to the same donor.

The system must prevent duplicate successful donation records when the payment gateway sends the same successful transaction result more than once.

A unique gateway transaction reference must be used to identify and prevent duplicate payment registration.

#### Payment States

| State | Description |
|---|---|
| Pending | The payment result has not yet been confirmed. |
| Successful | The payment has been verified as successful. |
| Failed | The payment was unsuccessful. |
| Cancelled | The payment attempt was cancelled before successful completion. |
| Reversed | A previously successful payment was subsequently reversed or invalidated. |
| Refunded | A confirmed refund has been recorded, if refund functionality is introduced. |

Only successful payments are eligible for allocation.

A payment that is reversed after initially being successful must no longer be treated as an available source of donation funds. Any affected allocations must be reviewed and recalculated according to the rules in this document.

A complete donor refund workflow is not part of the initial release.

### 3.2 Donation Pool and Financial Balances

All eligible, unrestricted successful donations participate in one shared logical donation pool.

The organization receives donations into its central account. The system maintains individual payment records and uses them to determine how expenses are attributed.

The initial release does not allow donors to reserve or restrict their donations for specific expense categories or individual beneficiaries.

Each donation record must maintain the following information:

- Unique donation/payment identifier.
- Donor account reference.
- Original payment amount.
- Payment confirmation date and time.
- Gateway transaction reference.
- Payment status.
- Allocated amount.
- Remaining allocatable amount.
- Consumption percentage.
- Relevant payment and allocation history.

The following values are calculated for each successful payment:

- **Original Amount:** The amount of the confirmed successful payment.
- **Consumed Amount:** The total amount allocated from that payment to valid expenses.
- **Remaining Amount:** The original amount minus the consumed amount.
- **Consumption Percentage:** The proportion of the original amount that has been allocated.

The system must not allow the remaining allocatable balance of a donation to become negative.

The financial records must remain traceable. Displayed balances and percentages are calculated from the underlying payment and allocation records; they must not be treated as independent financial records.

### 3.3 Expense Reporting

An authorized staff member records each charitable purchase or expense.

The expense form contains the following business information:

| Field | Requirement | Description |
|---|---|---|
| Title | Required | A short title describing the expense. |
| Amount | Required | The total amount of the purchase or expense. |
| Donor-visible Description | Required | An explanation of the expense suitable for display to donors. |
| Internal Staff Note | Optional | Private information intended only for authorized staff. |
| Purchase Date | Required | The actual date on which the purchase or expense occurred. |
| Purchase Time | Required | The actual time at which the purchase or expense occurred. |
| Supporting Image or Document | Optional | A supporting image or document, if provided. |

The system must separately record:

- The actual purchase date and time.
- The date and time when the expense report was entered into the platform.
- The staff member who created the report.

The actual purchase date and time determine the expense's chronological position for allocation.

The report-entry timestamp must not replace the actual purchase timestamp.

The donor-visible description must not contain beneficiary identities, personal information, or other confidential details.

The internal staff note must never be displayed to donors.

### 3.4 Automatic Expense Allocation

The system automatically allocates eligible donations to recorded expenses using the First-In, First-Out (FIFO) method.

FIFO means that older eligible donations are consumed before newer eligible donations.

Allocation rules:

- Every successful payment is an independent allocation entry.
- The queue is shared across all donors.
- The oldest eligible donation with a remaining balance is consumed first.
- If an expense exceeds the remaining amount of one donation, the remaining expense amount is allocated to subsequent eligible donations.
- One expense may be allocated across multiple donation payments.
- One donation may contribute to multiple expenses.
- Staff members cannot manually choose which donor's payment funds an expense.
- Donor-selected expense categories or purposes do not affect allocation priority in the initial release.

For each allocation, the system must preserve:

- The related expense.
- The related donation payment.
- The amount allocated.
- The allocation history and relevant timestamps.

A donor can see only the amount attributed to their own individual payment.

The donor must not see the total expense amount or the portions attributed to other donors.

### 3.5 Expense Funding Coverage

The system must distinguish between the existence of an expense and the amount of that expense covered by eligible donations.

A real expense may already have occurred even when the eligible donation pool does not contain enough funds to cover it.

Therefore, the system must not reject or erase an actual expense merely because eligible donation funds are insufficient.

Each expense has a donation-funding coverage state:

| State | Description |
|---|---|
| Fully Funded | The entire expense amount is covered by eligible donations. |
| Partially Funded | Only part of the expense amount is covered by eligible donations. |
| Unfunded | No part of the expense amount is covered by eligible donations. |

These states describe donation-funding coverage. They do not independently indicate whether the real-world expense has been paid or remains unpaid.

When an expense is partially funded or unfunded, the uncovered amount must be identifiable.

The staff member must be able to record the source or explanation of the uncovered amount, such as:

- Other organizational funds.
- Another external funding source.
- A funding source that has not yet been identified.

The system must not silently use donations received after the actual purchase timestamp to cover an earlier expense.

The uncovered amount must remain visible to authorized staff until its funding explanation or source is recorded.

### 3.6 Donation Progress Tracking

For every successful payment, the system calculates and displays:

- Original payment amount.
- Allocated amount.
- Remaining amount.
- Consumption percentage.
- Individual expense portions attributed to that payment.

Each payment has independent progress.

Multiple payments made by the same donor must not be combined into one tracking record.

The progress state is derived from the calculated allocation:

- Not Yet Consumed.
- Partially Consumed.
- Fully Consumed.

A payment is considered fully consumed when its remaining allocatable amount reaches zero and its consumption reaches 100%.

### 3.7 Completion Notifications

When an individual successful payment reaches 100% consumption for the first time, the donor becomes eligible to receive a completion notification.

Notification channels:

- In-site notification.
- Notification visible in the user's account dashboard.
- SMS notification, subject to the platform's notification settings and the donor's applicable preferences.

The completion notification must be sent only once per payment.

If a later correction or recalculation causes the consumption percentage to fall below 100%, and a subsequent calculation returns it to 100%, the system must not send another completion notification for that payment.

The first-ever transition to 100% consumption is the relevant business event, regardless of whether it results from a newly recorded expense or a valid recalculation.

Other expense edits and recalculations must not independently generate notifications.

The system must retain the record of whether a completion notification has already been issued.

---

## 4. User Workflow

1. The donor logs in to the BaHam platform.
2. The donor selects a donation amount.
3. The system creates a payment attempt.
4. The donor completes the payment through the external gateway.
5. The system verifies the payment result.
6. If successful, the payment is recorded as an independent donation.
7. The successful payment enters the shared FIFO allocation queue.
8. The donor can view the payment as a separate item in the personal dashboard.
9. As eligible expenses are recorded, the system allocates donation amounts automatically.
10. The donor can view the consumption percentage, consumed amount, remaining amount, and their own expense portions.
11. When the payment reaches 100% consumption for the first time, the completion notification process is triggered.

---

## 5. Staff Workflow

### 5.1 Recording an Expense

1. The staff member opens the Donations management section.
2. The staff member enters the expense title.
3. The staff member enters the total expense amount.
4. The staff member enters the donor-visible description.
5. The staff member optionally enters an internal note.
6. The staff member enters the actual purchase date and time.
7. The staff member optionally attaches a supporting image or document.
8. The system checks the expense timestamp and eligible donation balances.
9. The system records the expense and automatically calculates its allocation.
10. The system displays the donation-funding coverage state.
11. If the expense is partially funded or unfunded, the system identifies the uncovered amount and requires the staff member to record its funding source or explanation.

A newly recorded expense must not be rejected solely because eligible donation balances are insufficient.

The system must preserve the real expense record and clearly identify the uncovered amount.

### 5.2 Correcting an Expense

Authorized staff members can correct an existing expense.

Correctable information includes:

- Title.
- Amount.
- Donor-visible description.
- Internal staff note.
- Actual purchase date and time.
- Supporting attachments, where applicable.

When an expense is corrected:

1. The system preserves the previous values.
2. The staff member's identity and the change timestamp are recorded.
3. The reason for the correction is recorded.
4. The system recalculates affected allocations.
5. The updated donation balances, percentages, and donor-visible expense portions are displayed.
6. The correction remains traceable in the expense history.

Corrections must not erase the previous version of the expense.

### 5.3 Voiding an Expense

Physical deletion of an expense record is not permitted.

If an expense was entered incorrectly, is invalid, or should no longer affect donation allocation, an authorized staff member can void it.

When an expense is voided:

- Its original record is preserved.
- The staff member and timestamp are recorded.
- The reason for voiding is recorded.
- The expense no longer contributes to active donation allocation calculations.
- The system recalculates affected allocations.
- The expense remains available in the staff history for auditing.

A voided expense must not appear as an active consumption item in the donor dashboard.

The system must retain enough history to explain any previously displayed allocation that was later reversed through correction or voiding.

### 5.4 Recording a Late or Backdated Expense

A staff member may discover an expense after later expenses have already been entered.

The system must:

- Place the expense according to its actual purchase date and time.
- Recalculate the allocation of that expense and all affected later expenses.
- Preserve the chronological priority of earlier purchases.
- Identify any later expense that becomes partially funded or unfunded.
- Preserve the historical records of all affected allocations.
- Record the late entry and its effect on the allocation history.

The system must not use donations received after the actual purchase timestamp to cover that expense.

A late or backdated expense must not cause a later real-world expense record to be deleted or silently altered.

### 5.5 Viewing Financial History

Authorized staff members can inspect:

- Original expense records.
- Current expense information.
- Previous expense versions.
- Voided expenses.
- Allocation history.
- Recalculation results.
- Funding-coverage changes.
- Staff members responsible for changes.
- Timestamps and reasons for changes.

---

## 6. Business Rules

### 6.1 Donation Payment Rules

1. Only verified successful payments enter the donation allocation queue.
2. Each successful payment is an independent donation record.
3. Multiple payments by the same donor must remain separate.
4. The payment gateway transaction reference must be unique.
5. Repeated gateway callbacks or verification responses must not create duplicate donation records.
6. Failed, pending, or cancelled payments are excluded from allocation.
7. Reversed successful payments must be handled through a traceable financial correction process.
8. Payment confirmation time and website registration time must be stored separately.
9. The system must use the verified payment timestamp for donation eligibility and chronological ordering.
10. The initial release supports registered donors only.

### 6.2 Donation Queue Rules

1. The queue is shared across all donors.
2. Donations are ordered from oldest to newest according to their verified successful payment timestamps.
3. Each successful payment is an independent queue entry.
4. A donation can fund only an expense that occurs after its successful payment timestamp.
5. Donations received after an expense's actual purchase timestamp are not eligible to fund that expense.
6. Donor-selected purposes or expense categories do not affect FIFO priority in the initial release.
7. The queue must not allow negative donation balances.
8. A payment reversal must trigger a review and recalculation of affected allocations.

### 6.3 Expense Ordering Rules

1. Expenses are ordered by their actual purchase date and time.
2. The report-entry timestamp does not determine expense priority.
3. Actual purchase date and time are required.
4. Two expenses may have the same purchase date and time.
5. The system must not require staff members to enter an inaccurate time merely to avoid duplicate timestamps.
6. When two or more expenses have identical purchase timestamps, the system must use a deterministic secondary ordering rule so allocation results remain consistent.
7. The secondary ordering rule must not modify the actual purchase timestamp.
8. Corrected purchase timestamps must be used in subsequent allocation calculations.

### 6.4 FIFO Allocation Rules

1. Only successful donations received before an expense's actual purchase timestamp are eligible.
2. Eligible donations are consumed in FIFO order.
3. The oldest eligible donation with a remaining balance is consumed first.
4. If one donation does not contain enough remaining balance, the system continues with the next eligible donation.
5. One expense may be split across multiple donation payments.
6. One donation may contribute to multiple expenses.
7. Staff members cannot manually choose individual donor payments for allocation.
8. Donors can see only the allocation amounts attributed to their own payments.
9. Allocation calculations must preserve a traceable relationship between each expense and each donation payment.

### 6.5 Insufficient Eligible Donation Balance

1. The system must identify the total eligible donation balance available at the expense's actual purchase timestamp.
2. If the eligible balance is insufficient, the expense must still be recordable.
3. The system allocates only the amount that can be covered by eligible donations.
4. The remaining uncovered amount must be clearly identified.
5. The uncovered amount must not be covered using donations received after the purchase timestamp.
6. The expense must be marked Partially Funded or Unfunded according to its allocation result.
7. The funding source or explanation for the uncovered amount must be recorded.
8. If an earlier expense is added or corrected and a later expense becomes underfunded, the later expense must reflect the resulting funding conflict.
9. The system must never create a negative donation balance to hide a funding shortage.

### 6.6 Recalculation Rules

Recalculation is required when:

- An expense amount is corrected.
- An expense purchase date or time is corrected.
- An expense is voided.
- A late or backdated expense is recorded.
- A successful donation is reversed or otherwise becomes ineligible.

The system must:

1. Identify the affected chronological position.
2. Recalculate affected expenses in chronological order.
3. Recalculate the corresponding donation allocations.
4. Update donation consumption percentages and remaining amounts.
5. Update expense funding-coverage states.
6. Preserve previous allocation and correction history.
7. Record the recalculation event and its cause.

A recalculation must not silently overwrite the historical record of previous allocations.

### 6.7 Expense History and Audit Rules

1. Physical deletion of expense records is prohibited.
2. Corrections must preserve previous values.
3. Voiding an expense must preserve the original record.
4. Every correction and void operation must record the responsible staff member and timestamp.
5. A reason must be recorded for corrections and voiding.
6. Financial allocation changes must be traceable.
7. Historical records must remain available to authorized staff.
8. Donor-visible information must reflect the current valid allocation state.
9. Historical changes must remain auditable even when current allocation results differ from previously displayed results.

### 6.8 Donation Completion Rules

1. A payment is fully consumed when its consumption reaches 100%.
2. The first-ever transition to 100% consumption triggers the completion notification event.
3. Completion notifications are sent only once per payment.
4. Later corrections may change the displayed consumption percentage.
5. Returning to 100% after a previous completion notification must not generate another notification.
6. Expense corrections and recalculations must not independently generate notifications.
7. The system must preserve the completion event and notification history.

### 6.9 Payment Reversals and Refund Scope

The initial release does not include a complete donor refund workflow.

However, the system must not ignore a confirmed reversal or invalidation of a previously successful payment.

When a successful payment becomes reversed or invalid:

- The original payment record must be preserved.
- The reversal event must be recorded.
- The payment must no longer be treated as an available donation source.
- Affected allocations must be recalculated.
- Any resulting funding conflicts must be visible to authorized staff.
- The system must not silently delete historical payment or allocation records.

Detailed refund requests, approval workflows, and refund processing are outside the initial release scope.

---

## 7. Donation Tracking States

The donor-facing progress state is derived from the current valid allocation of each successful payment.

| State | Condition |
|---|---|
| Not Yet Consumed | No amount from the payment has been allocated. |
| Partially Consumed | Some, but not all, of the payment has been allocated. |
| Fully Consumed | The entire payment has been allocated. |

These are donation consumption states, not payment gateway states.

A successful payment can be Not Yet Consumed, Partially Consumed, or Fully Consumed.

Payment status and consumption progress must remain separate concepts.

---

## 8. Donor Dashboard

The donor dashboard is part of the unified account experience managed by the Accounts module.

For each successful payment, the donor can view a separate tracking item containing:

- Original payment amount.
- Payment date and time.
- Consumed amount.
- Remaining amount.
- Consumption percentage.
- Current consumption state.
- Expense portions attributed to that payment.

Each expense portion displays:

- The amount allocated from the donor's individual payment.
- The donor-visible expense title.
- The donor-visible expense description.
- The actual purchase date.

The dashboard must not display:

- The total amount of a shared expense when it exceeds the donor's own allocated share.
- Amounts allocated from other donors' payments.
- Other donors' identities or donation details.
- Internal staff notes.
- Beneficiary identities or personal information.
- Confidential supporting information.

The donor must be able to see partial progress without waiting for the payment to become fully consumed.

If a correction or void operation changes the current allocation, the donor dashboard must display the updated valid allocation information.

The platform must preserve historical audit information internally even when the current donor-facing view is updated.

---

## 9. Staff Dashboard

Authorized staff members can access the Donations management section through the Staff Dashboard.

The section must provide:

### 9.1 Donation Management

- View successful donation records.
- Search and filter donation records.
- View individual payment details.
- View payment confirmation information.
- View payment status and reversal history.
- View consumed and remaining amounts.
- View related allocation records.

### 9.2 Expense Management

- Record new expenses.
- View all expense records.
- Search and filter expenses.
- Correct expense information.
- Void invalid or incorrect expenses.
- View expense funding-coverage states.
- View uncovered amounts and their funding explanations.
- View supporting attachments, when available.

### 9.3 Allocation Management

- View automatic FIFO allocation results.
- View the donation payments associated with an expense.
- View the expense portions associated with a donation payment.
- View recalculation results.
- Identify partially funded and unfunded expenses.
- Inspect the effect of backdated entries and corrections.

Staff members must not be able to manually override FIFO allocation priority in the initial release.

### 9.4 Audit History

Authorized staff members can inspect:

- Expense creation history.
- Expense correction history.
- Expense void history.
- Payment reversal history.
- Allocation changes.
- Recalculation events.
- Responsible staff members.
- Change timestamps and reasons.

Expense records become effective for allocation after successful registration. A separate approval step by another staff member is not required in the initial release.

---

## 10. Module Boundaries and Interactions

### 10.1 Accounts Module

The Accounts module remains responsible for:

- User identity.
- Registration and authentication.
- Public user roles.
- Account-level access.
- The unified user dashboard.
- Account settings and notifications infrastructure.

The Donations module owns:

- Financial donation records.
- Successful payment tracking.
- Expense records.
- FIFO allocation rules.
- Donation consumption calculations.
- Donor-specific allocation details.
- Donation completion events.

The Accounts dashboard may present donation information, but Accounts must not independently duplicate donation records, expense records, or allocation calculations.

Accounts is responsible for presenting the user's unified account experience. Donations is responsible for the financial business logic and data.

### 10.2 External Payment Gateway

The payment gateway processes payments outside the BaHam website.

The Donations module is responsible for:

- Receiving and verifying payment outcomes.
- Associating successful payments with the correct donor.
- Preventing duplicate payment registration.
- Recording gateway transaction references.
- Maintaining payment status history.
- Handling confirmed reversals as financial events.

Detailed technical integration protocols are outside the scope of this business requirements document.

### 10.3 Reports and Transparency Module

The Donations module is the authoritative source of financial donation and expense-allocation information.

The Reports and Transparency module is responsible for presenting approved aggregated financial information to the public.

Potential aggregated information includes:

- Total confirmed donations.
- Total recorded charitable expenses.
- Total expenses covered by donations.
- Remaining allocatable donation balance.
- Monthly donation trends.
- Monthly expense trends.

The public reporting scope must exclude:

- Donor identities.
- Individual donor payment records.
- Donor-specific allocation details.
- Other private financial information.

Reports and Transparency must obtain financial information from Donations rather than creating duplicate financial records or implementing independent allocation calculations.

### 10.4 Smart Charity Module

Smart Charity manages non-financial contributions such as:

- Professional services.
- Volunteer time.
- Goods and products.
- Equipment and facilities.
- Other non-financial resources.

Donations manages financial contributions only.

The two modules must not duplicate each other's contribution records or workflows.

### 10.5 Cooperative Module

The Cooperative module manages public cooperative information, aggregate statistics, and activity reports.

It does not manage financial donation allocation or beneficiary-family financial needs.

The Donations module remains responsible for financial donation records and their allocation logic.

If a future requirement introduces financial interactions with Cooperative, the relationship must be explicitly defined rather than duplicating financial records across modules.

---

## 11. Privacy, Security, and Financial Integrity

- Donors can access only their own donation payments and allocation details.
- Donors must not be able to view another donor's identity, payment amount, or allocation.
- Donors must not see the total amount of a shared expense if it includes amounts attributed to other donors.
- Beneficiary identities and personal information must not be disclosed to donors.
- Internal staff notes must not be displayed to donors.
- Only authorized staff members may create, correct, or void expense records.
- Staff access must follow the platform's permission model.
- Sensitive financial operations must be traceable.
- Payment gateway transaction references must be protected against duplicate registration.
- Financial amounts must be stored using an exact monetary representation rather than floating-point calculations.
- The initial currency convention is Iranian Rial (IRR). Any display in Toman must be explicitly labeled and converted consistently.
- Donation balances must not become negative.
- Allocation history must be preserved.
- Corrections and voiding must not erase financial history.
- Authentication and account identity are provided by the Accounts module; Donations must not implement a separate user-account system.

---

## 12. Initial Release Scope

The initial release includes:

1. Allowing registered users to initiate financial donations.
2. Processing donations through an external payment gateway.
3. Verifying payment success before recording a successful donation.
4. Preventing duplicate successful payment registration.
5. Maintaining an independent record for each successful payment.
6. Maintaining one shared logical donation pool for unrestricted donations.
7. Recording expense reports with required business information.
8. Separating actual purchase timestamps from report-entry timestamps.
9. Automatically allocating expenses using FIFO.
10. Splitting one expense across multiple donation payments when required.
11. Allowing multiple expenses to consume portions of one donation payment.
12. Supporting partially funded and unfunded expenses.
13. Recording the source or explanation for uncovered expense amounts.
14. Allowing expenses with identical purchase timestamps.
15. Using a deterministic secondary ordering rule for identical timestamps.
16. Correcting expense records while preserving previous values.
17. Voiding expense records without physical deletion.
18. Recalculating affected allocations after corrections, voiding, or late/backdated entries.
19. Handling confirmed payment reversals through traceable financial corrections.
20. Displaying each donor's own consumption percentage, remaining amount, and expense portions.
21. Sending one-time completion notifications when a payment first reaches 100% consumption.
22. Maintaining an auditable history of financial changes.
23. Providing aggregated financial information to Reports and Transparency.

---

## 13. Out of Scope

The following are not part of the initial Donations workflow:

- A separate Donation Tracking module.
- Donor-selected restrictions or earmarking for specific expense categories or beneficiaries.
- Manual allocation of expense amounts to individual donors by staff.
- Public disclosure of individual donor payments or allocations.
- A separate beneficiary account or beneficiary-facing workflow.
- A complete donor refund request and approval workflow.
- Anonymous donations without a registered account.
- Multiple independent donation pools with different allocation rules.
- Advanced accounting-system integration.
- Advanced financial analytics beyond the initial reporting requirements.
- Mandatory multi-staff approval for expense registration or correction.
- Automatic matching of donations to specific beneficiary families.
- Independent financial records inside Accounts, Smart Charity, Cooperative, or Reports and Transparency.

---

## 14. Open Decisions and Future Technical Design

The following details require further review or technical design. They must not be assumed without an explicit decision.

### 14.1 Payment Gateway Details

- Selection of the payment gateway.
- Exact payment verification and callback process.
- Handling gateway timeouts and delayed confirmations.
- Detailed reversal and chargeback handling.
- Whether and when a full refund workflow should be introduced.

### 14.2 Notification Preferences

- Exact notification preference settings.
- SMS provider and delivery-failure handling.
- Whether additional donation-related events should trigger notifications.

### 14.3 Financial Reporting

- Exact public financial indicators.
- Monthly reporting periods and aggregation rules.
- Whether public statistics should include only completed or also partially funded expenses.
- How corrected historical values should appear in public reports.

### 14.4 Allocation Ordering

- Exact timestamp precision and authoritative time zone.
- The deterministic secondary ordering rule for expenses with identical purchase timestamps.
- The operational presentation of funding conflicts after recalculation.

### 14.5 Expense Documentation

- Allowed attachment formats and file-size limits.
- Whether expense attachments may be displayed publicly.
- Whether a separate review process for donor-visible descriptions is necessary.

### 14.6 Financial Record Retention

- Financial record retention periods.
- Legal and accounting requirements for preserving payment and expense records.
- Handling donation records associated with deleted or anonymized user accounts.

### 14.7 Technical Design

The following details belong to later technical documentation:

- Database schema and entity relationships.
- API endpoints and request/response formats.
- Allocation calculation implementation.
- Transaction consistency and concurrency handling.
- Audit-log implementation.
- Integration with the Accounts and Reports and Transparency modules.
- Permission configuration for multiple staff members.

---

**End of Donations Module Requirements Analysis**
