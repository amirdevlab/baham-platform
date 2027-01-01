from django.contrib import admin

from apps.reports.models import (
    Announcement,
    AnnouncementRead,
    AutomaticStatisticDefinition,
    ContentCategory,
    ManualStatisticBox,
    Report,
    ReportAudience,
    ReportsAuditEvent,
    ReportVersion,
)

admin.site.register(ContentCategory)
admin.site.register(Announcement)
admin.site.register(AnnouncementRead)
admin.site.register(Report)
admin.site.register(ReportVersion)
admin.site.register(ReportAudience)
admin.site.register(ManualStatisticBox)
admin.site.register(AutomaticStatisticDefinition)
admin.site.register(ReportsAuditEvent)
