from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.charity_ecosystem.constants import RepresentativeChangeStatus
from apps.charity_ecosystem.exceptions import (
    RepresentativeAlreadyAssigned,
    RepresentativeChangeNotAllowed,
    UnauthorizedOrganizationAccess,
)
from apps.charity_ecosystem.models import (
    Organization,
    OrganizationAuditEvent,
    OrganizationRepresentativeAssignment,
    RepresentativeChangeRequest,
    RepresentativeChangeStatusHistory,
)


@transaction.atomic
def submit_representative_change_request(
    *, organization_id, submitted_by, proposed_user
) -> RepresentativeChangeRequest:
    org = Organization.objects.select_for_update().get(id=organization_id)
    current_assignment = OrganizationRepresentativeAssignment.objects.filter(
        organization=org, ended_at__isnull=True
    ).first()
    if current_assignment is None:
        raise RepresentativeChangeNotAllowed("Organization has no active representative.")

    if current_assignment.user_id != submitted_by.id:
        raise UnauthorizedOrganizationAccess(
            "Only the current active representative can submit a change request."
        )

    if OrganizationRepresentativeAssignment.objects.filter(
        user=proposed_user, ended_at__isnull=True
    ).exists():
        raise RepresentativeAlreadyAssigned(
            "Proposed user already represents another organization."
        )

    try:
        req = RepresentativeChangeRequest.objects.create(
            organization=org,
            current_assignment=current_assignment,
            proposed_user=proposed_user,
            submitted_by=submitted_by,
            status=RepresentativeChangeStatus.PENDING_REVIEW,
        )
    except IntegrityError as exc:
        raise RepresentativeChangeNotAllowed(
            "A pending representative change request already exists for this organization."
        ) from exc

    RepresentativeChangeStatusHistory.objects.create(
        request=req,
        old_status="",
        new_status=RepresentativeChangeStatus.PENDING_REVIEW,
        actor=submitted_by,
        note="Representative change requested.",
    )
    return req


@transaction.atomic
def approve_representative_change(
    *, request_id, reviewer, decision_note: str = ""
) -> OrganizationRepresentativeAssignment:
    req = RepresentativeChangeRequest.objects.select_for_update().get(id=request_id)
    if req.status != RepresentativeChangeStatus.PENDING_REVIEW:
        raise RepresentativeChangeNotAllowed("Request is not pending review.")

    org = Organization.objects.select_for_update().get(id=req.organization_id)
    current_assignment = OrganizationRepresentativeAssignment.objects.select_for_update().get(
        id=req.current_assignment_id
    )
    if current_assignment.ended_at is not None:
        raise RepresentativeChangeNotAllowed("Current assignment is no longer active.")

    if OrganizationRepresentativeAssignment.objects.filter(
        user=req.proposed_user, ended_at__isnull=True
    ).exists():
        raise RepresentativeAlreadyAssigned(
            "Proposed user already represents another organization."
        )

    now = timezone.now()
    current_assignment.ended_at = now
    current_assignment.save(update_fields=["ended_at", "updated_at"])

    new_assignment = OrganizationRepresentativeAssignment.objects.create(
        organization=org,
        user=req.proposed_user,
        started_at=now,
        assigned_by=reviewer,
    )

    old_status = req.status
    req.status = RepresentativeChangeStatus.APPROVED
    req.reviewed_by = reviewer
    req.reviewed_at = now
    req.decision_note = decision_note
    req.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note", "updated_at"]
    )

    RepresentativeChangeStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RepresentativeChangeStatus.APPROVED,
        actor=reviewer,
        note=decision_note or "Representative change approved.",
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=reviewer,
        event_type="representative.changed",
        target_type="OrganizationRepresentativeAssignment",
        target_id=new_assignment.id,
        metadata={
            "previous_user_id": str(current_assignment.user_id),
            "new_user_id": str(req.proposed_user_id),
        },
    )
    return new_assignment


@transaction.atomic
def reject_representative_change(
    *, request_id, reviewer, decision_note: str
) -> RepresentativeChangeRequest:
    if not decision_note.strip():
        raise ValueError("A rejection explanation is required.")

    req = RepresentativeChangeRequest.objects.select_for_update().get(id=request_id)
    if req.status != RepresentativeChangeStatus.PENDING_REVIEW:
        raise RepresentativeChangeNotAllowed("Request is not pending review.")

    old_status = req.status
    req.status = RepresentativeChangeStatus.REJECTED
    req.reviewed_by = reviewer
    req.reviewed_at = timezone.now()
    req.decision_note = decision_note
    req.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note", "updated_at"]
    )

    RepresentativeChangeStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RepresentativeChangeStatus.REJECTED,
        actor=reviewer,
        note=decision_note,
    )
    return req
