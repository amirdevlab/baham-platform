from django.db.models import QuerySet

from apps.knowledge.constants import ContentStatus
from apps.knowledge.models import KnowledgeBookmark, KnowledgeContent


def get_public_content_list(
    *,
    content_type: str | None = None,
    tag_slug: str | None = None,
    search: str | None = None,
) -> QuerySet[KnowledgeContent]:
    qs = (
        KnowledgeContent.objects.filter(
            deleted_at__isnull=True,
            published_version__isnull=False,
            status__in=[ContentStatus.PUBLISHED, ContentStatus.PENDING_UPDATE_REVIEW],
        )
        .select_related("published_version", "author")
        .prefetch_related("published_version__tags")
        .order_by("-published_version__reviewed_at", "-created_at")
    )
    if content_type:
        qs = qs.filter(content_type=content_type)
    if tag_slug:
        qs = qs.filter(published_version__tags__slug=tag_slug)
    if search:
        qs = qs.filter(published_version__title__icontains=search)
    return qs.distinct()


def get_author_content_list(*, author) -> QuerySet[KnowledgeContent]:
    return (
        KnowledgeContent.objects.filter(author=author, deleted_at__isnull=True)
        .select_related("published_version", "pending_version")
        .order_by("-updated_at")
    )


def get_staff_review_queue() -> QuerySet[KnowledgeContent]:
    return (
        KnowledgeContent.objects.filter(
            deleted_at__isnull=True,
            pending_version__isnull=False,
            status__in=[ContentStatus.PENDING_REVIEW, ContentStatus.PENDING_UPDATE_REVIEW],
        )
        .select_related("pending_version", "published_version", "author")
        .prefetch_related("pending_version__tags")
        .order_by("updated_at")
    )


def get_user_bookmarks(*, user) -> QuerySet[KnowledgeBookmark]:
    return (
        KnowledgeBookmark.objects.filter(
            user=user,
            content__deleted_at__isnull=True,
            content__published_version__isnull=False,
        )
        .select_related("content", "content__published_version")
        .order_by("-created_at")
    )
