from django.db import transaction

from apps.cooperative.models import (
    CooperativeAuditEvent,
    CooperativeIntroduction,
    CooperativeIntroductionRevision,
)


class StaleVersionError(ValueError):
    """Raised when an optimistic concurrency version check fails."""


@transaction.atomic
def get_or_create_introduction(*, actor=None) -> CooperativeIntroduction:
    intro = CooperativeIntroduction.objects.order_by("created_at").first()
    if intro is None:
        intro = CooperativeIntroduction.objects.create(
            mission="",
            goals=[],
            activity_areas=[],
            version=1,
            updated_by=actor,
        )
    return intro


@transaction.atomic
def update_introduction(
    *,
    mission: str,
    goals: list,
    activity_areas: list,
    expected_version: int,
    updated_by,
) -> CooperativeIntroduction:
    intro = (
        CooperativeIntroduction.objects.select_for_update()
        .order_by("created_at")
        .first()
    )
    if intro is None:
        intro = CooperativeIntroduction.objects.create(
            mission=mission,
            goals=goals,
            activity_areas=activity_areas,
            version=1,
            updated_by=updated_by,
        )
        CooperativeAuditEvent.objects.create(
            actor=updated_by,
            action="introduction.created",
            object_type="CooperativeIntroduction",
            object_id=intro.id,
            metadata={"version": intro.version},
        )
        return intro

    if intro.version != expected_version:
        raise StaleVersionError(
            f"Stale version: expected {intro.version}, got {expected_version}."
        )

    CooperativeIntroductionRevision.objects.create(
        introduction=intro,
        previous_content={
            "mission": intro.mission,
            "goals": intro.goals,
            "activity_areas": intro.activity_areas,
        },
        version=intro.version,
        changed_by=updated_by,
    )

    intro.mission = mission
    intro.goals = goals
    intro.activity_areas = activity_areas
    intro.version += 1
    intro.updated_by = updated_by
    intro.save(
        update_fields=["mission", "goals", "activity_areas", "version", "updated_by", "updated_at"]
    )

    CooperativeAuditEvent.objects.create(
        actor=updated_by,
        action="introduction.updated",
        object_type="CooperativeIntroduction",
        object_id=intro.id,
        metadata={"new_version": intro.version},
    )

    return intro
