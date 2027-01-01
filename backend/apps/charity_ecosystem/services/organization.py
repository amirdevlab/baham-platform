from django.db import transaction

from apps.charity_ecosystem.constants import OrganizationStatus
from apps.charity_ecosystem.exceptions import (
    OrganizationCannotBeArchived,
    OrganizationNotActive,
)
from apps.charity_ecosystem.models import (
    Organization,
    OrganizationAuditEvent,
    OrganizationStatusHistory,
)


@transaction.atomic
def deactivate_organization(*, organization_id, actor, reason: str) -> Organization:
    if not reason.strip():
        raise ValueError("A reason is required to deactivate an organization.")

    org = Organization.objects.select_for_update().get(id=organization_id)
    if org.status != OrganizationStatus.ACTIVE:
        raise OrganizationNotActive("Only active organizations can be deactivated.")

    old_status = org.status
    org.status = OrganizationStatus.DEACTIVATED
    org.version += 1
    org.save(update_fields=["status", "version", "updated_at"])

    OrganizationStatusHistory.objects.create(
        organization=org,
        old_status=old_status,
        new_status=org.status,
        actor=actor,
        reason=reason,
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=actor,
        event_type="organization.deactivated",
        target_type="Organization",
        target_id=org.id,
        metadata={"reason": reason},
    )
    return org


@transaction.atomic
def reactivate_organization(*, organization_id, actor, reason: str) -> Organization:
    if not reason.strip():
        raise ValueError("A reason is required to reactivate an organization.")

    org = Organization.objects.select_for_update().get(id=organization_id)
    if org.status != OrganizationStatus.DEACTIVATED:
        raise ValueError("Only deactivated organizations can be reactivated.")

    old_status = org.status
    org.status = OrganizationStatus.ACTIVE
    org.version += 1
    org.save(update_fields=["status", "version", "updated_at"])

    OrganizationStatusHistory.objects.create(
        organization=org,
        old_status=old_status,
        new_status=org.status,
        actor=actor,
        reason=reason,
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=actor,
        event_type="organization.reactivated",
        target_type="Organization",
        target_id=org.id,
        metadata={"reason": reason},
    )
    return org


@transaction.atomic
def archive_organization(*, organization_id, actor, reason: str) -> Organization:
    if not reason.strip():
        raise ValueError("A reason is required to archive an organization.")

    org = Organization.objects.select_for_update().get(id=organization_id)
    if org.status not in (OrganizationStatus.ACTIVE, OrganizationStatus.DEACTIVATED):
        raise OrganizationCannotBeArchived("Organization cannot be archived from current status.")

    old_status = org.status
    org.status = OrganizationStatus.ARCHIVED
    org.version += 1
    org.save(update_fields=["status", "version", "updated_at"])

    OrganizationStatusHistory.objects.create(
        organization=org,
        old_status=old_status,
        new_status=org.status,
        actor=actor,
        reason=reason,
    )
    OrganizationAuditEvent.objects.create(
        organization=org,
        actor=actor,
        event_type="organization.archived",
        target_type="Organization",
        target_id=org.id,
        metadata={"reason": reason},
    )
    return org
