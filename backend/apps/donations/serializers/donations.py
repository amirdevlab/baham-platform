from rest_framework import serializers

from apps.donations.models import Donation, Expense


class DonationSerializer(serializers.ModelSerializer):
    remaining_amount_rial = serializers.IntegerField(read_only=True)

    class Meta:
        model = Donation
        fields = [
            "id",
            "donor",
            "source",
            "status",
            "amount_rial",
            "allocated_amount_rial",
            "remaining_amount_rial",
            "is_anonymous",
            "description",
            "paid_at",
            "created_at",
        ]
        read_only_fields = fields


class OnlineDonationCreateSerializer(serializers.Serializer):
    amount_rial = serializers.IntegerField(min_value=1)
    is_anonymous = serializers.BooleanField(default=False)
    description = serializers.CharField(required=False, allow_blank=True, default="")


class OffPlatformDonationCreateSerializer(serializers.Serializer):
    donor_id = serializers.UUIDField(required=False, allow_null=True, default=None)
    amount_rial = serializers.IntegerField(min_value=1)
    is_anonymous = serializers.BooleanField(default=False)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    paid_at = serializers.DateTimeField(required=False, allow_null=True, default=None)


class ExpenseSerializer(serializers.ModelSerializer):
    remaining_amount_rial = serializers.IntegerField(read_only=True)

    class Meta:
        model = Expense
        fields = [
            "id",
            "title",
            "description",
            "amount_rial",
            "allocated_amount_rial",
            "remaining_amount_rial",
            "purchased_at",
            "receipt_url",
            "status",
            "created_at",
        ]
        read_only_fields = fields


class ExpenseCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    amount_rial = serializers.IntegerField(min_value=1)
    purchased_at = serializers.DateTimeField()
    receipt_url = serializers.URLField(required=False, allow_blank=True, default="")


class FinancialSummarySerializer(serializers.Serializer):
    total_donations_rial = serializers.IntegerField()
    total_expenses_rial = serializers.IntegerField()
    total_allocated_rial = serializers.IntegerField()
    unallocated_donations_rial = serializers.IntegerField()
    unfunded_expenses_rial = serializers.IntegerField()
