from rest_framework import serializers

from apps.cooperative.models import CooperativeIntroduction


class PublicCooperativeIntroductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CooperativeIntroduction
        fields = [
            "id",
            "mission",
            "goals",
            "activity_areas",
            "version",
            "updated_at",
        ]
        read_only_fields = fields


class StaffCooperativeIntroductionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CooperativeIntroduction
        fields = [
            "id",
            "mission",
            "goals",
            "activity_areas",
            "version",
            "updated_by",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class CooperativeIntroductionUpdateSerializer(serializers.Serializer):
    mission = serializers.CharField(allow_blank=True, default="")
    goals = serializers.ListField(child=serializers.CharField(), required=False, default=list)
    activity_areas = serializers.ListField(
        child=serializers.CharField(), required=False, default=list
    )
    version = serializers.IntegerField(min_value=1)
