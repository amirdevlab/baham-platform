from django.db import models
from django.utils import timezone

from common.models import TimeStampedUUIDModel


class PhoneVerification(TimeStampedUUIDModel):
    class Purpose(models.TextChoices):
        REGISTRATION = "registration", "Registration"
        PASSWORD_RESET = "password_reset", "Password Reset"

    phone_number = models.CharField(max_length=20, db_index=True)
    code_hash = models.CharField(max_length=128)
    purpose = models.CharField(
        max_length=30,
        choices=Purpose.choices,
        db_index=True,
    )
    expires_at = models.DateTimeField(db_index=True)
    attempt_count = models.PositiveIntegerField(default=0)
    consumed_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "accounts_phone_verifications"
        ordering = ("-created_at",)
        indexes = [
            models.Index(fields=["phone_number", "purpose", "consumed_at", "expires_at"]),
        ]

    @property
    def is_expired(self) -> bool:
        return timezone.now() >= self.expires_at

    @property
    def is_consumed(self) -> bool:
        return self.consumed_at is not None

    def __str__(self) -> str:
        return f"PhoneVerification({self.phone_number}, {self.purpose})"
