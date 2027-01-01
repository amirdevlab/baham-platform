from django.conf import settings
from django.db import models

from apps.knowledge.constants import VersionReviewStatus
from apps.knowledge.models.content import KnowledgeContent
from apps.knowledge.models.tag import KnowledgeTag
from common.models import TimeStampedUUIDModel


class KnowledgeContentVersion(TimeStampedUUIDModel):
    content = models.ForeignKey(
        KnowledgeContent,
        on_delete=models.CASCADE,
        related_name="versions",
    )
    version_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    summary = models.TextField(blank=True, default="")
    body = models.TextField()
    featured_image = models.FileField(
        upload_to="knowledge/featured/%Y/%m/",
        null=True,
        blank=True,
    )
    tags = models.ManyToManyField(
        KnowledgeTag,
        related_name="content_versions",
        blank=True,
    )
    review_status = models.CharField(
        max_length=20,
        choices=VersionReviewStatus.choices,
        default=VersionReviewStatus.PENDING,
        db_index=True,
    )
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reviewed_knowledge_versions",
        null=True,
        blank=True,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.TextField(blank=True, default="")

    class Meta:
        db_table = "knowledge_content_version"
        ordering = ["-version_number", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["content", "version_number"],
                name="unique_knowledge_content_version_number",
            )
        ]

    def __str__(self) -> str:
        return f"{self.title} (v{self.version_number} - {self.review_status})"
