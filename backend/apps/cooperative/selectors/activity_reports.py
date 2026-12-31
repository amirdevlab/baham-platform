from django.db.models import QuerySet

from apps.cooperative.models import ActivityReport, PublicationStatus


def get_public_activity_reports(
    *,
    year: int | None = None,
    month: int | None = None,
) -> QuerySet[ActivityReport]:
    qs = (
        ActivityReport.objects.filter(status=PublicationStatus.PUBLISHED)
        .prefetch_related("images")
        .order_by("-activity_date", "-created_at")
    )
    if year is not None:
        qs = qs.filter(activity_date__year=year)
    if month is not None:
        qs = qs.filter(activity_date__month=month)
    return qs


def get_public_activity_report_detail(*, report_id) -> ActivityReport:
    return (
        ActivityReport.objects.filter(status=PublicationStatus.PUBLISHED)
        .prefetch_related("images")
        .get(id=report_id)
    )


def get_staff_activity_reports(*, status: str | None = None) -> QuerySet[ActivityReport]:
    qs = (
        ActivityReport.objects.select_related("created_by", "updated_by")
        .prefetch_related("images")
        .order_by("-activity_date", "-created_at")
    )
    if status:
        qs = qs.filter(status=status)
    return qs


def get_activity_report_detail(*, report_id) -> ActivityReport:
    return (
        ActivityReport.objects.select_related("created_by", "updated_by")
        .prefetch_related("images")
        .get(id=report_id)
    )
