from django.contrib import admin

from .models import OutboxEvent


@admin.register(OutboxEvent)
class OutboxEventAdmin(admin.ModelAdmin):
    list_display = (
        "event_type",
        "source_module",
        "status",
        "retry_count",
        "created_at",
        "published_at",
    )
    list_filter = ("status", "source_module", "created_at")
    search_fields = ("event_type", "source_module", "aggregate_id")
    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
        "published_at",
    )
    ordering = ("-created_at",)
