from django.conf import settings
from django.db import models

from apps.reports.constants import ContentStatus, ReportType, Visibility
from apps.reports.models.category import ContentCategory
from common.models import TimeStampedUUIDModel


class Report(TimeStampedUUIDModel):
    report_type = models.CharField(
        max_length=20,
        choices=ReportType.choices,
        db_index=True,
    )
    title = models.CharField(max_length=255)
    category = models.ForeignKey(
        ContentCategory,
        on_delete=models.SET_NULL,
        related_name="reports",
        null=True,
        blank=True,
    )
    visibility = models.CharField(
        max_length=20,
        choices=Visibility.choices,
        default=Visibility.PUBLIC,
        db_index=True,
    )
    status = models.CharField(
        max_length=20,
        choices=ContentStatus.choices,
        default=ContentStatus.PUBLISHED,
        db_index=True,
    )
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_reports",
    )
    current_version = models.ForeignKey(
        "reports.ReportVersion",
        on_delete=models.SET_NULL,
        related_name="+",
        null=True,
        blank=True,
    )
    published_at = models.DateTimeField()
    deleted_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "reports_report"
        ordering = ["-published_at", "-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.report_type})"


class ReportVersion(TimeStampedUUIDModel):
    report = models.ForeignKey(
        Report,
        on_delete=models.CASCADE,
        related_name="versions",
    )
    version_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    data = models.JSONField(default=dict)
    description = models.TextField(blank=True, default="")
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="created_report_versions",
    )

    class Meta:
        db_table = "reports_report_version"
        ordering = ["-version_number", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["report", "version_number"],
                name="unique_reports_version_number",
            )
        ]

    def __str__(self) -> str:
        return f"{self.title} v{self.version_number}"
