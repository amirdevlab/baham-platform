import uuid
from django.conf import settings
from django.db import models


class Donation(models.Model):
    class Source(models.TextChoices):
        ONLINE = "online", "Online"
        OFF_PLATFORM = "off_platform", "Off-platform"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        FAILED = "failed", "Failed"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    donor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="donations",
        null=True,
        blank=True,
    )
    source = models.CharField(max_length=20, choices=Source.choices, default=Source.ONLINE)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
    amount_rial = models.BigIntegerField()
    allocated_amount_rial = models.BigIntegerField(default=0)
    is_anonymous = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    paid_at = models.DateTimeField(null=True, blank=True, db_index=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="recorded_donations",
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "donations_donation"
        ordering = ["paid_at", "created_at"]
        constraints = [
            models.CheckConstraint(condition=models.Q(amount_rial__gt=0), name="donation_amount_positive"),
            models.CheckConstraint(
                condition=models.Q(allocated_amount_rial__gte=0),
                name="donation_allocated_non_negative",
            ),
            models.CheckConstraint(
                condition=models.Q(allocated_amount_rial__lte=models.F("amount_rial")),
                name="donation_allocated_lte_amount",
            ),
        ]

    @property
    def remaining_amount_rial(self) -> int:
        return self.amount_rial - self.allocated_amount_rial

    def __str__(self) -> str:
        return f"Donation {self.id} ({self.amount_rial} IRR - {self.status})"
