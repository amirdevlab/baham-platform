from django.contrib import admin

from apps.cooperative.models import (
    ActivityReport,
    ActivityReportImage,
    CooperativeAuditEvent,
    CooperativeIntroduction,
    CooperativeIntroductionRevision,
    MonthlyStatistic,
    MonthlyStatisticRevision,
)


@admin.register(CooperativeIntroduction)
class CooperativeIntroductionAdmin(admin.ModelAdmin):
    list_display = ("id", "version", "updated_by", "updated_at")
    readonly_fields = ("id", "version", "created_at", "updated_at")


@admin.register(CooperativeIntroductionRevision)
class CooperativeIntroductionRevisionAdmin(admin.ModelAdmin):
    list_display = ("introduction", "version", "changed_by", "created_at")
    readonly_fields = ("id", "introduction", "previous_content", "version", "changed_by", "created_at")


@admin.register(MonthlyStatistic)
class MonthlyStatisticAdmin(admin.ModelAdmin):
    list_display = (
        "year",
        "month",
        "total_covered_people",
        "newly_covered_people",
        "status",
        "version",
        "updated_at",
    )
    list_filter = ("status", "year")
    readonly_fields = ("id", "version", "published_at", "archived_at", "created_at", "updated_at")


@admin.register(MonthlyStatisticRevision)
class MonthlyStatisticRevisionAdmin(admin.ModelAdmin):
    list_display = ("statistic", "version", "previous_status", "new_status", "changed_by", "created_at")
    readonly_fields = (
        "id",
        "statistic",
        "previous_values",
        "new_values",
        "previous_status",
        "new_status",
        "version",
        "changed_by",
        "change_reason",
        "created_at",
    )


@admin.register(ActivityReport)
class ActivityReportAdmin(admin.ModelAdmin):
    list_display = ("title", "activity_date", "status", "version", "updated_at")
    list_filter = ("status",)
    search_fields = ("title", "description")
    readonly_fields = ("id", "version", "published_at", "archived_at", "created_at", "updated_at")


@admin.register(ActivityReportImage)
class ActivityReportImageAdmin(admin.ModelAdmin):
    list_display = ("report", "display_order", "alt_text", "uploaded_by", "created_at")


@admin.register(CooperativeAuditEvent)
class CooperativeAuditEventAdmin(admin.ModelAdmin):
    list_display = ("action", "object_type", "object_id", "actor", "created_at")
    list_filter = ("action", "object_type")
    readonly_fields = ("id", "actor", "action", "object_type", "object_id", "metadata", "created_at")
