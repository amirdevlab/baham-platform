from django.conf import settings
from django.db import models

from apps.charity_ecosystem.constants import RequestStatus
from apps.charity_ecosystem.models.organization import Organization
from common.models import TimeStampedUUIDModel


class OrganizationRegistrationRequest(TimeStampedUUIDModel):
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="organization_registration_requests",
    )
    status = models.CharField(
        max_length=30,
        choices=RequestStatus.choices,
        default=RequestStatus.PENDING_REVIEW,
        db_index=True,
    )
    submitted_data = models.JSONField()
    schema_version = models.PositiveSmallIntegerField(default=1)
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reviewed_registration_requests",
        null=True,
        blank=True,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)
    decision_note = models.TextField(blank=True, default="")
    approved_organization = models.OneToOneField(
        Organization,
        on_delete=models.PROTECT,
        related_name="registration_request",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "ce_registration_request"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["submitted_by"],
                condition=models.Q(
                    status__in=[
                        RequestStatus.PENDING_REVIEW,
                        RequestStatus.AWAITING_INFORMATION,
                    ]
                ),
                name="unique_pending_registration_per_user",
            )
        ]

    def __str__(self) -> str:
        return f"Registration by {self.submitted_by_id} ({self.status})"
