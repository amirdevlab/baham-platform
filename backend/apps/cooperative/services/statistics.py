from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.cooperative.models import (
    CooperativeAuditEvent,
    MonthlyStatistic,
    MonthlyStatisticRevision,
    PublicationStatus,
)
from apps.cooperative.services.introduction import StaleVersionError


class InvalidStatusTransitionError(ValueError):
    """Raised when a publication status transition is not allowed."""


def _stat_snapshot(stat: MonthlyStatistic) -> dict:
    return {
        "year": stat.year,
        "month": stat.month,
        "total_covered_people": stat.total_covered_people,
        "newly_covered_people": stat.newly_covered_people,
    }


@transaction.atomic
def create_monthly_statistic(
    *,
    year: int,
    month: int,
    total_covered_people: int,
    newly_covered_people: int,
    created_by,
) -> MonthlyStatistic:
    if not (1 <= month <= 12):
        raise ValueError("Month must be between 1 and 12.")
    if total_covered_people < 0 or newly_covered_people < 0:
        raise ValueError("Statistical values cannot be negative.")

    try:
        stat = MonthlyStatistic.objects.create(
            year=year,
            month=month,
            total_covered_people=total_covered_people,
            newly_covered_people=newly_covered_people,
            status=PublicationStatus.DRAFT,
            version=1,
            created_by=created_by,
            updated_by=created_by,
        )
    except IntegrityError as exc:
        raise ValueError(f"Monthly statistic for {year}-{month:02d} already exists.") from exc

    CooperativeAuditEvent.objects.create(
        actor=created_by,
        action="statistics.created",
        object_type="MonthlyStatistic",
        object_id=stat.id,
        metadata={"year": year, "month": month, "version": stat.version},
    )

    return stat


@transaction.atomic
def update_monthly_statistic(
    *,
    statistic_id,
    total_covered_people: int | None = None,
    newly_covered_people: int | None = None,
    expected_version: int,
    updated_by,
    change_reason: str = "",
) -> MonthlyStatistic:
    stat = MonthlyStatistic.objects.select_for_update().get(id=statistic_id)

    if stat.version != expected_version:
        raise StaleVersionError(
            f"Stale version: expected {stat.version}, got {expected_version}."
        )

    previous_values = _stat_snapshot(stat)
    previous_status = stat.status

    if total_covered_people is not None:
        if total_covered_people < 0:
            raise ValueError("total_covered_people cannot be negative.")
        stat.total_covered_people = total_covered_people

    if newly_covered_people is not None:
        if newly_covered_people < 0:
            raise ValueError("newly_covered_people cannot be negative.")
        stat.newly_covered_people = newly_covered_people

    stat.version += 1
    stat.updated_by = updated_by
    stat.save(
        update_fields=[
            "total_covered_people",
            "newly_covered_people",
            "version",
            "updated_by",
            "updated_at",
        ]
    )

    new_values = _stat_snapshot(stat)
    MonthlyStatisticRevision.objects.create(
        statistic=stat,
        previous_values=previous_values,
        new_values=new_values,
        previous_status=previous_status,
        new_status=stat.status,
        version=stat.version,
        changed_by=updated_by,
        change_reason=change_reason,
    )

    CooperativeAuditEvent.objects.create(
        actor=updated_by,
        action="statistics.updated",
        object_type="MonthlyStatistic",
        object_id=stat.id,
        metadata={"new_version": stat.version, "change_reason": change_reason},
    )

    return stat


@transaction.atomic
def publish_monthly_statistic(
    *,
    statistic_id,
    published_by,
    change_reason: str = "",
) -> MonthlyStatistic:
    stat = MonthlyStatistic.objects.select_for_update().get(id=statistic_id)
    if stat.status != PublicationStatus.DRAFT:
        raise InvalidStatusTransitionError(
            f"Cannot publish statistic from status '{stat.status}'."
        )

    previous_values = _stat_snapshot(stat)
    previous_status = stat.status

    stat.status = PublicationStatus.PUBLISHED
    stat.published_at = timezone.now()
    stat.version += 1
    stat.updated_by = published_by
    stat.save(update_fields=["status", "published_at", "version", "updated_by", "updated_at"])

    MonthlyStatisticRevision.objects.create(
        statistic=stat,
        previous_values=previous_values,
        new_values=_stat_snapshot(stat),
        previous_status=previous_status,
        new_status=stat.status,
        version=stat.version,
        changed_by=published_by,
        change_reason=change_reason or "Published monthly statistic",
    )

    CooperativeAuditEvent.objects.create(
        actor=published_by,
        action="statistics.published",
        object_type="MonthlyStatistic",
        object_id=stat.id,
        metadata={"year": stat.year, "month": stat.month, "version": stat.version},
    )

    return stat


@transaction.atomic
def archive_monthly_statistic(
    *,
    statistic_id,
    archived_by,
    change_reason: str = "",
) -> MonthlyStatistic:
    stat = MonthlyStatistic.objects.select_for_update().get(id=statistic_id)
    if stat.status != PublicationStatus.PUBLISHED:
        raise InvalidStatusTransitionError(
            f"Cannot archive statistic from status '{stat.status}'."
        )

    previous_values = _stat_snapshot(stat)
    previous_status = stat.status

    stat.status = PublicationStatus.ARCHIVED
    stat.archived_at = timezone.now()
    stat.version += 1
    stat.updated_by = archived_by
    stat.save(update_fields=["status", "archived_at", "version", "updated_by", "updated_at"])

    MonthlyStatisticRevision.objects.create(
        statistic=stat,
        previous_values=previous_values,
        new_values=_stat_snapshot(stat),
        previous_status=previous_status,
        new_status=stat.status,
        version=stat.version,
        changed_by=archived_by,
        change_reason=change_reason or "Archived monthly statistic",
    )

    CooperativeAuditEvent.objects.create(
        actor=archived_by,
        action="statistics.archived",
        object_type="MonthlyStatistic",
        object_id=stat.id,
        metadata={"year": stat.year, "month": stat.month, "version": stat.version},
    )

    return stat
