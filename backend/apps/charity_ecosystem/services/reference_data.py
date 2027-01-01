from django.db import transaction

from apps.charity_ecosystem.models import ActivityCategory, GeographicArea


@transaction.atomic
def create_activity_category(
    *,
    name: str,
    description: str = "",
    sort_order: int = 0,
    is_active: bool = True,
) -> ActivityCategory:
    return ActivityCategory.objects.create(
        name=name,
        description=description,
        sort_order=sort_order,
        is_active=is_active,
    )


@transaction.atomic
def update_activity_category(
    *,
    category_id,
    name: str | None = None,
    description: str | None = None,
    sort_order: int | None = None,
    is_active: bool | None = None,
) -> ActivityCategory:
    category = ActivityCategory.objects.select_for_update().get(id=category_id)
    if name is not None:
        category.name = name
    if description is not None:
        category.description = description
    if sort_order is not None:
        category.sort_order = sort_order
    if is_active is not None:
        category.is_active = is_active
    category.save()
    return category


@transaction.atomic
def deactivate_activity_category(*, category_id) -> ActivityCategory:
    category = ActivityCategory.objects.select_for_update().get(id=category_id)
    category.is_active = False
    category.save(update_fields=["is_active", "updated_at"])
    return category


@transaction.atomic
def create_geographic_area(
    *,
    name: str,
    area_type: str,
    parent_id=None,
    sort_order: int = 0,
    is_active: bool = True,
) -> GeographicArea:
    parent = None
    if parent_id is not None:
        parent = GeographicArea.objects.get(id=parent_id)
    return GeographicArea.objects.create(
        name=name,
        area_type=area_type,
        parent=parent,
        sort_order=sort_order,
        is_active=is_active,
    )


@transaction.atomic
def update_geographic_area(
    *,
    area_id,
    name: str | None = None,
    sort_order: int | None = None,
    is_active: bool | None = None,
) -> GeographicArea:
    area = GeographicArea.objects.select_for_update().get(id=area_id)
    if name is not None:
        area.name = name
    if sort_order is not None:
        area.sort_order = sort_order
    if is_active is not None:
        area.is_active = is_active
    area.save()
    return area


@transaction.atomic
def deactivate_geographic_area(*, area_id) -> GeographicArea:
    area = GeographicArea.objects.select_for_update().get(id=area_id)
    area.is_active = False
    area.save(update_fields=["is_active", "updated_at"])
    return area
