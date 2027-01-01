from django.db import transaction
from django.db.models import Max
from django.utils import timezone

from apps.reports.constants import (
    AudienceContentType,
    CategoryContentType,
    ContentStatus,
    Visibility,
)
from apps.reports.exceptions import ContentDeleted
from apps.reports.models import Report, ReportsAuditEvent, ReportVersion
from apps.reports.services.announcement_service import _validate_category
from apps.reports.services.audience_service import set_content_audiences


@transaction.atomic
def create_report(
    *,
    created_by,
    report_type: str,
    title: str,
    data: dict,
    description: str = "",
    visibility: str = Visibility.PUBLIC,
    category_id=None,
    audience_rules: list[dict] | None = None,
) -> Report:
    category = _validate_category(category_id, CategoryContentType.REPORT)
    now = timezone.now()

    report = Report.objects.create(
        report_type=report_type,
        title=title,
        category=category,
        visibility=visibility,
        status=ContentStatus.PUBLISHED,
        created_by=created_by,
        published_at=now,
    )
    version = ReportVersion.objects.create(
        report=report,
        version_number=1,
        title=title,
        data=data,
        description=description,
        created_by=created_by,
    )
    report.current_version = version
    report.save(update_fields=["current_version", "updated_at"])

    if visibility == Visibility.RESTRICTED and audience_rules:
        set_content_audiences(
            content_type=AudienceContentType.REPORT,
            content_id=report.id,
            rules=audience_rules,
        )

    ReportsAuditEvent.objects.create(
        actor=created_by,
        content_type="Report",
        content_id=report.id,
        action="report.created",
        metadata={"report_type": report_type, "visibility": visibility, "version_number": 1},
    )
    return report


@transaction.atomic
def update_report(
    *,
    report_id,
    actor,
    title: str,
    data: dict,
    description: str = "",
    visibility: str | None = None,
    category_id=None,
) -> Report:
    report = Report.objects.select_for_update().get(id=report_id)
    if report.deleted_at is not None:
        raise ContentDeleted("Report has been deleted.")

    max_ver = report.versions.aggregate(max_v=Max("version_number"))["max_v"] or 0
    new_version = ReportVersion.objects.create(
        report=report,
        version_number=max_ver + 1,
        title=title,
        data=data,
        description=description,
        created_by=actor,
    )

    report.title = title
    report.current_version = new_version
    if visibility is not None:
        report.visibility = visibility
    if category_id is not None:
        report.category = _validate_category(category_id, CategoryContentType.REPORT)
    report.save()

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="Report",
        content_id=report.id,
        action="report.updated",
        metadata={"version_number": new_version.version_number},
    )
    return report


@transaction.atomic
def delete_report(*, report_id, actor) -> Report:
    report = Report.objects.select_for_update().get(id=report_id)
    if report.deleted_at is not None:
        raise ContentDeleted("Report is already deleted.")

    report.status = ContentStatus.DELETED
    report.deleted_at = timezone.now()
    report.save(update_fields=["status", "deleted_at", "updated_at"])

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="Report",
        content_id=report.id,
        action="report.deleted",
        metadata={},
    )
    return report
