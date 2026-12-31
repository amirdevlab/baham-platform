from django.db import models

from common.models import TimeStampedUUIDModel


class SmartMatchingRule(TimeStampedUUIDModel):
    code = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, default="")
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    is_active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "smart_charity_matching_rule"
        ordering = ["-weight", "code"]

    def __str__(self) -> str:
        return f"{self.name} (weight={self.weight})"
