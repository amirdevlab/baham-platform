from django.db import transaction
from django.utils.text import slugify

from apps.knowledge.models import KnowledgeAuditEvent, KnowledgeTag


@transaction.atomic
def create_tag(*, name: str, slug: str = "", description: str = "", actor=None) -> KnowledgeTag:
    resolved_slug = slug.strip() or slugify(name, allow_unicode=True)
    tag = KnowledgeTag.objects.create(
        name=name.strip(),
        slug=resolved_slug,
        description=description,
        is_active=True,
    )
    KnowledgeAuditEvent.objects.create(
        actor=actor,
        action="tag.created",
        metadata={"tag_id": str(tag.id), "name": tag.name},
    )
    return tag


@transaction.atomic
def update_tag(
    *,
    tag_id,
    name: str | None = None,
    description: str | None = None,
    is_active: bool | None = None,
    actor=None,
) -> KnowledgeTag:
    tag = KnowledgeTag.objects.select_for_update().get(id=tag_id)
    changes = {}

    if name is not None and name.strip() != tag.name:
        changes["old_name"] = tag.name
        tag.name = name.strip()
        changes["new_name"] = tag.name

    if description is not None:
        tag.description = description

    action = "tag.updated"
    if is_active is not None and is_active != tag.is_active:
        tag.is_active = is_active
        action = "tag.reactivated" if is_active else "tag.deactivated"

    tag.save()
    KnowledgeAuditEvent.objects.create(
        actor=actor,
        action=action,
        metadata={"tag_id": str(tag.id), **changes},
    )
    return tag
