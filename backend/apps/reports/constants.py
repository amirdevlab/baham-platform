from django.db import models


class CategoryContentType(models.TextChoices):
    ANNOUNCEMENT = "ANNOUNCEMENT", "Announcement"
    REPORT = "REPORT", "Report"


class ReportType(models.TextChoices):
    FINANCIAL = "FINANCIAL", "Financial"
    PERFORMANCE = "PERFORMANCE", "Performance"


class Visibility(models.TextChoices):
    PUBLIC = "PUBLIC", "Public"
    RESTRICTED = "RESTRICTED", "Restricted"


class ContentStatus(models.TextChoices):
    PUBLISHED = "PUBLISHED", "Published"
    DELETED = "DELETED", "Deleted"


class AudienceContentType(models.TextChoices):
    ANNOUNCEMENT = "ANNOUNCEMENT", "Announcement"
    REPORT = "REPORT", "Report"


class AudienceType(models.TextChoices):
    ALL_REGISTERED = "ALL_REGISTERED", "All Registered Users"
    PUBLIC_ROLE = "PUBLIC_ROLE", "Public Role"
    SPECIFIC_ORGANIZATION = "SPECIFIC_ORGANIZATION", "Specific Organization"
    ALL_ORGANIZATIONS = "ALL_ORGANIZATIONS", "All Organizations"
