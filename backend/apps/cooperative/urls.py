from django.urls import path

from apps.cooperative.views import (
    PublicActivityReportDetailView,
    PublicActivityReportListView,
    PublicIntroductionView,
    PublicStatisticsView,
    StaffActivityReportArchiveView,
    StaffActivityReportDetailView,
    StaffActivityReportImageDeleteView,
    StaffActivityReportImageUploadView,
    StaffActivityReportListCreateView,
    StaffActivityReportPublishView,
    StaffIntroductionView,
    StaffStatisticArchiveView,
    StaffStatisticDetailView,
    StaffStatisticHistoryView,
    StaffStatisticPublishView,
    StaffStatisticsListCreateView,
)

app_name = "cooperative"

urlpatterns = [
    # Public endpoints
    path("introduction/", PublicIntroductionView.as_view(), name="public-introduction"),
    path("statistics/", PublicStatisticsView.as_view(), name="public-statistics"),
    path(
        "activity-reports/",
        PublicActivityReportListView.as_view(),
        name="public-activity-reports",
    ),
    path(
        "activity-reports/<uuid:report_id>/",
        PublicActivityReportDetailView.as_view(),
        name="public-activity-report-detail",
    ),
    # Staff endpoints - Introduction
    path(
        "staff/introduction/",
        StaffIntroductionView.as_view(),
        name="staff-introduction",
    ),
    # Staff endpoints - Statistics
    path(
        "staff/statistics/",
        StaffStatisticsListCreateView.as_view(),
        name="staff-statistics-list",
    ),
    path(
        "staff/statistics/<uuid:statistic_id>/",
        StaffStatisticDetailView.as_view(),
        name="staff-statistics-detail",
    ),
    path(
        "staff/statistics/<uuid:statistic_id>/publish/",
        StaffStatisticPublishView.as_view(),
        name="staff-statistics-publish",
    ),
    path(
        "staff/statistics/<uuid:statistic_id>/archive/",
        StaffStatisticArchiveView.as_view(),
        name="staff-statistics-archive",
    ),
    path(
        "staff/statistics/<uuid:statistic_id>/history/",
        StaffStatisticHistoryView.as_view(),
        name="staff-statistics-history",
    ),
    # Staff endpoints - Activity Reports
    path(
        "staff/activity-reports/",
        StaffActivityReportListCreateView.as_view(),
        name="staff-activity-reports-list",
    ),
    path(
        "staff/activity-reports/<uuid:report_id>/",
        StaffActivityReportDetailView.as_view(),
        name="staff-activity-reports-detail",
    ),
    path(
        "staff/activity-reports/<uuid:report_id>/publish/",
        StaffActivityReportPublishView.as_view(),
        name="staff-activity-reports-publish",
    ),
    path(
        "staff/activity-reports/<uuid:report_id>/archive/",
        StaffActivityReportArchiveView.as_view(),
        name="staff-activity-reports-archive",
    ),
    path(
        "staff/activity-reports/<uuid:report_id>/images/",
        StaffActivityReportImageUploadView.as_view(),
        name="staff-activity-report-images-upload",
    ),
    path(
        "staff/activity-reports/<uuid:report_id>/images/<uuid:image_id>/",
        StaffActivityReportImageDeleteView.as_view(),
        name="staff-activity-report-images-delete",
    ),
]
