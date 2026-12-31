from django.contrib import admin

from .models import Allocation, AllocationControl, Donation, Expense, PaymentTransaction


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("id", "donor", "source", "status", "amount_rial", "allocated_amount_rial", "paid_at")
    list_filter = ("source", "status", "is_anonymous")
    search_fields = ("id", "donor__phone_number")
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(PaymentTransaction)
class PaymentTransactionAdmin(admin.ModelAdmin):
    list_display = ("authority", "donation", "gateway", "amount_rial", "status", "verified_at")
    list_filter = ("gateway", "status")
    search_fields = ("authority", "reference_id")


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "amount_rial", "allocated_amount_rial", "purchased_at")
    list_filter = ("status",)
    search_fields = ("title",)
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(Allocation)
class AllocationAdmin(admin.ModelAdmin):
    list_display = ("id", "donation", "expense", "amount_rial", "created_at")
    readonly_fields = ("id", "created_at")


@admin.register(AllocationControl)
class AllocationControlAdmin(admin.ModelAdmin):
    list_display = ("key", "last_run_at", "updated_at")
