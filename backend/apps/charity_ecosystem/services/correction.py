from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.charity_ecosystem.constants import RequestStatus
from apps.charity_ecosystem.exceptions import (
    CorrectionRequestAlreadyPending,
    CorrectionRequestNotPending,
    StaleOrganizationCorrection,
    UnauthorizedOrganizationAccess,
)
from apps.charity_ecosystem.models import (
    CorrectionRequestStatusHistory,
    Organization,
    OrganizationActivity,
    OrganizationAuditEvent,
    OrganizationCorrectionRequest,
    OrganizationCoverage,
    OrganizationRepresentativeAssignment,
)
from apps.charity_ecosystem.services.registration import _validate_reference_ids


@transaction.atomic
def submit_correction_request(
    *, organization_id, submitted_by, proposed_data: dict
) -> OrganizationCorrectionRequest:
    org = Organization.objects.select_for_update().get(id=organization_id)
    is_active_rep = OrganizationRepresentativeAssignment.objects.filter(
        organization=org,
        user=submitted_by,
        ended_at__isnull=True,
    ).exists()
    if not is_active_rep:
        raise UnauthorizedOrganizationAccess(
            "Only the active representative can submit a correction request."
        )

    _validate_reference_ids(proposed_data)

    try:
        req = OrganizationCorrectionRequest.objects.create(
            organization=org,
            submitted_by=submitted_by,
            status=RequestStatus.PENDING_REVIEW,
            proposed_data=proposed_data,
            base_organization_version=org.version,
            schema_version=1,
        )
    except IntegrityError as exc:
        raise CorrectionRequestAlreadyPending(
            "Organization already has a pending correction request."
        ) from exc

    CorrectionRequestStatusHistory.objects.create(
        request=req,
        old_status="",
        new_status=RequestStatus.PENDING_REVIEW,
        actor=submitted_by,
        note="Correction request submitted.",
    )
    return req


@transaction.atomic
def approve_correction_request(
    *, request_id, reviewer, decision_note: str = ""
) -> Organization:
    req = OrganizationCorrectionRequest.objects.select_for_update().get(id=request_id)
    if req.status != RequestStatus.PENDING_REVIEW:
        raise CorrectionRequestNotPending("Only pending correction requests can be approved.")

    org = Organization.objects.select_for_update().get(id=req.organization_id)
    if req.base_organization_version != org.version:
        raise StaleOrganizationCorrection(
            f"Organization version changed (expected {req.base_organization_version}, current {org.version})."
        )

    data = req.proposed_data
    categories, areas = _validate_reference_ids(data)

    org.name = data.get("name", org.name)
    org.organization_type = data.get("organization_type", org.organization_type)
    org.description = data.get("description", org.description)
    org.registered_address = data.get("registered_address", org.registered_address)
    org.public_address = data.get("public_address", org.public_address)
    org.internal_phone = data.get("internal_phone", org.internal_phone)
    org.public_phone = data.get("public_phone", org.public_phone)
    org.version += 1
    org.save()

    if "activity_category_ids" in data:
        OrganizationActivity.objects.filter(organization=org).delete()
        OrganizationActivity.objects.bulk_create(
            [OrganizationActivity(organization=org, category=cat) for cat in categories]
        )

    if "geographic_area_ids" in data:
        OrganizationCoverage.objects.filter(organization=org).delete()
        OrganizationCoverage.objects.bulk_create(
            [OrganizationCoverage(organization=org, geographic_area=area) for area in areas]
        )

    old_status = req.status
    req.status = RequestStatus.APPROVED
    req.reviewed_by = reviewer
    req.reviewed_at = timezone.now()
    req.decision_note = decision_note
    req.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note", "updated_at"]
    )

    CorrectionRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RequestStatus.APPROVED,
        actor=reviewer,
        note=decision_note or "Correction approved.",
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=reviewer,
        event_type="organization.profile_updated",
        target_type="OrganizationCorrectionRequest",
        target_id=req.id,
        metadata={"new_version": org.version},
    )
    return org


@transaction.atomic
def reject_correction_request(
    *, request_id, reviewer, decision_note: str
) -> OrganizationCorrectionRequest:
    if not decision_note.strip():
        raise ValueError("A rejection explanation is required.")

    req = OrganizationCorrectionRequest.objects.select_for_update().get(id=request_id)
    if req.status not in (RequestStatus.PENDING_REVIEW, RequestStatus.AWAITING_INFORMATION):
        raise CorrectionRequestNotPending("Request cannot be rejected in its current status.")

    old_status = req.status
    req.status = RequestStatus.REJECTED
    req.reviewed_by = reviewer
    req.reviewed_at = timezone.now()
    req.decision_note = decision_note
    req.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note", "updated_at"]
    )

    CorrectionRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RequestStatus.REJECTED,
        actor=reviewer,
        note=decision_note,
    )
    return req
