from django.conf import settings
from django.db import models

from apps.cooperative.models.statistics import PublicationStatus
from common.models import TimeStampedUUIDModel


class ActivityReport(TimeStampedUUIDModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    activity_date = models.DateField(db_index=True)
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
        related_name="created_activity_reports",
    )
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="updated_activity_reports",
    )
    published_at = models.DateTimeField(null=True, blank=True)
    archived_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "cooperative_activity_report"
        ordering = ["-activity_date", "-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.activity_date} - {self.status})"


class ActivityReportImage(TimeStampedUUIDModel):
    report = models.ForeignKey(
        ActivityReport,
        on_delete=models.CASCADE,
        related_name="images",
    )
    file = models.FileField(upload_to="cooperative/activity_reports/%Y/%m/")
    display_order = models.PositiveIntegerField(default=0)
    alt_text = models.CharField(max_length=255, blank=True, default="")
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="uploaded_activity_report_images",
    )

    class Meta:
        db_table = "cooperative_activity_report_image"
        ordering = ["display_order", "created_at"]

    def __str__(self) -> str:
        return f"Image #{self.display_order} for {self.report_id}"
