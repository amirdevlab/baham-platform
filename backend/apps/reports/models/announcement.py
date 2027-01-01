from django.conf import settings
from django.db import models

from apps.reports.constants import ContentStatus, Visibility
from apps.reports.models.category import ContentCategory
from common.models import TimeStampedUUIDModel


class Announcement(TimeStampedUUIDModel):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey(
        ContentCategory,
        on_delete=models.SET_NULL,
        related_name="announcements",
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
        related_name="created_announcements",
    )
    published_at = models.DateTimeField()
    deleted_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "reports_announcement"
        ordering = ["-published_at", "-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.visibility})"


class AnnouncementRead(TimeStampedUUIDModel):
    announcement = models.ForeignKey(
        Announcement,
        on_delete=models.CASCADE,
        related_name="reads",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="read_announcements",
    )
    read_at = models.DateTimeField()

    class Meta:
        db_table = "reports_announcement_read"
        constraints = [
            models.UniqueConstraint(
                fields=["announcement", "user"],
                name="unique_reports_announcement_read_user",
            )
        ]

    def __str__(self) -> str:
        return f"{self.user_id} read {self.announcement_id}"
