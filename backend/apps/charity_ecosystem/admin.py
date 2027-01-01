from django.contrib import admin

from apps.charity_ecosystem.models import (
    ActivityCategory,
    CorrectionRequestStatusHistory,
    GeographicArea,
    Organization,
    OrganizationActivity,
    OrganizationAuditEvent,
    OrganizationCorrectionRequest,
    OrganizationCoverage,
    OrganizationMedia,
    OrganizationRegistrationRequest,
    OrganizationRepresentativeAssignment,
    OrganizationStatusHistory,
    RegistrationRequestStatusHistory,
    RepresentativeChangeRequest,
    RepresentativeChangeStatusHistory,
    RequestAttachment,
)

admin.site.register(ActivityCategory)
admin.site.register(GeographicArea)
admin.site.register(Organization)
admin.site.register(OrganizationActivity)
admin.site.register(OrganizationCoverage)
admin.site.register(OrganizationRepresentativeAssignment)
admin.site.register(OrganizationRegistrationRequest)
admin.site.register(OrganizationCorrectionRequest)
admin.site.register(RepresentativeChangeRequest)
admin.site.register(OrganizationMedia)
admin.site.register(RequestAttachment)
admin.site.register(RegistrationRequestStatusHistory)
admin.site.register(CorrectionRequestStatusHistory)
admin.site.register(RepresentativeChangeStatusHistory)
admin.site.register(OrganizationStatusHistory)
admin.site.register(OrganizationAuditEvent)
