from rest_framework import serializers

from apps.cooperative.models import MonthlyStatistic, MonthlyStatisticRevision


class PublicMonthlyStatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonthlyStatistic
        fields = [
            "id",
            "year",
            "month",
            "total_covered_people",
            "newly_covered_people",
            "published_at",
        ]
        read_only_fields = fields


class StaffMonthlyStatisticSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonthlyStatistic
        fields = [
            "id",
            "year",
            "month",
            "total_covered_people",
            "newly_covered_people",
            "status",
            "version",
            "created_by",
            "updated_by",
            "published_at",
            "archived_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class MonthlyStatisticCreateSerializer(serializers.Serializer):
    year = serializers.IntegerField(min_value=1300, max_value=2200)
    month = serializers.IntegerField(min_value=1, max_value=12)
    total_covered_people = serializers.IntegerField(min_value=0)
    newly_covered_people = serializers.IntegerField(min_value=0)


class MonthlyStatisticUpdateSerializer(serializers.Serializer):
    total_covered_people = serializers.IntegerField(min_value=0, required=False)
    newly_covered_people = serializers.IntegerField(min_value=0, required=False)
    version = serializers.IntegerField(min_value=1)
    change_reason = serializers.CharField(required=False, allow_blank=True, default="")


class MonthlyStatisticRevisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MonthlyStatisticRevision
        fields = [
            "id",
            "statistic",
            "previous_values",
            "new_values",
            "previous_status",
            "new_status",
            "version",
            "changed_by",
            "change_reason",
            "created_at",
        ]
        read_only_fields = fields
