from django.conf import settings
from django.db import models

from common.models import TimeStampedUUIDModel


class CooperativeIntroduction(TimeStampedUUIDModel):
    mission = models.TextField(blank=True, default="")
    goals = models.JSONField(default=list, blank=True)
    activity_areas = models.JSONField(default=list, blank=True)
    version = models.PositiveIntegerField(default=1)
    updated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="updated_cooperative_introductions",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "cooperative_introduction"
        verbose_name = "Cooperative Introduction"
        verbose_name_plural = "Cooperative Introductions"

    def __str__(self) -> str:
        return f"Cooperative Introduction (v{self.version})"


class CooperativeIntroductionRevision(TimeStampedUUIDModel):
    introduction = models.ForeignKey(
        CooperativeIntroduction,
        on_delete=models.CASCADE,
        related_name="revisions",
    )
    previous_content = models.JSONField()
    version = models.PositiveIntegerField()
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="cooperative_introduction_revisions",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "cooperative_introduction_revision"
        ordering = ["-version", "-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["introduction", "version"],
                name="unique_coop_intro_revision_version",
            )
        ]

    def __str__(self) -> str:
        return f"Introduction Revision v{self.version}"
