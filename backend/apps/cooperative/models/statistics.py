from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class PublicationStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    PUBLISHED = "published", "Published"
    ARCHIVED = "archived", "Archived"


class MonthlyStatistic(TimeStampedUUIDModel):
    year = models.PositiveSmallIntegerField()
    month = models.PositiveSmallIntegerField()
    total_covered_people = models.PositiveIntegerField(default=0)
    newly_covered_people = models.PositiveIntegerField(default=0)
    status = models.CharField(
        max_length=20,
        choices=PublicationStatus.choices,
        default=PublicationStatus.DRAFT,
        db_index=True,
    )
    version = models.PositiveIntegerField(default=1)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_monthly_statistics",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="updated_monthly_statistics",
    )
    published_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "cooperative_monthly_statistic"
        ordering = ["year", "month"]
        constraints = [
            models.UniqueConstraint(
                fields=["year", "month"],
                name="unique_coop_monthly_stat_year_month",
            ),
            models.CheckConstraint(
                condition=models.Q(month__gte=1) & models.Q(month__lte=12),
                name="coop_monthly_stat_month_range",
            ),
            models.CheckConstraint(
                condition=models.Q(total_covered_people__gte=0),
                name="coop_monthly_stat_total_non_negative",
            ),
            models.CheckConstraint(
                condition=models.Q(newly_covered_people__gte=0),
                name="coop_monthly_stat_new_non_negative",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.year}-{self.month:02d} ({self.status}, v{self.version})"


class MonthlyStatisticRevision(TimeStampedUUIDModel):
    statistic = models.ForeignKey(
        MonthlyStatistic,
        on_delete=models.CASCADE,
        related_name="revisions",
    )
    previous_values = models.JSONField()
    new_values = models.JSONField()
    previous_status = models.CharField(max_length=20, choices=PublicationStatus.choices)
    new_status = models.CharField(max_length=20, choices=PublicationStatus.choices)
    version = models.PositiveIntegerField()
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="monthly_statistic_revisions",
    )
    change_reason = models.TextField(blank=True, default="")

    class Meta:
        db_table = "cooperative_monthly_statistic_revision"
        ordering = ["-version", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["statistic", "version"],
                name="unique_coop_stat_revision_version",
            )
        ]

    def __str__(self) -> str:
        return f"{self.statistic.year}-{self.statistic.month:02d} Revision v{self.version}"
