from django.conf import settings
from django.db import models

from apps.charity_ecosystem.constants import RequestStatus
from apps.charity_ecosystem.models.organization import Organization
from common.models import TimeStampedUUIDModel


class OrganizationCorrectionRequest(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.PROTECT,
        related_name="correction_requests",
    )
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="organization_correction_requests",
    )
    status = models.CharField(
        max_length=30,
        choices=RequestStatus.choices,
        default=RequestStatus.PENDING_REVIEW,
        db_index=True,
    )
    proposed_data = models.JSONField()
    base_organization_version = models.PositiveIntegerField(default=1)
    schema_version = models.PositiveSmallIntegerField(default=1)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reviewed_correction_requests",
        null=True,
        blank=True,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    decision_note = models.TextField(blank=True, default="")

    class Meta:
        db_table = "ce_correction_request"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["organization"],
                condition=models.Q(
                    status__in=[
                        RequestStatus.PENDING_REVIEW,
                        RequestStatus.AWAITING_INFORMATION,
                    ]
                ),
                name="unique_pending_correction_per_org",
            )
        ]

    def __str__(self) -> str:
        return f"Correction for {self.organization_id} ({self.status})"
