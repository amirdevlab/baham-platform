from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class CooperativeAuditEvent(TimeStampedUUIDModel):
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="cooperative_audit_events",
        null=True,
        blank=True,
    )
    action = models.CharField(max_length=100, db_index=True)
    object_type = models.CharField(max_length=100, db_index=True)
    object_id = models.UUIDField(db_index=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "cooperative_audit_event"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.action} on {self.object_type}:{self.object_id}"
