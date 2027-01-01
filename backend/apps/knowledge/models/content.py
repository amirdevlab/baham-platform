from django.conf import settings
from django.db import models

from apps.knowledge.constants import ContentStatus, ContentType
from common.models import TimeStampedUUIDModel


class KnowledgeContent(TimeStampedUUIDModel):
    content_type = models.CharField(
        max_length=20,
        choices=ContentType.choices,
        db_index=True,
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="knowledge_contents",
    )
    status = models.CharField(
        max_length=30,
        choices=ContentStatus.choices,
        default=ContentStatus.PENDING_REVIEW,
        db_index=True,
    )
    published_version = models.ForeignKey(
        "knowledge.KnowledgeContentVersion",
        on_delete=models.SET_NULL,
        related_name="+",
        null=True,
        blank=True,
    )
    pending_version = models.ForeignKey(
        "knowledge.KnowledgeContentVersion",
        on_delete=models.SET_NULL,
        related_name="+",
        null=True,
        blank=True,
    )
    show_author_publicly = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "knowledge_content"
        ordering = ["-created_at"]
        verbose_name = "Knowledge Content"
        verbose_name_plural = "Knowledge Contents"

    def __str__(self) -> str:
        return f"{self.content_type} ({self.status}) by {self.author_id}"
