from django.db import models

from common.models import TimeStampedUUIDModel


class KnowledgeTag(TimeStampedUUIDModel):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "knowledge_tag"
        ordering = ["name"]
        verbose_name = "Knowledge Tag"
        verbose_name_plural = "Knowledge Tags"

    def __str__(self) -> str:
        return self.name
