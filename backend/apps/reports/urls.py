from django.urls import path

from apps.reports.views import (
    AnnouncementMarkReadView,
    MyAnnouncementsView,
    MyReportsView,
    PublicAnnouncementDetailView,
    PublicAnnouncementListView,
    PublicReportDetailView,
    PublicReportListView,
    PublicStatisticsView,
    StaffAnnouncementDetailView,
    StaffAnnouncementListCreateView,
    StaffAutomaticStatisticListView,
    StaffAutomaticStatisticUpdateView,
    StaffCategoryListCreateView,
    StaffManualStatisticDetailView,
    StaffManualStatisticListCreateView,
    StaffReportDetailView,
    StaffReportListCreateView,
    StaffReportVersionsView,
)

app_name = "reports"

urlpatterns = [
    # Public
    path("announcements/", PublicAnnouncementListView.as_view(), name="public-announcements"),
    path(
        "announcements/<uuid:announcement_id>/",
        PublicAnnouncementDetailView.as_view(),
        name="public-announcement-detail",
    ),
    path("", PublicReportListView.as_view(), name="public-reports"),
    path("<uuid:report_id>/", PublicReportDetailView.as_view(), name="public-report-detail"),
    path("statistics/", PublicStatisticsView.as_view(), name="public-statistics"),
    # User dashboard
    path("my-announcements/", MyAnnouncementsView.as_view(), name="my-announcements"),
    path(
        "announcements/<uuid:announcement_id>/read/",
        AnnouncementMarkReadView.as_view(),
        name="announcement-mark-read",
    ),
    path("my-reports/", MyReportsView.as_view(), name="my-reports"),
    # Staff announcements
    path(
        "staff/announcements/",
        StaffAnnouncementListCreateView.as_view(),
        name="staff-announcements",
    ),
    path(
        "staff/announcements/<uuid:announcement_id>/",
        StaffAnnouncementDetailView.as_view(),
        name="staff-announcement-detail",
    ),
    # Staff reports
    path("staff/", StaffReportListCreateView.as_view(), name="staff-reports"),
    path(
        "staff/<uuid:report_id>/",
        StaffReportDetailView.as_view(),
        name="staff-report-detail",
    ),
    path(
        "staff/<uuid:report_id>/versions/",
        StaffReportVersionsView.as_view(),
        name="staff-report-versions",
    ),
    # Staff categories
    path("staff/categories/", StaffCategoryListCreateView.as_view(), name="staff-categories"),
    # Staff statistics
    path(
        "staff/statistics/manual/",
        StaffManualStatisticListCreateView.as_view(),
        name="staff-manual-stats",
    ),
    path(
        "staff/statistics/manual/<uuid:statistic_id>/",
        StaffManualStatisticDetailView.as_view(),
        name="staff-manual-stat-detail",
    ),
    path(
        "staff/statistics/automatic/",
        StaffAutomaticStatisticListView.as_view(),
        name="staff-auto-stats",
    ),
    path(
        "staff/statistics/automatic/<uuid:statistic_id>/",
        StaffAutomaticStatisticUpdateView.as_view(),
        name="staff-auto-stat-update",
    ),
]
