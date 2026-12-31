import uuid
from django.db import models
from .donation import Donation


class PaymentTransaction(models.Model):
    class Status(models.TextChoices):
        INITIATED = "initiated", "Initiated"
        SUCCEEDED = "succeeded", "Succeeded"
        FAILED = "failed", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    donation = models.ForeignKey(
        Donation,
        on_delete=models.PROTECT,
        related_name="payment_transactions",
    )
    gateway = models.CharField(max_length=50)
    authority = models.CharField(max_length=128, unique=True)
    reference_id = models.CharField(max_length=128, blank=True, db_index=True)
    amount_rial = models.BigIntegerField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.INITIATED)
    raw_response = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    verified_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "donations_payment_transaction"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(condition=models.Q(amount_rial__gt=0), name="payment_tx_amount_positive"),
        ]

    def __str__(self) -> str:
        return f"PaymentTransaction {self.authority} ({self.status})"
