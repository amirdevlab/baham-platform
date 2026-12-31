from django.db.models import Sum

from apps.donations.models import Allocation, Donation, Expense


def get_financial_summary() -> dict:
    total_donations = (
        Donation.objects.filter(status=Donation.Status.PAID).aggregate(total=Sum("amount_rial"))["total"] or 0
    )
    total_expenses = (
        Expense.objects.filter(status=Expense.Status.RECORDED).aggregate(total=Sum("amount_rial"))["total"] or 0
    )
    total_allocated = Allocation.objects.aggregate(total=Sum("amount_rial"))["total"] or 0

    return {
        "total_donations_rial": total_donations,
        "total_expenses_rial": total_expenses,
        "total_allocated_rial": total_allocated,
        "unallocated_donations_rial": max(total_donations - total_allocated, 0),
        "unfunded_expenses_rial": max(total_expenses - total_allocated, 0),
    }


def get_user_donations(user):
    return Donation.objects.filter(donor=user).order_by("-created_at")
