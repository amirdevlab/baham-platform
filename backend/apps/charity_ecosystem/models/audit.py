from django.conf import settings
from django.db import models

from apps.charity_ecosystem.models.organization import Organization
from common.models import TimeStampedUUIDModel


class OrganizationAuditEvent(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.SET_NULL,
        related_name="audit_events",
        null=True,
        blank=True,
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_audit_events",
        null=True,
        blank=True,
    )
    event_type = models.CharField(max_length=100, db_index=True)
    target_type = models.CharField(max_length=100, db_index=True)
    target_id = models.UUIDField(null=True, blank=True, db_index=True)
    metadata = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "ce_organization_audit_event"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.event_type} ({self.target_type}:{self.target_id})"
