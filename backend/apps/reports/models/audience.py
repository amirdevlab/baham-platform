from django.db import models

from apps.reports.constants import AudienceContentType, AudienceType
from common.models import TimeStampedUUIDModel


class ReportAudience(TimeStampedUUIDModel):
    content_type = models.CharField(
        max_length=20,
        choices=AudienceContentType.choices,
        db_index=True,
    )
    content_id = models.UUIDField(db_index=True)
    audience_type = models.CharField(
        max_length=30,
        choices=AudienceType.choices,
        db_index=True,
    )
    role_name = models.CharField(max_length=100, blank=True, default="")
    organization_id = models.UUIDField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "reports_audience"
        ordering = ["created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["content_type", "content_id", "audience_type", "role_name", "organization_id"],
                name="unique_reports_audience_rule",
            )
        ]

    def __str__(self) -> str:
        return f"{self.content_type}:{self.content_id} -> {self.audience_type}"
