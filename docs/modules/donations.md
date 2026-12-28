# Donations Module --- Requirements Analysis

## Document Status

**Status:** Initial Requirements Analysis\
**Module:** Donations\
**Document Type:** Business Requirements\
**Implementation Status:** Not specified in this document

------------------------------------------------------------------------

## 1. Introduction and Purpose

The Donations module manages financial donations made to BaHam and
provides donors with transparent, payment-specific information about how
their contributions are consumed.

All successful donations are deposited into a central organizational
account. When BaHam makes a charitable purchase or incurs an eligible
expense, an authorized staff member records that expense. The system
then allocates the expense across eligible donations according to a
chronological First-In, First-Out (FIFO) rule.

The module must allow each donor to see the portion of each individual
payment that has been used, the remaining balance, and the reasons for
the recorded expenses. A donor must not see the total amount of an
expense or the portions attributed to other donors.

The Donations module is the owner of financial donation records, expense
allocation, donation progress, and donor-specific consumption details.
It is one business module within the platform's Modular Monolith
architecture; donation tracking is part of this module and is not a
separate module.

## 2. Module Actors

### 2.1 Donor

A donor is a registered platform user who makes one or more financial
donations.

The donor can:

-   Make a donation through the external payment gateway.
-   View each successful payment separately in their personal dashboard.
-   View the consumption percentage and remaining amount for each
    payment.
-   View the expense branches attributed to each payment.
-   Receive a completion notification when an individual payment is
    fully consumed for the first time.

### 2.2 BaHam Staff Member

An authorized staff member manages expense reports.

The staff member can:

-   Record an expense using its amount, reason, actual purchase date,
    and actual purchase time.
-   Edit an existing expense report.
-   Delete an existing expense report.
-   Correct the purchase date or time when necessary.
-   View validation warnings when an expense cannot be fully covered by
    eligible donations or when its purchase timestamp conflicts with
    another expense.

The staff member is responsible for recording purchases in chronological
order whenever possible, starting with the earliest purchases. The
system must nevertheless determine allocation order from the actual
purchase date and time, not from the order in which reports were
entered.

### 2.3 External Payment Gateway

Donation payments are processed outside the BaHam website through an
external payment gateway.

The Donations module uses the payment outcome returned by the payment
process. Only confirmed successful payments are included in donation
tracking and the FIFO queue.

### 2.4 Beneficiary Families

Beneficiary families are recipients of charitable support. They do not
have platform accounts or direct roles in this module. Their identities
and personal information must not be disclosed to donors.

## 3. Main Features

### 3.1 Successful Donation Records

-   A donation is included in tracking only after its payment is
    confirmed successful.
-   Pending, failed, or cancelled payments are excluded from the
    allocation queue.
-   Each successful payment is an independent donation record, even when
    multiple payments belong to the same donor.
-   All successful donations participate in one shared allocation queue.
-   Donors do not select or reserve a specific expense category or
    purpose for a donation.
-   The organization receives donations into a central account.
    Allocation in the platform determines how recorded expenses are
    attributed to individual donation records.

### 3.2 Expense Reporting

An authorized staff member records each charitable purchase or expense.

The expense form contains only these business fields:

  -----------------------------------------------------------------------
  Field                               Description
  ----------------------------------- -----------------------------------
  Amount                              Total amount of the purchase or
                                      expense.

  Reason                              Free-text explanation of why the
                                      expense was made.

  Purchase Date                       The actual date on which the
                                      purchase or expense occurred.

  Purchase Time                       The actual time at which the
                                      purchase or expense occurred.
  -----------------------------------------------------------------------

The date and time when the report is entered into the website are
separate system-recording information. They must not determine
allocation order.

The initial expense form does not require an expense category, invoice
image, receipt attachment, or other supporting file.

### 3.3 Automatic Expense Allocation

The system allocates each recorded expense automatically across eligible
successful donations.

-   Allocation follows FIFO based on the successful payment timestamp of
    each individual donation.
-   Each payment is treated as a separate queue entry, including
    multiple payments made by the same donor.
-   The oldest eligible payment is consumed first.
-   If an expense exceeds the remaining amount of one payment, the
    remainder is allocated to the next eligible payment.
-   One expense may therefore create allocation branches for multiple
    donors.
