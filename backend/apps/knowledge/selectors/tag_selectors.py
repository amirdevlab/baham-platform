from django.db.models import QuerySet

from apps.knowledge.models import KnowledgeTag


def get_active_tags() -> QuerySet[KnowledgeTag]:
    return KnowledgeTag.objects.filter(is_active=True).order_by("name")


def get_all_tags() -> QuerySet[KnowledgeTag]:
    return KnowledgeTag.objects.all().order_by("name")
