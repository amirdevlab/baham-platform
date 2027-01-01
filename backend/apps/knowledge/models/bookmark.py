from django.conf import settings
from django.db import models

from apps.knowledge.models.content import KnowledgeContent
from common.models import TimeStampedUUIDModel


class KnowledgeBookmark(TimeStampedUUIDModel):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="knowledge_bookmarks",
    )
    content = models.ForeignKey(
        KnowledgeContent,
        on_delete=models.CASCADE,
        related_name="bookmarks",
    )

    class Meta:
        db_table = "knowledge_bookmark"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "content"],
                name="unique_knowledge_bookmark_user_content",
            )
        ]

    def __str__(self) -> str:
        return f"Bookmark {self.user_id} -> {self.content_id}"
