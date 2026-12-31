from django.db.models import QuerySet

from apps.cooperative.models import (
    MonthlyStatistic,
    MonthlyStatisticRevision,
    PublicationStatus,
)


def get_public_monthly_statistics() -> QuerySet[MonthlyStatistic]:
    return MonthlyStatistic.objects.filter(
        status=PublicationStatus.PUBLISHED
    ).order_by("year", "month")


def get_staff_monthly_statistics(*, status: str | None = None) -> QuerySet[MonthlyStatistic]:
    qs = MonthlyStatistic.objects.select_related("created_by", "updated_by").order_by(
        "-year", "-month"
    )
    if status:
        qs = qs.filter(status=status)
    return qs


def get_monthly_statistic_detail(*, statistic_id) -> MonthlyStatistic:
    return MonthlyStatistic.objects.select_related("created_by", "updated_by").get(
        id=statistic_id
    )


def get_statistics_history(*, statistic_id) -> QuerySet[MonthlyStatisticRevision]:
    return (
        MonthlyStatisticRevision.objects.filter(statistic_id=statistic_id)
        .select_related("changed_by")
        .order_by("-version", "-created_at")
    )
