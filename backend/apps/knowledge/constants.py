from django.db import models


class ContentType(models.TextChoices):
    ARTICLE = "ARTICLE", "Article"
    EXPERIENCE = "EXPERIENCE", "Experience"


class ContentStatus(models.TextChoices):
    PENDING_REVIEW = "PENDING_REVIEW", "Pending Review"
    PUBLISHED = "PUBLISHED", "Published"
    REJECTED = "REJECTED", "Rejected"
    PENDING_UPDATE_REVIEW = "PENDING_UPDATE_REVIEW", "Pending Update Review"


class VersionReviewStatus(models.TextChoices):
    PENDING = "PENDING", "Pending"
    APPROVED = "APPROVED", "Approved"
    REJECTED = "REJECTED", "Rejected"
