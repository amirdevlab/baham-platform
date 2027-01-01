from django.db import transaction

from apps.reports.constants import AudienceType
from apps.reports.exceptions import InvalidAudienceConfiguration
from apps.reports.integrations import get_active_organization_ids_for_user
from apps.reports.models import ReportAudience


@transaction.atomic
def set_content_audiences(
    *, content_type: str, content_id, rules: list[dict]
) -> list[ReportAudience]:
    ReportAudience.objects.filter(content_type=content_type, content_id=content_id).delete()
    created = []
    for rule in rules:
        audience_type = rule.get("audience_type")
        role_name = rule.get("role_name", "")
        organization_id = rule.get("organization_id")

        if audience_type == AudienceType.PUBLIC_ROLE and not role_name:
            raise InvalidAudienceConfiguration("role_name is required for PUBLIC_ROLE audience.")
        if audience_type == AudienceType.SPECIFIC_ORGANIZATION and not organization_id:
            raise InvalidAudienceConfiguration(
                "organization_id is required for SPECIFIC_ORGANIZATION audience."
            )

        obj = ReportAudience.objects.create(
            content_type=content_type,
            content_id=content_id,
            audience_type=audience_type,
            role_name=role_name,
            organization_id=organization_id,
        )
        created.append(obj)
    return created


def user_matches_audience(*, user, content_type: str, content_id) -> bool:
    if not user or not user.is_authenticated:
        return False

    rules = list(ReportAudience.objects.filter(content_type=content_type, content_id=content_id))
    if not rules:
        return False

    active_org_ids = set(get_active_organization_ids_for_user(user))
    for rule in rules:
        if rule.audience_type == AudienceType.ALL_REGISTERED:
            return True
        if rule.audience_type == AudienceType.ALL_ORGANIZATIONS and active_org_ids:
            return True
        if (
            rule.audience_type == AudienceType.SPECIFIC_ORGANIZATION
            and rule.organization_id in active_org_ids
        ):
            return True
        if rule.audience_type == AudienceType.PUBLIC_ROLE and rule.role_name:
            if user.is_staff and rule.role_name == "STAFF":
                return True
    return False
