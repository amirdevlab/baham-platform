from django.db import models

from apps.charity_ecosystem.constants import OrganizationStatus, OrganizationType
from apps.charity_ecosystem.models.reference_data import ActivityCategory, GeographicArea
from common.models import TimeStampedUUIDModel


class Organization(TimeStampedUUIDModel):
    name = models.CharField(max_length=255, db_index=True)
    organization_type = models.CharField(
        max_length=20,
        choices=OrganizationType.choices,
        db_index=True,
    )
    description = models.TextField()
    registered_address = models.TextField()
    public_address = models.TextField(blank=True, default="")
    internal_phone = models.CharField(max_length=32)
    public_phone = models.CharField(max_length=32, blank=True, default="")
    status = models.CharField(
        max_length=20,
        choices=OrganizationStatus.choices,
        default=OrganizationStatus.ACTIVE,
        db_index=True,
    )
    version = models.PositiveIntegerField(default=1)
    needs_admin_attention = models.BooleanField(default=False, db_index=True)
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "ce_organization"
        ordering = ["-published_at", "-created_at"]
        verbose_name = "Organization"
        verbose_name_plural = "Organizations"

    def __str__(self) -> str:
        return f"{self.name} ({self.status})"


class OrganizationActivity(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="activities",
    )
    category = models.ForeignKey(
        ActivityCategory,
        on_delete=models.PROTECT,
        related_name="organization_activities",
    )

    class Meta:
        db_table = "ce_organization_activity"
        constraints = [
            models.UniqueConstraint(
                fields=["organization", "category"],
                name="unique_ce_org_activity_category",
            )
        ]

    def __str__(self) -> str:
        return f"{self.organization_id} -> {self.category_id}"


class OrganizationCoverage(TimeStampedUUIDModel):
    organization = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name="coverages",
    )
    geographic_area = models.ForeignKey(
        GeographicArea,
        on_delete=models.PROTECT,
        related_name="organization_coverages",
    )

    class Meta:
        db_table = "ce_organization_coverage"
        constraints = [
            models.UniqueConstraint(
                fields=["organization", "geographic_area"],
                name="unique_ce_org_coverage_area",
            )
        ]

    def __str__(self) -> str:
        return f"{self.organization_id} -> {self.geographic_area_id}"
