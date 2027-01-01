from django.db.models import QuerySet

from apps.reports.constants import AudienceContentType, ContentStatus, Visibility
from apps.reports.integrations import get_automatic_statistic_value
from apps.reports.models import (
    Announcement,
    AutomaticStatisticDefinition,
    ManualStatisticBox,
    Report,
)
from apps.reports.services.audience_service import user_matches_audience


def get_public_announcements() -> QuerySet[Announcement]:
    return Announcement.objects.filter(
        status=ContentStatus.PUBLISHED,
        deleted_at__isnull=True,
        visibility=Visibility.PUBLIC,
    ).select_related("category")


def get_user_announcements(*, user) -> list[Announcement]:
    qs = Announcement.objects.filter(
        status=ContentStatus.PUBLISHED,
        deleted_at__isnull=True,
        visibility=Visibility.RESTRICTED,
    ).select_related("category")
    return [
        ann
        for ann in qs
        if user_matches_audience(
            user=user, content_type=AudienceContentType.ANNOUNCEMENT, content_id=ann.id
        )
    ]


def get_public_reports(*, report_type: str | None = None) -> QuerySet[Report]:
    qs = Report.objects.filter(
        status=ContentStatus.PUBLISHED,
        deleted_at__isnull=True,
        visibility=Visibility.PUBLIC,
        current_version__isnull=False,
    ).select_related("category", "current_version")
    if report_type:
        qs = qs.filter(report_type=report_type)
    return qs


def get_user_reports(*, user) -> list[Report]:
    qs = Report.objects.filter(
        status=ContentStatus.PUBLISHED,
        deleted_at__isnull=True,
        visibility=Visibility.RESTRICTED,
        current_version__isnull=False,
    ).select_related("category", "current_version")
    return [
        rep
        for rep in qs
        if user_matches_audience(
            user=user, content_type=AudienceContentType.REPORT, content_id=rep.id
        )
    ]


def get_public_statistics() -> dict:
    manual = list(ManualStatisticBox.objects.all().order_by("display_order", "created_at"))
    auto_defs = list(
        AutomaticStatisticDefinition.objects.filter(is_visible=True).order_by(
            "display_order", "key"
        )
    )
    return {
        "manual": [
            {
                "id": str(item.id),
                "title": item.title,
                "value": item.value,
                "display_order": item.display_order,
            }
            for item in manual
        ],
        "automatic": [
            {
                "id": str(item.id),
                "key": item.key,
                "title": item.title,
                "source_module": item.source_module,
                "value": get_automatic_statistic_value(item.key),
                "display_order": item.display_order,
            }
            for item in auto_defs
        ],
    }
