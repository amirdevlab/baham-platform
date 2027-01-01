from django.db import models


class OrganizationType(models.TextChoices):
    CHARITY = "CHARITY", "Charitable Institution"
    JIHADI = "JIHADI", "Jihadi Organization"


class OrganizationStatus(models.TextChoices):
    ACTIVE = "ACTIVE", "Active"
    DEACTIVATED = "DEACTIVATED", "Deactivated"
    ARCHIVED = "ARCHIVED", "Archived"


class RequestStatus(models.TextChoices):
    PENDING_REVIEW = "PENDING_REVIEW", "Pending Review"
    AWAITING_INFORMATION = "AWAITING_INFORMATION", "Awaiting Information"
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"


class RepresentativeChangeStatus(models.TextChoices):
    PENDING_REVIEW = "PENDING_REVIEW", "Pending Review"
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"


class GeographicAreaType(models.TextChoices):
    PROVINCE = "PROVINCE", "Province"
    CITY = "CITY", "City"
    DISTRICT = "DISTRICT", "District"
    NEIGHBORHOOD = "NEIGHBORHOOD", "Neighborhood"


class OrganizationMediaType(models.TextChoices):
    LOGO = "LOGO", "Logo"
    IMAGE = "IMAGE", "Image"
