from django.db import models

from common.models import TimeStampedUUIDModel
from .user import User


class AccountStatusHistory(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="status_history")
    old_status = models.CharField(max_length=20, choices=User.Status.choices)
    new_status = models.CharField(max_length=20, choices=User.Status.choices)
    changed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="performed_status_changes",
    )
    reason = models.TextField(blank=True, default="")

    class Meta:
        db_table = "accounts_status_history"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.user_id}: {self.old_status} -> {self.new_status}"
