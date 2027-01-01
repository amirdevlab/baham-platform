from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.charity_ecosystem.constants import OrganizationStatus, RequestStatus
from apps.charity_ecosystem.exceptions import (
    InactiveActivityCategory,
    InvalidGeographicSelection,
    OrganizationAlreadyAssigned,
    RegistrationAlreadyPending,
    RegistrationRequestNotPending,
)
from apps.charity_ecosystem.models import (
    ActivityCategory,
    GeographicArea,
    Organization,
    OrganizationActivity,
    OrganizationAuditEvent,
    OrganizationCoverage,
    OrganizationRegistrationRequest,
    OrganizationRepresentativeAssignment,
    RegistrationRequestStatusHistory,
)


def _validate_reference_ids(submitted_data: dict) -> tuple[list[ActivityCategory], list[GeographicArea]]:
    category_ids = submitted_data.get("activity_category_ids", [])
    area_ids = submitted_data.get("geographic_area_ids", [])

    categories = list(ActivityCategory.objects.filter(id__in=category_ids, is_active=True))
    if len(categories) != len(set(category_ids)):
        raise InactiveActivityCategory("One or more activity categories are invalid or inactive.")

    areas = list(GeographicArea.objects.filter(id__in=area_ids, is_active=True))
    if len(areas) != len(set(area_ids)):
        raise InvalidGeographicSelection("One or more geographic areas are invalid or inactive.")

    return categories, areas


@transaction.atomic
def submit_registration_request(*, submitted_by, submitted_data: dict) -> OrganizationRegistrationRequest:
    if OrganizationRepresentativeAssignment.objects.filter(
        user=submitted_by, ended_at__isnull=True
    ).exists():
        raise OrganizationAlreadyAssigned(
            "User already represents an active organization."
        )

    _validate_reference_ids(submitted_data)

    try:
        request = OrganizationRegistrationRequest.objects.create(
            submitted_by=submitted_by,
            status=RequestStatus.PENDING_REVIEW,
            submitted_data=submitted_data,
            schema_version=1,
        )
    except IntegrityError as exc:
        raise RegistrationAlreadyPending(
            "User already has a pending registration request."
        ) from exc

    RegistrationRequestStatusHistory.objects.create(
        request=request,
        old_status="",
        new_status=RequestStatus.PENDING_REVIEW,
        actor=submitted_by,
        note="Registration request submitted.",
    )
    OrganizationAuditEvent.objects.create(
        organization=None,
        actor=submitted_by,
        event_type="registration.submitted",
        target_type="OrganizationRegistrationRequest",
        target_id=request.id,
        metadata={"organization_name": submitted_data.get("name", "")},
    )
    return request


@transaction.atomic
def request_registration_information(
    *, request_id, reviewer, note: str
) -> OrganizationRegistrationRequest:
    if not note.strip():
        raise ValueError("A note explaining the requested information is required.")

    req = OrganizationRegistrationRequest.objects.select_for_update().get(id=request_id)
    if req.status != RequestStatus.PENDING_REVIEW:
        raise RegistrationRequestNotPending("Request is not pending review.")

    old_status = req.status
    req.status = RequestStatus.AWAITING_INFORMATION
    req.decision_note = note
    req.reviewed_by = reviewer
    req.save(update_fields=["status", "decision_note", "reviewed_by", "updated_at"])

    RegistrationRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=req.status,
        actor=reviewer,
        note=note,
    )
    return req


@transaction.atomic
def submit_registration_response(
    *, request_id, submitted_by, submitted_data: dict, note: str = ""
) -> OrganizationRegistrationRequest:
    req = OrganizationRegistrationRequest.objects.select_for_update().get(
        id=request_id, submitted_by=submitted_by
    )
    if req.status != RequestStatus.AWAITING_INFORMATION:
        raise RegistrationRequestNotPending("Request is not awaiting additional information.")

    _validate_reference_ids(submitted_data)

    old_status = req.status
    req.submitted_data = submitted_data
    req.status = RequestStatus.PENDING_REVIEW
    req.save(update_fields=["submitted_data", "status", "updated_at"])

    RegistrationRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=req.status,
        actor=submitted_by,
        note=note or "Additional information submitted.",
    )
    return req


@transaction.atomic
def approve_registration_request(
    *, request_id, reviewer, decision_note: str = ""
) -> Organization:
    req = OrganizationRegistrationRequest.objects.select_for_update().get(id=request_id)
    if req.status != RequestStatus.PENDING_REVIEW:
        raise RegistrationRequestNotPending("Only pending requests can be approved.")

    if OrganizationRepresentativeAssignment.objects.filter(
        user=req.submitted_by, ended_at__isnull=True
    ).exists():
        raise OrganizationAlreadyAssigned(
            "Submitting user already represents an active organization."
        )

    data = req.submitted_data
    categories, areas = _validate_reference_ids(data)
    now = timezone.now()

    org = Organization.objects.create(
        name=data["name"],
        organization_type=data["organization_type"],
        description=data["description"],
        registered_address=data["registered_address"],
        public_address=data.get("public_address", ""),
        internal_phone=data["internal_phone"],
        public_phone=data.get("public_phone", ""),
        status=OrganizationStatus.ACTIVE,
        version=1,
        published_at=now,
    )

    OrganizationActivity.objects.bulk_create(
        [OrganizationActivity(organization=org, category=cat) for cat in categories]
    )
    OrganizationCoverage.objects.bulk_create(
        [OrganizationCoverage(organization=org, geographic_area=area) for area in areas]
    )
    OrganizationRepresentativeAssignment.objects.create(
        organization=org,
        user=req.submitted_by,
        started_at=now,
        assigned_by=reviewer,
    )

    old_status = req.status
    req.status = RequestStatus.APPROVED
    req.approved_organization = org
    req.reviewed_by = reviewer
    req.reviewed_at = now
    req.decision_note = decision_note
    req.save(
        update_fields=[
            "status",
            "approved_organization",
            "reviewed_by",
            "reviewed_at",
            "decision_note",
            "updated_at",
        ]
    )

    RegistrationRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RequestStatus.APPROVED,
        actor=reviewer,
        note=decision_note or "Registration approved.",
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=reviewer,
        event_type="organization.approved",
        target_type="Organization",
        target_id=org.id,
        metadata={"registration_request_id": str(req.id)},
    )
    return org


@transaction.atomic
def reject_registration_request(
    *, request_id, reviewer, decision_note: str
) -> OrganizationRegistrationRequest:
    if not decision_note.strip():
        raise ValueError("A rejection explanation is required.")

    req = OrganizationRegistrationRequest.objects.select_for_update().get(id=request_id)
    if req.status not in (RequestStatus.PENDING_REVIEW, RequestStatus.AWAITING_INFORMATION):
        raise RegistrationRequestNotPending("Request cannot be rejected in its current status.")

    old_status = req.status
    req.status = RequestStatus.REJECTED
    req.reviewed_by = reviewer
    req.reviewed_at = timezone.now()
    req.decision_note = decision_note
    req.save(
        update_fields=["status", "reviewed_by", "reviewed_at", "decision_note", "updated_at"]
    )

    RegistrationRequestStatusHistory.objects.create(
        request=req,
        old_status=old_status,
        new_status=RequestStatus.REJECTED,
        actor=reviewer,
        note=decision_note,
    )
    OrganizationAuditEvent.objects.create(
        organization=None,
        actor=reviewer,
        event_type="registration.rejected",
        target_type="OrganizationRegistrationRequest",
        target_id=req.id,
        metadata={"reason": decision_note},
    )
    return req
