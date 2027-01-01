from django.db import models

from apps.reports.constants import CategoryContentType
from common.models import TimeStampedUUIDModel


class ContentCategory(TimeStampedUUIDModel):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140)
    content_type = models.CharField(
        max_length=20,
        choices=CategoryContentType.choices,
        db_index=True,
    )
    is_active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "reports_content_category"
        ordering = ["content_type", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["name", "content_type"],
                name="unique_reports_category_name_type",
            ),
            models.UniqueConstraint(
                fields=["slug", "content_type"],
                name="unique_reports_category_slug_type",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.content_type})"
