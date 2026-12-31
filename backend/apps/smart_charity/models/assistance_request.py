from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class AssistanceRequest(TimeStampedUUIDModel):
    class Category(models.TextChoices):
        MEDICAL = "medical", "Medical"
        EDUCATION = "education", "Education"
        HOUSING = "housing", "Housing"
        FOOD = "food", "Food"
        EMERGENCY = "emergency", "Emergency"
        OTHER = "other", "Other"

    class Urgency(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"
        CRITICAL = "critical", "Critical"

    class Status(models.TextChoices):
        PENDING = "pending", "Pending Review"
        UNDER_REVIEW = "under_review", "Under Review"
        APPROVED = "approved", "Approved"
        REJECTED = "rejected", "Rejected"
        FULFILLED = "fulfilled", "Fulfilled"

    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="assistance_requests",
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=32, choices=Category.choices, default=Category.OTHER, db_index=True)
    urgency = models.CharField(max_length=20, choices=Urgency.choices, default=Urgency.MEDIUM, db_index=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)

    requested_amount_rial = models.BigIntegerField()
    fulfilled_amount_rial = models.BigIntegerField(default=0)
    priority_score = models.DecimalField(max_digits=6, decimal_places=2, default=0, db_index=True)

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="reviewed_assistance_requests",
        null=True,
        blank=True,
    )
    review_note = models.TextField(blank=True, default="")
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "smart_charity_assistance_request"
        ordering = ["-priority_score", "created_at"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(requested_amount_rial__gt=0),
                name="assistance_req_amount_positive",
            ),
            models.CheckConstraint(
                condition=models.Q(fulfilled_amount_rial__gte=0),
                name="assistance_req_fulfilled_non_negative",
            ),
            models.CheckConstraint(
                condition=models.Q(fulfilled_amount_rial__lte=models.F("requested_amount_rial")),
                name="assistance_req_fulfilled_lte_requested",
            ),
        ]

    @property
    def remaining_amount_rial(self) -> int:
        return self.requested_amount_rial - self.fulfilled_amount_rial

    def __str__(self) -> str:
        return f"{self.title} ({self.status} - score: {self.priority_score})"
