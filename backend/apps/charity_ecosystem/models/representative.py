from django.conf import settings
from django.db import models

from apps.charity_ecosystem.constants import RepresentativeChangeStatus
from apps.charity_ecosystem.models.organization import Organization
from common.models import TimeStampedUUIDModel


class OrganizationRepresentativeAssignment(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.PROTECT,
        related_name="representative_assignments",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="organization_assignments",
    )
    started_at = models.DateTimeField()
    ended_at = models.DateTimeField(null=True, blank=True)
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="assigned_organization_representatives",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "ce_representative_assignment"
        ordering = ["-started_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["organization"],
                condition=models.Q(ended_at__isnull=True),
                name="unique_active_organization_representative",
            ),
            models.UniqueConstraint(
                fields=["user"],
                condition=models.Q(ended_at__isnull=True),
                name="unique_active_organization_for_user",
            ),
        ]

    def __str__(self) -> str:
        state = "active" if self.ended_at is None else "ended"
        return f"{self.user_id} -> {self.organization_id} ({state})"


class RepresentativeChangeRequest(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.PROTECT,
        related_name="representative_change_requests",
    )
    current_assignment = models.ForeignKey(
        OrganizationRepresentativeAssignment,
        on_delete=models.PROTECT,
        related_name="change_requests",
    )
    proposed_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="proposed_representative_changes",
    )
    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="submitted_representative_changes",
    )
    status = models.CharField(
        max_length=30,
        choices=RepresentativeChangeStatus.choices,
        default=RepresentativeChangeStatus.PENDING_REVIEW,
        db_index=True,
    )
    decision_note = models.TextField(blank=True, default="")
    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reviewed_representative_changes",
        null=True,
        blank=True,
    )
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "ce_representative_change_request"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["organization"],
                condition=models.Q(status=RepresentativeChangeStatus.PENDING_REVIEW),
                name="unique_pending_rep_change_per_org",
            )
        ]

    def __str__(self) -> str:
        return f"RepChange for {self.organization_id} ({self.status})"
