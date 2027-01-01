from django.db.models import QuerySet

from apps.charity_ecosystem.constants import OrganizationStatus
from apps.charity_ecosystem.models import (
    ActivityCategory,
    GeographicArea,
    Organization,
    OrganizationCorrectionRequest,
    OrganizationRegistrationRequest,
    OrganizationRepresentativeAssignment,
    RepresentativeChangeRequest,
)


def get_public_organization_list(
    *,
    search: str | None = None,
    organization_type: str | None = None,
    category_id=None,
    area_id=None,
) -> QuerySet[Organization]:
    qs = (
        Organization.objects.filter(status=OrganizationStatus.ACTIVE)
        .prefetch_related("activities__category", "coverages__geographic_area", "media")
        .order_by("-published_at", "-created_at")
    )
    if search:
        qs = qs.filter(name__icontains=search)
    if organization_type:
        qs = qs.filter(organization_type=organization_type)
    if category_id:
        qs = qs.filter(activities__category_id=category_id)
    if area_id:
        qs = qs.filter(coverages__geographic_area_id=area_id)
    return qs.distinct()


def get_representative_organization(*, user) -> Organization | None:
    assignment = (
        OrganizationRepresentativeAssignment.objects.filter(user=user, ended_at__isnull=True)
        .select_related("organization")
        .first()
    )
    return assignment.organization if assignment else None


def get_active_activity_categories() -> QuerySet[ActivityCategory]:
    return ActivityCategory.objects.filter(is_active=True).order_by("sort_order", "name")


def get_active_geographic_areas() -> QuerySet[GeographicArea]:
    return GeographicArea.objects.filter(is_active=True).order_by("sort_order", "name")


def get_staff_registrations(*, status: str | None = None) -> QuerySet[OrganizationRegistrationRequest]:
    qs = OrganizationRegistrationRequest.objects.select_related("submitted_by", "reviewed_by")
    return qs.filter(status=status) if status else qs


def get_staff_corrections(*, status: str | None = None) -> QuerySet[OrganizationCorrectionRequest]:
    qs = OrganizationCorrectionRequest.objects.select_related(
        "organization", "submitted_by", "reviewed_by"
    )
    return qs.filter(status=status) if status else qs


def get_staff_representative_changes(
    *, status: str | None = None
) -> QuerySet[RepresentativeChangeRequest]:
    qs = RepresentativeChangeRequest.objects.select_related(
        "organization", "proposed_user", "submitted_by", "reviewed_by"
    )
    return qs.filter(status=status) if status else qs
