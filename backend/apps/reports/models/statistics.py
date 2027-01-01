from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class ManualStatisticBox(TimeStampedUUIDModel):
    title = models.CharField(max_length=150)
    value = models.BigIntegerField()
    display_order = models.PositiveIntegerField(default=0, db_index=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_manual_statistics",
    )

    class Meta:
        db_table = "reports_manual_statistic_box"
        ordering = ["display_order", "created_at"]

    def __str__(self) -> str:
        return f"{self.title}: {self.value}"


class AutomaticStatisticDefinition(TimeStampedUUIDModel):
    key = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=150)
    source_module = models.CharField(max_length=80)
    is_visible = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0, db_index=True)

    class Meta:
        db_table = "reports_automatic_statistic_definition"
        ordering = ["display_order", "key"]

    def __str__(self) -> str:
        return f"{self.key} ({self.source_module})"
