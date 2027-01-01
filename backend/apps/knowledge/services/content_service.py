from django.db import transaction
from django.db.models import Max
from django.utils import timezone

from apps.knowledge.constants import ContentStatus, ContentType, VersionReviewStatus
from apps.knowledge.exceptions import (
    ContentDeleted,
    InactiveTagSelected,
    UnauthorizedContentAccess,
    UnauthorizedContentSubmission,
)
from apps.knowledge.models import (
    KnowledgeAuditEvent,
    KnowledgeContent,
    KnowledgeContentVersion,
    KnowledgeTag,
)


def _validate_active_tags(tag_ids: list) -> list[KnowledgeTag]:
    if not tag_ids:
        return []
    unique_ids = set(tag_ids)
    tags = list(KnowledgeTag.objects.filter(id__in=unique_ids, is_active=True))
    if len(tags) != len(unique_ids):
        raise InactiveTagSelected("One or more selected tags are invalid or inactive.")
    return tags


@transaction.atomic
def create_content(
    *,
    author,
    content_type: str,
    title: str,
    body: str,
    summary: str = "",
    tag_ids: list | None = None,
    featured_image=None,
    show_author_publicly: bool = False,
) -> KnowledgeContent:
    if content_type == ContentType.ARTICLE and not (author.is_staff or author.is_superuser):
        raise UnauthorizedContentSubmission(
            "Only authorized article authors can submit articles."
        )

    tags = _validate_active_tags(tag_ids or [])

    content = KnowledgeContent.objects.create(
        content_type=content_type,
        author=author,
        status=ContentStatus.PENDING_REVIEW,
        show_author_publicly=show_author_publicly,
    )
    version = KnowledgeContentVersion.objects.create(
        content=content,
        version_number=1,
        title=title,
        summary=summary,
        body=body,
        featured_image=featured_image,
        review_status=VersionReviewStatus.PENDING,
    )
    if tags:
        version.tags.set(tags)

    content.pending_version = version
    content.save(update_fields=["pending_version", "updated_at"])

    KnowledgeAuditEvent.objects.create(
        actor=author,
        content=content,
        version=version,
        action="content.created",
        metadata={"content_type": content_type, "version_number": 1},
    )
    return content


@transaction.atomic
def edit_content(
    *,
    content_id,
    author,
    title: str,
    body: str,
    summary: str = "",
    tag_ids: list | None = None,
    featured_image=None,
    show_author_publicly: bool | None = None,
) -> KnowledgeContent:
    content = KnowledgeContent.objects.select_for_update().get(id=content_id)
    if content.deleted_at is not None:
        raise ContentDeleted("Cannot edit deleted content.")
    if content.author_id != author.id:
        raise UnauthorizedContentAccess("You can only edit your own content.")

    tags = _validate_active_tags(tag_ids or [])

    max_ver = (
        content.versions.aggregate(max_v=Max("version_number"))["max_v"] or 0
    )
    new_version = KnowledgeContentVersion.objects.create(
        content=content,
        version_number=max_ver + 1,
        title=title,
        summary=summary,
        body=body,
        featured_image=featured_image,
        review_status=VersionReviewStatus.PENDING,
    )
    if tags:
        new_version.tags.set(tags)

    content.pending_version = new_version
    if show_author_publicly is not None:
        content.show_author_publicly = show_author_publicly

    if content.published_version_id is not None:
        content.status = ContentStatus.PENDING_UPDATE_REVIEW
    else:
        content.status = ContentStatus.PENDING_REVIEW

    content.save(update_fields=["pending_version", "status", "show_author_publicly", "updated_at"])

    KnowledgeAuditEvent.objects.create(
        actor=author,
        content=content,
        version=new_version,
        action="content.version_submitted",
        metadata={"version_number": new_version.version_number, "status": content.status},
    )
    return content


@transaction.atomic
def delete_content(*, content_id, author) -> KnowledgeContent:
    content = KnowledgeContent.objects.select_for_update().get(id=content_id)
    if content.deleted_at is not None:
        raise ContentDeleted("Content is already deleted.")
    if content.author_id != author.id:
        raise UnauthorizedContentAccess("You can only delete your own content.")

    content.deleted_at = timezone.now()
    content.pending_version = None
    content.save(update_fields=["deleted_at", "pending_version", "updated_at"])

    KnowledgeAuditEvent.objects.create(
        actor=author,
        content=content,
        action="content.deleted",
        metadata={"soft_deleted": True},
    )
    return content
