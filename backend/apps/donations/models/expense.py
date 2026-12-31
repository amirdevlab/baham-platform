import uuid
from django.conf import settings
from django.db import models


class Expense(models.Model):
    class Status(models.TextChoices):
        RECORDED = "recorded", "Recorded"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    amount_rial = models.BigIntegerField()
    allocated_amount_rial = models.BigIntegerField(default=0)
    purchased_at = models.DateTimeField(db_index=True)
    receipt_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.RECORDED, db_index=True)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="recorded_expenses",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "donations_expense"
        ordering = ["purchased_at", "created_at"]
        constraints = [
            models.CheckConstraint(condition=models.Q(amount_rial__gt=0), name="expense_amount_positive"),
            models.CheckConstraint(
                condition=models.Q(allocated_amount_rial__gte=0),
                name="expense_allocated_non_negative",
            ),
            models.CheckConstraint(
                condition=models.Q(allocated_amount_rial__lte=models.F("amount_rial")),
                name="expense_allocated_lte_amount",
            ),
        ]

    @property
    def remaining_amount_rial(self) -> int:
        return self.amount_rial - self.allocated_amount_rial

    def __str__(self) -> str:
        return f"Expense {self.title} ({self.amount_rial} IRR)"
