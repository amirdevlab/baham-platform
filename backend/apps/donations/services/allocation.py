from django.db import transaction
from django.db.models import F
from django.utils import timezone

from apps.donations.models import Allocation, AllocationControl, Donation, Expense
from common.models import OutboxEvent


@transaction.atomic
def run_fifo_allocation() -> list[Allocation]:
    """
    Match paid donations with unallocated balance against recorded expenses
    using strict FIFO order (oldest paid_at / purchased_at first).
    """
    control, _ = AllocationControl.objects.select_for_update().get_or_create(key="fifo_lock")

    donations = list(
        Donation.objects.select_for_update()
        .filter(status=Donation.Status.PAID, allocated_amount_rial__lt=F("amount_rial"))
        .order_by("paid_at", "created_at")
    )
    expenses = list(
        Expense.objects.select_for_update()
        .filter(status=Expense.Status.RECORDED, allocated_amount_rial__lt=F("amount_rial"))
        .order_by("purchased_at", "created_at")
    )

    created_allocations: list[Allocation] = []
    d_idx = 0
    e_idx = 0

    while d_idx < len(donations) and e_idx < len(expenses):
        donation = donations[d_idx]
        expense = expenses[e_idx]

        d_rem = donation.amount_rial - donation.allocated_amount_rial
        e_rem = expense.amount_rial - expense.allocated_amount_rial

        if d_rem <= 0:
            d_idx += 1
            continue
        if e_rem <= 0:
            e_idx += 1
            continue

        alloc_amount = min(d_rem, e_rem)

        allocation = Allocation.objects.create(
            donation=donation,
            expense=expense,
            amount_rial=alloc_amount,
        )
        created_allocations.append(allocation)

        donation.allocated_amount_rial += alloc_amount
        expense.allocated_amount_rial += alloc_amount

        donation.save(update_fields=["allocated_amount_rial", "updated_at"])
        expense.save(update_fields=["allocated_amount_rial", "updated_at"])

        OutboxEvent.objects.create(
            event_type="donations.allocation_created",
            source_module="donations",
            aggregate_id=allocation.id,
            payload={
                "allocation_id": str(allocation.id),
                "donation_id": str(donation.id),
                "expense_id": str(expense.id),
                "amount_rial": alloc_amount,
            },
        )

        if donation.allocated_amount_rial >= donation.amount_rial:
            d_idx += 1
        if expense.allocated_amount_rial >= expense.amount_rial:
            e_idx += 1

    control.last_run_at = timezone.now()
    control.save(update_fields=["last_run_at", "updated_at"])

    return created_allocations
