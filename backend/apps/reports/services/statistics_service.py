from django.db import transaction

from apps.reports.models import (
    AutomaticStatisticDefinition,
    ManualStatisticBox,
    ReportsAuditEvent,
)


@transaction.atomic
def create_manual_statistic(
    *, created_by, title: str, value: int, display_order: int = 0
) -> ManualStatisticBox:
    box = ManualStatisticBox.objects.create(
        title=title,
        value=value,
        display_order=display_order,
        created_by=created_by,
    )
    ReportsAuditEvent.objects.create(
        actor=created_by,
        content_type="ManualStatisticBox",
        content_id=box.id,
        action="statistic.manual_created",
        metadata={"title": title, "value": value},
    )
    return box


@transaction.atomic
def update_manual_statistic(
    *,
    statistic_id,
    actor,
    title: str | None = None,
    value: int | None = None,
    display_order: int | None = None,
) -> ManualStatisticBox:
    box = ManualStatisticBox.objects.select_for_update().get(id=statistic_id)
    if title is not None:
        box.title = title
    if value is not None:
        box.value = value
    if display_order is not None:
        box.display_order = display_order
    box.save()

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="ManualStatisticBox",
        content_id=box.id,
        action="statistic.manual_updated",
        metadata={},
    )
    return box


@transaction.atomic
def update_automatic_statistic_visibility(
    *,
    statistic_id,
    actor,
    is_visible: bool | None = None,
    display_order: int | None = None,
) -> AutomaticStatisticDefinition:
    stat = AutomaticStatisticDefinition.objects.select_for_update().get(id=statistic_id)
    if is_visible is not None:
        stat.is_visible = is_visible
    if display_order is not None:
        stat.display_order = display_order
    stat.save()

    ReportsAuditEvent.objects.create(
        actor=actor,
        content_type="AutomaticStatisticDefinition",
        content_id=stat.id,
        action="statistic.automatic_updated",
        metadata={"is_visible": stat.is_visible, "display_order": stat.display_order},
    )
    return stat
