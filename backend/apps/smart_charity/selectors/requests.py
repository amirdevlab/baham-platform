from django.db.models import QuerySet

from apps.smart_charity.models import AssistanceRequest


def get_user_assistance_requests(*, user) -> QuerySet[AssistanceRequest]:
    return AssistanceRequest.objects.filter(requester=user).order_by("-created_at")


def get_prioritized_requests(*, status: str | None = None) -> QuerySet[AssistanceRequest]:
    qs = AssistanceRequest.objects.select_related("requester", "reviewed_by").order_by(
        "-priority_score", "created_at"
    )
    if status:
        qs = qs.filter(status=status)
    return qs


def get_public_approved_requests() -> QuerySet[AssistanceRequest]:
    return (
        AssistanceRequest.objects.filter(status=AssistanceRequest.Status.APPROVED)
        .order_by("-priority_score", "created_at")
    )
