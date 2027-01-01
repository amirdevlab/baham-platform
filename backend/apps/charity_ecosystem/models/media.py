from django.conf import settings
from django.db import models

from apps.charity_ecosystem.constants import OrganizationMediaType
from apps.charity_ecosystem.models.correction import OrganizationCorrectionRequest
from apps.charity_ecosystem.models.organization import Organization
from apps.charity_ecosystem.models.registration import OrganizationRegistrationRequest
from apps.charity_ecosystem.models.representative import RepresentativeChangeRequest
from common.models import TimeStampedUUIDModel


class OrganizationMedia(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="media",
    )
    file = models.FileField(upload_to="charity_ecosystem/organizations/%Y/%m/")
    media_type = models.CharField(
        max_length=20,
        choices=OrganizationMediaType.choices,
        default=OrganizationMediaType.IMAGE,
    )
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "ce_organization_media"
        ordering = ["sort_order", "created_at"]

    def __str__(self) -> str:
        return f"{self.media_type} for {self.organization_id}"


class RequestAttachment(TimeStampedUUIDModel):
    registration_request = models.ForeignKey(
        OrganizationRegistrationRequest,
        on_delete=models.CASCADE,
        related_name="attachments",
        null=True,
        blank=True,
    )
    correction_request = models.ForeignKey(
        OrganizationCorrectionRequest,
        on_delete=models.CASCADE,
        related_name="attachments",
        null=True,
        blank=True,
    )
    representative_change_request = models.ForeignKey(
        RepresentativeChangeRequest,
        on_delete=models.CASCADE,
        related_name="attachments",
        null=True,
        blank=True,
    )
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_uploaded_attachments",
    )
    file = models.FileField(upload_to="charity_ecosystem/private_attachments/%Y/%m/")
    original_filename = models.CharField(max_length=255)
    content_type = models.CharField(max_length=120, blank=True, default="")
    file_size = models.PositiveBigIntegerField(default=0)

    class Meta:
        db_table = "ce_request_attachment"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(
                        registration_request__isnull=False,
                        correction_request__isnull=True,
                        representative_change_request__isnull=True,
                    )
                    | models.Q(
                        registration_request__isnull=True,
                        correction_request__isnull=False,
                        representative_change_request__isnull=True,
                    )
                    | models.Q(
                        registration_request__isnull=True,
                        correction_request__isnull=True,
                        representative_change_request__isnull=False,
                    )
                ),
                name="ce_attachment_exactly_one_request",
            )
        ]

    def __str__(self) -> str:
        return self.original_filename
