from django.urls import path

from .views.donations import (
    FinancialSummaryView,
    MyDonationsView,
    StaffExpenseCreateView,
    StaffOffPlatformDonationCreateView,
)

app_name = "donations"

urlpatterns = [
    path("summary/", FinancialSummaryView.as_view(), name="summary"),
    path("me/", MyDonationsView.as_view(), name="my-donations"),
    path("staff/off-platform/", StaffOffPlatformDonationCreateView.as_view(), name="staff-off-platform-create"),
    path("staff/expenses/", StaffExpenseCreateView.as_view(), name="staff-expense-create"),
]
