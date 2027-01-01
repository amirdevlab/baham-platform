from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class ReportsAuditEvent(TimeStampedUUIDModel):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reports_audit_events",
        null=True,
        blank=True,
    )
    content_type = models.CharField(max_length=50, db_index=True)
    content_id = models.UUIDField(null=True, blank=True, db_index=True)
    action = models.CharField(max_length=100, db_index=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "reports_audit_event"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.action} ({self.content_type}:{self.content_id})"
