from django.db import models

from apps.charity_ecosystem.constants import GeographicAreaType
from common.models import TimeStampedUUIDModel


class ActivityCategory(TimeStampedUUIDModel):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "ce_activity_category"
        ordering = ["sort_order", "name"]
        verbose_name = "Activity Category"
        verbose_name_plural = "Activity Categories"

    def __str__(self) -> str:
        return self.name


class GeographicArea(TimeStampedUUIDModel):
    name = models.CharField(max_length=150)
    area_type = models.CharField(
        max_length=20,
        choices=GeographicAreaType.choices,
        db_index=True,
    )
    parent = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        related_name="children",
        null=True,
        blank=True,
    )
    is_active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "ce_geographic_area"
        ordering = ["sort_order", "name"]
        verbose_name = "Geographic Area"
        verbose_name_plural = "Geographic Areas"
        constraints = [
            models.UniqueConstraint(
                fields=["name", "area_type", "parent"],
                name="unique_ce_geo_area_name_type_parent",
            )
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.area_type})"
