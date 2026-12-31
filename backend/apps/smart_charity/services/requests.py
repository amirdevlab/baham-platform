from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from apps.smart_charity.models import AssistanceRequest, SmartMatchingRule
from common.models import OutboxEvent

URGENCY_BASE_SCORES = {
    AssistanceRequest.Urgency.LOW: Decimal("10.00"),
    AssistanceRequest.Urgency.MEDIUM: Decimal("25.00"),
    AssistanceRequest.Urgency.HIGH: Decimal("50.00"),
    AssistanceRequest.Urgency.CRITICAL: Decimal("80.00"),
}

CATEGORY_BASE_SCORES = {
    AssistanceRequest.Category.EMERGENCY: Decimal("20.00"),
    AssistanceRequest.Category.MEDICAL: Decimal("18.00"),
    AssistanceRequest.Category.FOOD: Decimal("15.00"),
    AssistanceRequest.Category.HOUSING: Decimal("12.00"),
    AssistanceRequest.Category.EDUCATION: Decimal("10.00"),
    AssistanceRequest.Category.OTHER: Decimal("5.00"),
}


def calculate_priority_score(*, urgency: str, category: str) -> Decimal:
    """
    Calculate a deterministic priority score based on urgency, category,
    and active SmartMatchingRule multipliers if configured.
    """
    urgency_score = URGENCY_BASE_SCORES.get(urgency, Decimal("10.00"))
    category_score = CATEGORY_BASE_SCORES.get(category, Decimal("5.00"))

    rules = {
        rule.code: rule.weight
        for rule in SmartMatchingRule.objects.filter(is_active=True)
    }

    urgency_weight = rules.get("urgency_weight", Decimal("1.00"))
    category_weight = rules.get("category_weight", Decimal("1.00"))

    score = (urgency_score * urgency_weight) + (category_score * category_weight)
    return score.quantize(Decimal("0.01"))


@transaction.atomic
def create_assistance_request(
    *,
    requester,
    title: str,
    description: str,
    category: str,
    urgency: str,
    requested_amount_rial: int,
) -> AssistanceRequest:
    if requested_amount_rial <= 0:
        raise ValueError("Requested amount must be greater than zero.")

    score = calculate_priority_score(urgency=urgency, category=category)

    request_obj = AssistanceRequest.objects.create(
        requester=requester,
        title=title,
        description=description,
        category=category,
        urgency=urgency,
        requested_amount_rial=requested_amount_rial,
        priority_score=score,
        status=AssistanceRequest.Status.PENDING,
    )

    OutboxEvent.objects.create(
        event_type="smart_charity.request_created",
        source_module="smart_charity",
        aggregate_id=request_obj.id,
        payload={
            "request_id": str(request_obj.id),
            "requester_id": str(requester.id),
            "category": request_obj.category,
            "urgency": request_obj.urgency,
            "requested_amount_rial": request_obj.requested_amount_rial,
            "priority_score": str(request_obj.priority_score),
        },
    )

    return request_obj


@transaction.atomic
def review_assistance_request(
    *,
    request_obj: AssistanceRequest,
    reviewed_by,
    new_status: str,
    review_note: str = "",
) -> AssistanceRequest:
    allowed_statuses = {
        AssistanceRequest.Status.UNDER_REVIEW,
        AssistanceRequest.Status.APPROVED,
        AssistanceRequest.Status.REJECTED,
    }
    if new_status not in allowed_statuses:
        raise ValueError(f"Invalid review status: {new_status}")

    request_obj.status = new_status
    request_obj.reviewed_by = reviewed_by
    request_obj.review_note = review_note
    request_obj.reviewed_at = timezone.now()
    request_obj.save(
        update_fields=["status", "reviewed_by", "review_note", "reviewed_at", "updated_at"]
    )

    OutboxEvent.objects.create(
        event_type=f"smart_charity.request_{new_status}",
        source_module="smart_charity",
        aggregate_id=request_obj.id,
        payload={
            "request_id": str(request_obj.id),
            "reviewed_by_id": str(reviewed_by.id),
            "status": new_status,
            "review_note": review_note,
        },
    )

    return request_obj