-   A donor sees only the amount attributed to their own payment, not
    the total expense amount or the amounts attributed to other donors.

### 3.4 Donation Progress Tracking

For every successful payment, the system calculates and displays:

-   Original payment amount.
-   Amount consumed.
-   Remaining amount.
-   Consumption percentage.
-   Expense branches attributed to that payment.

Each successful payment has its own independent progress. Payments made
by the same donor must not be combined into one tracking record.

### 3.5 Completion Notifications

When an individual payment reaches 100% consumption for the first time,
the donor receives:

-   An in-site notification.
-   A notification visible in the user's dashboard/panel.
-   An SMS notification.

The completion notification is sent only once per payment. If a later
expense correction causes the percentage to fall below 100% and a
subsequent recalculation returns it to 100%, the system must not send
another completion notification for that payment.

Expense edits, deletions, and recalculations do not independently
trigger notifications to donors.

## 4. User Workflow

1.  The donor initiates a donation on the BaHam website.
2.  The payment is processed through the external payment gateway.
3.  After the payment is confirmed successful, the payment is recorded
    and associated with the donor.
4.  The successful payment enters the shared FIFO queue using its
    successful payment date and time.
5.  The donor can view that payment as a separate item in their personal
    dashboard.
6.  As eligible expenses are recorded and allocated, the payment's
    consumed amount, remaining amount, percentage, and expense branches
    are updated.
7.  When the payment first reaches 100% consumption, the donor receives
    the completion notifications described in Section 3.5.

## 5. Staff Workflow

### 5.1 Recording an Expense

1.  The staff member enters the expense amount.
2.  The staff member enters a free-text reason.
3.  The staff member enters the actual purchase date and time.
4.  The system checks whether the expense can be fully covered by
    successful donations made before the purchase timestamp.
5.  If sufficient eligible donation balance exists and the purchase
    timestamp is valid, the report is recorded and the expense is
    allocated automatically.
6.  If the eligible balance is insufficient, the system displays a
    warning and does not record the expense.
7.  If another expense already has the same purchase date and time, the
    system displays a warning and asks the staff member to enter a
    different purchase time.

### 5.2 Editing an Expense

-   Staff members can edit an existing expense report.
-   The amount, reason, purchase date, and purchase time can be
    corrected.
-   If an expense is edited, the system recalculates allocations from
    the affected expense's chronological position onward.
-   The recalculation updates the affected donation balances,
    percentages, and donor-visible expense branches.
-   If the purchase date or time changes, the expense is placed at its
    new chronological position before recalculation.

### 5.3 Deleting an Expense

-   Staff members can delete an existing expense report.
-   After deletion, the system recalculates allocations from the deleted
    expense's former chronological position onward.
-   The recalculation updates affected donation balances, percentages,
    and donor-visible expense branches.

### 5.4 Recording a Late or Backdated Expense

A staff member may discover and record an expense after later expenses
have already been entered.

-   The system places the newly recorded expense according to its actual
    purchase date and time.
-   The system recalculates the allocations of that expense and all
    later expenses.
-   Earlier purchases always retain priority over later purchases.
-   Staff members are responsible for recording purchases in
    chronological order whenever possible.
-   If a late or corrected earlier purchase creates a funding conflict
    during recalculation, the resulting issue must affect the later
    purchase(s), not displace the earlier purchase's priority.

## 6. Business Rules

### 6.1 Donation Queue Rules

1.  Only successful payments enter the donation queue.
2.  The queue is shared across all donors.
3.  The queue is ordered by the successful payment date and time, from
    oldest to newest.
4.  Every payment is an independent queue entry, even when the same
    person makes multiple payments.
5.  No donor-selected purpose, expense category, or other condition
    changes queue priority.
6.  A donation can only fund a purchase that occurs after that
    donation's successful payment timestamp.
7.  Payments made after a purchase's actual date and time are not
    eligible to fund that purchase.
8.  The payment/report entry time in the website does not replace the
    actual payment timestamp.

### 6.2 Expense Ordering Rules

1.  Expenses are ordered by their actual purchase date and time, from
    earliest to latest.
2.  The date and time when a staff member enters a report do not
    determine expense priority.
3.  Purchase date and purchase time are required.
4.  Two expense reports must not have the same purchase date and time.
5.  If a duplicate purchase timestamp is entered, the system warns the
    staff member and requires a different purchase time.
