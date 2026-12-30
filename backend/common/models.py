import uuid
from django.db import models


class TimeStampedUUIDModel(models.Model):
    """
    Base abstract model providing UUID primary key and audit timestamps.
    All domain models should inherit from this to keep identifiers consistent.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class OutboxEvent(TimeStampedUUIDModel):
    """
    Centralized Outbox table for reliable domain event publishing.
    Prevents modules from creating parallel outbox tables and workers.
    """

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        PUBLISHED = "published", "Published"
        FAILED = "failed", "Failed"

    event_type = models.CharField(max_length=120, db_index=True)
    source_module = models.CharField(max_length=60, db_index=True)
    aggregate_id = models.UUIDField(null=True, blank=True, db_index=True)
    payload = models.JSONField(default=dict)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    retry_count = models.PositiveSmallIntegerField(default=0)
    last_error = models.TextField(blank=True, default="")
    published_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "common_outbox_events"
        ordering = ("created_at",)
        indexes = [
            models.Index(fields=["status", "created_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.event_type} ({self.status})"
