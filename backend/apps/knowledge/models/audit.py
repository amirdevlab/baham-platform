from django.conf import settings
from django.db import models

from apps.knowledge.models.content import KnowledgeContent
from apps.knowledge.models.version import KnowledgeContentVersion
from common.models import TimeStampedUUIDModel


class KnowledgeAuditEvent(TimeStampedUUIDModel):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="knowledge_audit_events",
        null=True,
        blank=True,
    )
    content = models.ForeignKey(
        KnowledgeContent,
        on_delete=models.SET_NULL,
        related_name="audit_events",
        null=True,
        blank=True,
    )
    version = models.ForeignKey(
        KnowledgeContentVersion,
        on_delete=models.SET_NULL,
        related_name="audit_events",
        null=True,
        blank=True,
    )
    action = models.CharField(max_length=100, db_index=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "knowledge_audit_event"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.action} ({self.content_id})"
