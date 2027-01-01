from django.db import transaction
from django.utils import timezone

from apps.knowledge.constants import ContentStatus, VersionReviewStatus
from apps.knowledge.exceptions import ContentDeleted, VersionNotPendingReview
from apps.knowledge.models import (
    KnowledgeAuditEvent,
    KnowledgeContent,
    KnowledgeContentVersion,
)


@transaction.atomic
def approve_pending_version(*, content_id, reviewer) -> KnowledgeContent:
    content = KnowledgeContent.objects.select_for_update().get(id=content_id)
    if content.deleted_at is not None:
        raise ContentDeleted("Cannot approve deleted content.")

    if content.pending_version_id is None:
        raise VersionNotPendingReview("There is no pending version to approve.")

    version = KnowledgeContentVersion.objects.select_for_update().get(
        id=content.pending_version_id
    )
    if version.review_status != VersionReviewStatus.PENDING:
        raise VersionNotPendingReview("Pending version is no longer in pending state.")

    now = timezone.now()
    version.review_status = VersionReviewStatus.APPROVED
    version.reviewed_by = reviewer
    version.reviewed_at = now
    version.save(update_fields=["review_status", "reviewed_by", "reviewed_at", "updated_at"])

    content.published_version = version
    content.pending_version = None
    content.status = ContentStatus.PUBLISHED
    content.save(
        update_fields=["published_version", "pending_version", "status", "updated_at"]
    )

    KnowledgeAuditEvent.objects.create(
        actor=reviewer,
        content=content,
        version=version,
        action="content.approved",
        metadata={"version_number": version.version_number},
    )
    return content


@transaction.atomic
def reject_pending_version(*, content_id, reviewer, rejection_reason: str = "") -> KnowledgeContent:
    content = KnowledgeContent.objects.select_for_update().get(id=content_id)
    if content.deleted_at is not None:
        raise ContentDeleted("Cannot reject deleted content.")

    if content.pending_version_id is None:
        raise VersionNotPendingReview("There is no pending version to reject.")

    version = KnowledgeContentVersion.objects.select_for_update().get(
        id=content.pending_version_id
    )
    if version.review_status != VersionReviewStatus.PENDING:
        raise VersionNotPendingReview("Pending version is no longer in pending state.")

    now = timezone.now()
    version.review_status = VersionReviewStatus.REJECTED
    version.reviewed_by = reviewer
    version.reviewed_at = now
    version.rejection_reason = rejection_reason
    version.save(
        update_fields=[
            "review_status",
            "reviewed_by",
            "reviewed_at",
            "rejection_reason",
            "updated_at",
        ]
    )

    content.pending_version = None
    if content.published_version_id is not None:
        content.status = ContentStatus.PUBLISHED
    else:
        content.status = ContentStatus.REJECTED
    content.save(update_fields=["pending_version", "status", "updated_at"])

    KnowledgeAuditEvent.objects.create(
        actor=reviewer,
        content=content,
        version=version,
        action="content.rejected",
        metadata={"version_number": version.version_number, "reason": rejection_reason},
    )
    return content
