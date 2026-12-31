from django.db import transaction

from apps.donations.models import Expense
from common.models import OutboxEvent
from .allocation import run_fifo_allocation


@transaction.atomic
def record_expense(
    *,
    recorded_by,
    title: str,
    amount_rial: int,
    purchased_at,
    description: str = "",
    receipt_url: str = "",
) -> Expense:
    if amount_rial <= 0:
        raise ValueError("Amount must be greater than zero.")

    expense = Expense.objects.create(
        title=title,
        description=description,
        amount_rial=amount_rial,
        purchased_at=purchased_at,
        receipt_url=receipt_url,
        status=Expense.Status.RECORDED,
        recorded_by=recorded_by,
    )

    OutboxEvent.objects.create(
        event_type="donations.expense_recorded",
        source_module="donations",
        aggregate_id=expense.id,
        payload={
            "expense_id": str(expense.id),
            "title": expense.title,
            "amount_rial": expense.amount_rial,
            "purchased_at": expense.purchased_at.isoformat(),
        },
    )

    run_fifo_allocation()
    expense.refresh_from_db()
    return expense
