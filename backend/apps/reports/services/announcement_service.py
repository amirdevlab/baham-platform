from django.db import transaction
from django.utils import timezone

from apps.reports.constants import (
    AudienceContentType,
    CategoryContentType,
    ContentStatus,
    Visibility,
)
from apps.reports.exceptions import ContentDeleted, InvalidCategoryAssignment
from apps.reports.models import (
    Announcement,
    AnnouncementRead,
    ContentCategory,
    ReportsAuditEvent,
)
from apps.reports.services.audience_service import set_content_audiences


def _validate_category(category_id, expected_type: str) -> ContentCategory | None:
    if not category_id:
        return None
    category = ContentCategory.objects.get(id=category_id)
    if category.content_type != expected_type:
        raise InvalidCategoryAssignment(
            f"Category type must be {expected_type}, got {category.content_type}."
        )
    return category


@transaction.atomic
def create_announcement(
    *,
    created_by,
    title: str,
    content: str,
    visibility: str = Visibility.PUBLIC,
    category_id=None,
    audience_rules: list[dict] | None = None,
) -> Announcement:
    category = _validate_category(category_id, CategoryContentType.ANNOUNCEMENT)
    now = timezone.now()

    announcement = Announcement.objects.create(
        title=title,
        content=content,
        category=category,
        visibility=visibility,
        status=ContentStatus.PUBLISHED,
        created_by=created_by,
        published_at=now,
    )

    if visibility == Visibility.RESTRICTED and audience_rules:
        set_content_audiences(
            content_type=AudienceContentType.ANNOUNCEMENT,
            content_id=announcement.id,
            rules=audience_rules,
        )

    ReportsAuditEvent.objects.create(
        actor=created_by,
        content_type="Announcement",
        content_id=announcement.id,
        action="announcement.created",
        metadata={"visibility": visibility, "title": title},
    )
    return announcement


@transaction.atomic
def update_announcement(
    *,
    announcement_id,
    actor,
    title: str | None = None,
    content: str | None = None,
    visibility: str | None = None,
    category_id=None,
) -> Announcement:
    announcement = Announcement.objects.select_for_update().get(id=announcement_id)
    if announcement.deleted_at is not None:
        raise ContentDeleted("Announcement has been deleted.")

    if title is not None:
        announcement.title = title
    if content is not None:
        announcement.content = content
    if visibility is not None:
        announcement.visibility = visibility
    if category_id is not None:
        announcement.category = _validate_category(category_id, CategoryContentType.ANNOUNCEMENT)
    announcement.save()

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="Announcement",
        content_id=announcement.id,
        action="announcement.updated",
        metadata={},
    )
    return announcement


@transaction.atomic
def delete_announcement(*, announcement_id, actor) -> Announcement:
    announcement = Announcement.objects.select_for_update().get(id=announcement_id)
    if announcement.deleted_at is not None:
        raise ContentDeleted("Announcement is already deleted.")

    announcement.status = ContentStatus.DELETED
    announcement.deleted_at = timezone.now()
    announcement.save(update_fields=["status", "deleted_at", "updated_at"])

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="Announcement",
        content_id=announcement.id,
        action="announcement.deleted",
        metadata={},
    )
    return announcement


@transaction.atomic
def mark_announcement_read(*, announcement_id, user) -> AnnouncementRead:
    read_obj, _ = AnnouncementRead.objects.get_or_create(
        announcement_id=announcement_id,
        user=user,
        defaults={"read_at": timezone.now()},
    )
    return read_obj
