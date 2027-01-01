from apps.accounts.models import User
from apps.charity_ecosystem.models import OrganizationRepresentativeAssignment


def get_active_organization_ids_for_user(user) -> list:
    if not user or not user.is_authenticated:
        return []
    return list(
        OrganizationRepresentativeAssignment.objects.filter(
            user=user, ended_at__isnull=True
        ).values_list("organization_id", flat=True)
    )


def get_automatic_statistic_value(key: str) -> int | None:
    if key == "total_registered_users":
        return User.objects.count()
    return None
