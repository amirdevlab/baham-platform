from django.conf import settings
from django.db import models

from apps.charity_ecosystem.models.correction import OrganizationCorrectionRequest
from apps.charity_ecosystem.models.organization import Organization
from apps.charity_ecosystem.models.registration import OrganizationRegistrationRequest
from apps.charity_ecosystem.models.representative import RepresentativeChangeRequest
from common.models import TimeStampedUUIDModel


class RegistrationRequestStatusHistory(TimeStampedUUIDModel):
    request = models.ForeignKey(
        OrganizationRegistrationRequest,
        on_delete=models.CASCADE,
        related_name="status_history",
    )
    old_status = models.CharField(max_length=30, blank=True, default="")
    new_status = models.CharField(max_length=30)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_registration_history_actions",
    )
    note = models.TextField(blank=True, default="")

    class Meta:
        db_table = "ce_registration_status_history"
        ordering = ["-created_at"]


class CorrectionRequestStatusHistory(TimeStampedUUIDModel):
    request = models.ForeignKey(
        OrganizationCorrectionRequest,
        on_delete=models.CASCADE,
        related_name="status_history",
    )
    old_status = models.CharField(max_length=30, blank=True, default="")
    new_status = models.CharField(max_length=30)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_correction_history_actions",
    )
    note = models.TextField(blank=True, default="")

    class Meta:
        db_table = "ce_correction_status_history"
        ordering = ["-created_at"]


class RepresentativeChangeStatusHistory(TimeStampedUUIDModel):
    request = models.ForeignKey(
        RepresentativeChangeRequest,
        on_delete=models.CASCADE,
        related_name="status_history",
    )
    old_status = models.CharField(max_length=30, blank=True, default="")
    new_status = models.CharField(max_length=30)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_rep_change_history_actions",
    )
    note = models.TextField(blank=True, default="")

    class Meta:
        db_table = "ce_rep_change_status_history"
        ordering = ["-created_at"]


class OrganizationStatusHistory(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="status_history",
    )
    old_status = models.CharField(max_length=30, blank=True, default="")
    new_status = models.CharField(max_length=30)
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ce_org_status_history_actions",
    )
    reason = models.TextField(blank=True, default="")

    class Meta:
        db_table = "ce_organization_status_history"
        ordering = ["-created_at"]
