from datetime import date

from django.db import transaction
from django.utils import timezone

from apps.cooperative.models import (
    ActivityReport,
    ActivityReportImage,
    CooperativeAuditEvent,
    PublicationStatus,
)
from apps.cooperative.services.introduction import StaleVersionError
from apps.cooperative.services.statistics import InvalidStatusTransitionError


@transaction.atomic
def create_activity_report(
    *,
    title: str,
    description: str,
    activity_date: date,
    created_by,
) -> ActivityReport:
    report = ActivityReport.objects.create(
        title=title,
        description=description,
        activity_date=activity_date,
        status=PublicationStatus.DRAFT,
        version=1,
        created_by=created_by,
        updated_by=created_by,
    )

    CooperativeAuditEvent.objects.create(
        actor=created_by,
        action="activity_report.created",
        object_type="ActivityReport",
        object_id=report.id,
        metadata={"title": report.title, "activity_date": str(report.activity_date)},
    )

    return report


@transaction.atomic
def update_activity_report(
    *,
    report_id,
    title: str | None = None,
    description: str | None = None,
    activity_date: date | None = None,
    expected_version: int,
    updated_by,
) -> ActivityReport:
    report = ActivityReport.objects.select_for_update().get(id=report_id)
    if report.version != expected_version:
        raise StaleVersionError(
            f"Stale version: expected {report.version}, got {expected_version}."
        )

    if title is not None:
        report.title = title
    if description is not None:
        report.description = description
    if activity_date is not None:
        report.activity_date = activity_date

    report.version += 1
    report.updated_by = updated_by
    report.save(
        update_fields=["title", "description", "activity_date", "version", "updated_by", "updated_at"]
    )

    CooperativeAuditEvent.objects.create(
        actor=updated_by,
        action="activity_report.updated",
        object_type="ActivityReport",
        object_id=report.id,
        metadata={"new_version": report.version},
    )

    return report


@transaction.atomic
def publish_activity_report(*, report_id, published_by) -> ActivityReport:
    report = ActivityReport.objects.select_for_update().get(id=report_id)
    if report.status != PublicationStatus.DRAFT:
        raise InvalidStatusTransitionError(
            f"Cannot publish activity report from status '{report.status}'."
        )

    report.status = PublicationStatus.PUBLISHED
    report.published_at = timezone.now()
    report.version += 1
    report.updated_by = published_by
    report.save(update_fields=["status", "published_at", "version", "updated_by", "updated_at"])

    CooperativeAuditEvent.objects.create(
        actor=published_by,
        action="activity_report.published",
        object_type="ActivityReport",
        object_id=report.id,
        metadata={"version": report.version},
    )

    return report


@transaction.atomic
def archive_activity_report(*, report_id, archived_by) -> ActivityReport:
    report = ActivityReport.objects.select_for_update().get(id=report_id)
    if report.status != PublicationStatus.PUBLISHED:
        raise InvalidStatusTransitionError(
            f"Cannot archive activity report from status '{report.status}'."
        )

    report.status = PublicationStatus.ARCHIVED
    report.archived_at = timezone.now()
    report.version += 1
    report.updated_by = archived_by
    report.save(update_fields=["status", "archived_at", "version", "updated_by", "updated_at"])

    CooperativeAuditEvent.objects.create(
        actor=archived_by,
        action="activity_report.archived",
        object_type="ActivityReport",
        object_id=report.id,
        metadata={"version": report.version},
    )

    return report


@transaction.atomic
def add_report_image(
    *,
    report_id,
    file,
    uploaded_by,
    display_order: int = 0,
    alt_text: str = "",
) -> ActivityReportImage:
    report = ActivityReport.objects.select_for_update().get(id=report_id)
    image = ActivityReportImage.objects.create(
        report=report,
        file=file,
        display_order=display_order,
        alt_text=alt_text,
        uploaded_by=uploaded_by,
    )

    CooperativeAuditEvent.objects.create(
        actor=uploaded_by,
        action="activity_report.image_added",
        object_type="ActivityReportImage",
        object_id=image.id,
        metadata={"report_id": str(report.id), "display_order": display_order},
    )

    return image


@transaction.atomic
def remove_report_image(*, report_id, image_id, removed_by) -> None:
    image = ActivityReportImage.objects.select_for_update().get(
        id=image_id,
        report_id=report_id,
    )
    image_uuid = image.id
    image.delete()

    CooperativeAuditEvent.objects.create(
        actor=removed_by,
        action="activity_report.image_removed",
        object_type="ActivityReportImage",
        object_id=image_uuid,
        metadata={"report_id": str(report_id)},
    )
