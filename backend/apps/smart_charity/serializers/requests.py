from rest_framework import serializers

from apps.smart_charity.models import AssistanceRequest


class PublicAssistanceRequestSerializer(serializers.ModelSerializer):
    remaining_amount_rial = serializers.IntegerField(read_only=True)

    class Meta:
        model = AssistanceRequest
        fields = [
            "id",
            "title",
            "description",
            "category",
            "urgency",
            "requested_amount_rial",
            "fulfilled_amount_rial",
            "remaining_amount_rial",
            "priority_score",
            "created_at",
        ]
        read_only_fields = fields


class AssistanceRequestSerializer(serializers.ModelSerializer):
    remaining_amount_rial = serializers.IntegerField(read_only=True)

    class Meta:
        model = AssistanceRequest
        fields = [
            "id",
            "title",
            "description",
            "category",
            "urgency",
            "status",
            "requested_amount_rial",
            "fulfilled_amount_rial",
            "remaining_amount_rial",
            "priority_score",
            "review_note",
            "reviewed_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "status",
            "fulfilled_amount_rial",
            "remaining_amount_rial",
            "priority_score",
            "review_note",
            "reviewed_at",
            "created_at",
            "updated_at",
        ]


class AssistanceRequestCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    description = serializers.CharField()
    category = serializers.ChoiceField(
        choices=AssistanceRequest.Category.choices,
        default=AssistanceRequest.Category.OTHER,
    )
    urgency = serializers.ChoiceField(
        choices=AssistanceRequest.Urgency.choices,
        default=AssistanceRequest.Urgency.MEDIUM,
    )
    requested_amount_rial = serializers.IntegerField(min_value=1)


class AssistanceRequestReviewSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=[
            AssistanceRequest.Status.UNDER_REVIEW,
            AssistanceRequest.Status.APPROVED,
            AssistanceRequest.Status.REJECTED,
        ]
    )
    review_note = serializers.CharField(required=False, allow_blank=True, default="")
