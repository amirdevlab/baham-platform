from django.db import models
from django.utils import timezone

from common.models import TimeStampedUUIDModel
from .user import User


class AccountDeletionRequest(TimeStampedUUIDModel):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        PROCESSING = "processing", "Processing"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="deletion_requests")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CONFIRMED,
        db_index=True,
    )
    requested_at = models.DateTimeField(default=timezone.now)
    processed_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    failure_reason = models.TextField(blank=True, default="")

    class Meta:
        db_table = "accounts_deletion_requests"
        ordering = ("-requested_at",)

    def __str__(self) -> str:
        return f"DeletionRequest({self.user_id}, {self.status})"
