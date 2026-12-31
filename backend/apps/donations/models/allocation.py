import uuid
from django.db import models
from .donation import Donation
from .expense import Expense


class Allocation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    donation = models.ForeignKey(
        Donation,
        on_delete=models.PROTECT,
        related_name="allocations",
    )
    expense = models.ForeignKey(
        Expense,
        on_delete=models.PROTECT,
        related_name="allocations",
    )
    amount_rial = models.BigIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "donations_allocation"
        ordering = ["created_at"]
        constraints = [
            models.CheckConstraint(condition=models.Q(amount_rial__gt=0), name="allocation_amount_positive"),
        ]

    def __str__(self) -> str:
        return f"Allocation {self.amount_rial} IRR ({self.donation_id} -> {self.expense_id})"


class AllocationControl(models.Model):
    """Singleton lock/control row to serialize FIFO allocation runs."""

    key = models.CharField(max_length=32, primary_key=True, default="fifo_lock")
    last_run_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "donations_allocation_control"

    def __str__(self) -> str:
        return f"AllocationControl({self.key})"
