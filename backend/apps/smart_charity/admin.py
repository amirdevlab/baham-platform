from django.contrib import admin

from apps.smart_charity.models import AssistanceRequest, SmartMatchingRule


@admin.register(AssistanceRequest)
class AssistanceRequestAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "requester",
        "category",
        "urgency",
        "status",
        "requested_amount_rial",
        "fulfilled_amount_rial",
        "priority_score",
        "created_at",
    )
    list_filter = ("status", "category", "urgency")
    search_fields = ("title", "description", "requester__phone_number")
    readonly_fields = ("id", "priority_score", "created_at", "updated_at")


@admin.register(SmartMatchingRule)
class SmartMatchingRuleAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "weight", "is_active", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("code", "name")
