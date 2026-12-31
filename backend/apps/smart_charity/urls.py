from django.urls import path

from apps.smart_charity.views import (
    MyAssistanceRequestsView,
    PublicApprovedRequestsView,
    StaffAssistanceRequestsView,
    StaffReviewAssistanceRequestView,
)

app_name = "smart_charity"

urlpatterns = [
    path("public/", PublicApprovedRequestsView.as_view(), name="public-requests"),
    path("me/", MyAssistanceRequestsView.as_view(), name="my-requests"),
    path("staff/", StaffAssistanceRequestsView.as_view(), name="staff-requests"),
    path(
        "staff/<uuid:request_id>/review/",
        StaffReviewAssistanceRequestView.as_view(),
        name="staff-review-request",
    ),
]