6.  The staff member can change the purchase date and time when editing
    a report.
7.  The system must use the corrected purchase timestamp when
    recalculating allocations.

### 6.3 FIFO Allocation Rules

1.  For each expense, only successful donations made before the actual
    purchase timestamp are eligible.
2.  Eligible donations are consumed in FIFO order.
3.  The oldest eligible donation with a remaining balance is consumed
    first.
4.  If the remaining balance of a donation is less than the expense
    amount still to be allocated, that donation is fully consumed and
    the remaining expense amount is allocated to the next eligible
    donation.
5.  A single expense can be split across multiple donation records.
6.  A donation can be consumed across multiple expenses.
7.  The donor-visible branch for an expense contains only the amount
    allocated from that donor's individual payment.
8.  The donor must not see the full expense amount or allocations
    attributed to other donors.

### 6.4 Insufficient Eligible Balance

-   When a newly entered expense is greater than the total remaining
    balance of donations that were successfully paid before the purchase
    timestamp, the system displays a warning and does not record the
    expense.
-   Donations paid after the purchase timestamp must not be used to
    cover the shortfall.
-   Earlier purchases have priority over later purchases.
-   If inserting or correcting an earlier purchase causes a funding
    conflict for an already-recorded later purchase, the later purchase
    is the one affected by the conflict.

### 6.5 Recalculation Rules

Recalculation is required when:

-   An expense amount is edited.
-   An expense purchase date or time is edited.
-   An expense report is deleted.
-   A late/backdated expense is entered.

The system recalculates the affected expense and subsequent expenses in
chronological order, then updates all affected donation progress and
donor-visible branches.

### 6.6 Donation Completion Rules

-   A payment is considered fully consumed when its consumption reaches
    100%.
-   Completion notifications are sent only the first time that payment
    reaches 100%.
-   Later corrections may change the displayed percentage and remaining
    amount.
-   A payment that returns to 100% after a correction must not generate
    another completion notification.
-   Corrections and recalculations do not generate donor notifications.

### 6.7 Refunds

The current Donations workflow does not include returning donated money
to donors. A refund workflow is not part of this module's agreed scope.

## 7. Donation Tracking States

The donor-facing progress state is derived from the consumed amount of
each successful payment:

  -----------------------------------------------------------------------
  State                               Condition
  ----------------------------------- -----------------------------------
  Not Yet Consumed                    No amount from the payment has been
                                      allocated.

  Partially Consumed                  Some, but not all, of the payment
                                      has been allocated.

  Fully Consumed                      100% of the payment has been
                                      allocated.
  -----------------------------------------------------------------------

These are progress states for an individual donation payment. They do
not replace the payment gateway's payment result.

## 8. User Dashboard

For each successful payment, the donor can view a separate tracking item
containing:

-   Payment amount.
-   Payment date and time.
-   Consumed amount.
-   Remaining amount.
-   Consumption percentage.
-   The expense branches attributed to that payment.

Each expense branch displays:

-   The amount allocated from the donor's payment.
-   The free-text reason for the expense.
-   The actual purchase date.

The dashboard must not display:

-   The total amount of an expense when it exceeds the donor's own
    allocated share.
-   Amounts allocated from other donors' payments.
-   Other donors' identities or donation details.
-   Personal or identifying information about beneficiary families.

The donor must be able to see partial progress, such as 75% consumption,
without waiting for the payment to become fully consumed.

## 9. Staff Dashboard

Authorized staff members can:

-   Record an expense.
-   View recorded expense reports.
-   Edit an expense report.
-   Delete an expense report.
-   Correct the actual purchase date and time.
-   See warnings for insufficient eligible donation balance.
-   See warnings when a purchase timestamp duplicates another expense
    timestamp.

Expense reports are effective for allocation immediately after
successful registration. A separate approval step by another staff
member is not required.

## 10. Module Boundaries and Interactions

### 10.1 Accounts Module

The Accounts module remains responsible for user identity, registration,
authentication, roles, and account-level access.

The Donations module owns:

-   Financial donation records and successful payment tracking.
-   Expense reports.
-   FIFO allocation rules.
-   Donation consumption calculations.
-   Donor-specific expense branches and progress information.
-   The business event that a payment has reached full consumption.

