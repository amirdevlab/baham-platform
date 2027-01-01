from django.db import IntegrityError, transaction

from apps.knowledge.constants import ContentStatus
from apps.knowledge.exceptions import ContentNotPublished, DuplicateBookmark
from apps.knowledge.models import KnowledgeBookmark, KnowledgeContent


@transaction.atomic
def add_bookmark(*, user, content_id) -> KnowledgeBookmark:
    content = KnowledgeContent.objects.get(id=content_id, deleted_at__isnull=True)
    if content.published_version_id is None or content.status not in (
        ContentStatus.PUBLISHED,
        ContentStatus.PENDING_UPDATE_REVIEW,
    ):
        raise ContentNotPublished("Only published content can be bookmarked.")

    try:
        return KnowledgeBookmark.objects.create(user=user, content=content)
    except IntegrityError as exc:
        raise DuplicateBookmark("Content is already bookmarked.") from exc


@transaction.atomic
def remove_bookmark(*, user, content_id) -> None:
    KnowledgeBookmark.objects.filter(user=user, content_id=content_id).delete()