The donor dashboard may present Donations information within the unified
account experience, but Accounts must not independently duplicate the
financial records or allocation logic.

The existing Accounts documentation also mentions donation history,
donation progress, completed donation reports, and donation-related
notifications. Those references overlap with the Donations
responsibilities described here and should be aligned with the project
owner during documentation review. This document does not modify the
Accounts module's scope.

### 10.2 External Payment Gateway

The payment gateway processes the payment outside the BaHam website.
Donations uses the confirmed payment outcome and successful payment
timestamp for its business rules. Detailed gateway integration and
technical message formats are outside the scope of this requirements
document.

### 10.3 Reports and Transparency

The Project Overview identifies Reports and Transparency as the
public-facing area for platform statistics and financial transparency
information.

The Donations module remains the source of donation and
expense-allocation information. The exact data that may be exposed in
public reports, and the business-level integration between Donations and
Reports, must be agreed with the project owner. Donor-specific
allocation details must remain private.

## 11. Privacy and Security

-   Donors can access only their own donation payments and their own
    allocated expense branches.
-   Donors must not be able to view another donor's identity, payment
    amount, or allocation.
-   Donors must not see the total amount of a shared expense if it
    includes amounts attributed to other donors.
-   Beneficiary identities and personal information must not be
    disclosed to donors.
-   Only authorized staff members may create, edit, or delete expense
    reports.
-   Sensitive staff actions must be traceable in accordance with the
    platform's general audit requirements.
-   Authentication and account identity are provided by the Accounts
    module; Donations must not implement a separate user-account system.

## 12. Initial Release Scope

The initial release includes:

1.  Recording successful donations after external payment confirmation.
2.  Maintaining an independent tracking record for each successful
    payment.
3.  Maintaining one shared FIFO queue ordered by successful payment date
    and time.
4.  Recording expenses with amount, free-text reason, purchase date, and
    purchase time.
5.  Automatically allocating expenses to eligible donations.
6.  Splitting one expense across multiple donation payments when
    required.
7.  Preventing an expense from being recorded when eligible prior
    donations cannot fully cover it.
8.  Preventing duplicate purchase date/time values.
9.  Editing and deleting expense reports.
10. Recalculating affected allocations after expense edits, deletions,
    or late/backdated entries.
11. Displaying each donor's own consumption percentage, remaining
    amount, and expense branches.
12. Sending one-time in-site, dashboard, and SMS notifications when an
    individual payment first reaches 100% consumption.

## 13. Out of Scope

The following are not part of the agreed initial Donations workflow:

-   A separate Donation Tracking module.
-   Donor-selected restrictions or earmarking of donations for specific
    expense categories.
-   Manual allocation of expense amounts to individual donors by staff.
-   Expense categories or predefined reason lists.
-   Invoice images, receipt uploads, or expense attachments.
-   Returning donated money to donors or a refund workflow.
-   Sending a new notification whenever an expense report is edited or
    allocations are recalculated.
-   Sending repeated completion notifications if a payment returns to
    100% after a correction.
-   Exposing the total shared expense amount or other donors'
    allocations in a donor's personal dashboard.
-   Reimplementing user registration, authentication, or account
    management inside Donations.

## 14. Open Decisions

The following items should be resolved during project-owner review or
later technical design. They are not silently assumed by this document.

1.  **Retroactive recalculation conflict handling:** The business
    priority is confirmed: earlier purchases take priority and later
    purchases bear any resulting funding conflict. The exact operational
    treatment of an already-recorded later expense that becomes
    underfunded after recalculation (for example, how it is flagged and
    presented to staff) should be confirmed.
2.  **Accounts documentation alignment:** The Accounts document
    currently lists donation history, progress tracking, completed
    donation reports, and donation-related notifications. The project
    owner should confirm the wording that keeps Accounts responsible for
    account/dashboard access while Donations owns donation records and
    tracking behavior.
3.  **Reports and Transparency integration:** The project owner should
    confirm which aggregated donation or expense information may be used
    in public-facing reports.
4.  **Time standard:** The authoritative time zone and timestamp
    precision for payment and purchase ordering should be finalized
    during technical design.

------------------------------------------------------------------------

**End of Donations Module Requirements Analysis**
