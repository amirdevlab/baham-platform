from rest_framework import serializers

from apps.charity_ecosystem.models import (
    ActivityCategory,
    GeographicArea,
    Organization,
    OrganizationCorrectionRequest,
    OrganizationRegistrationRequest,
    OrganizationStatusHistory,
    RepresentativeChangeRequest,
)


class ActivityCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivityCategory
        fields = ["id", "name", "description", "is_active", "sort_order"]
        read_only_fields = ["id"]


class GeographicAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeographicArea
        fields = ["id", "name", "area_type", "parent", "is_active", "sort_order"]
        read_only_fields = ["id"]


class PublicOrganizationSerializer(serializers.ModelSerializer):
    categories = serializers.SerializerMethodField()
    areas = serializers.SerializerMethodField()

    class Meta:
        model = Organization
        fields = [
            "id",
            "name",
            "organization_type",
            "description",
            "public_address",
            "public_phone",
            "categories",
            "areas",
            "published_at",
        ]
        read_only_fields = fields

    def get_categories(self, obj):
        return [
            {"id": str(a.category_id), "name": a.category.name}
            for a in obj.activities.select_related("category").all()
        ]

    def get_areas(self, obj):
        return [
            {"id": str(c.geographic_area_id), "name": c.geographic_area.name}
            for c in obj.coverages.select_related("geographic_area").all()
        ]


class StaffOrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = [
            "id",
            "name",
            "organization_type",
            "description",
            "registered_address",
            "public_address",
            "internal_phone",
            "public_phone",
            "status",
            "version",
            "needs_admin_attention",
            "published_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class OrganizationStatusHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationStatusHistory
        fields = ["id", "old_status", "new_status", "actor", "reason", "created_at"]
        read_only_fields = fields


class RegistrationRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationRegistrationRequest
        fields = [
            "id",
            "submitted_by",
            "status",
            "submitted_data",
            "schema_version",
            "reviewed_by",
            "reviewed_at",
            "decision_note",
            "approved_organization",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class CorrectionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrganizationCorrectionRequest
        fields = [
            "id",
            "organization",
            "submitted_by",
            "status",
            "proposed_data",
            "base_organization_version",
            "schema_version",
            "reviewed_by",
            "reviewed_at",
            "decision_note",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class RepresentativeChangeRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepresentativeChangeRequest
        fields = [
            "id",
            "organization",
            "current_assignment",
            "proposed_user",
            "submitted_by",
            "status",
            "decision_note",
            "reviewed_by",
            "reviewed_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class RegistrationSubmitSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    organization_type = serializers.CharField(max_length=20)
    description = serializers.CharField()
    registered_address = serializers.CharField()
    public_address = serializers.CharField(required=False, allow_blank=True, default="")
    internal_phone = serializers.CharField(max_length=32)
    public_phone = serializers.CharField(max_length=32, required=False, allow_blank=True, default="")
    activity_category_ids = serializers.ListField(
        child=serializers.UUIDField(), required=False, default=list
    )
    geographic_area_ids = serializers.ListField(
        child=serializers.UUIDField(), required=False, default=list
    )

    def validate_activity_category_ids(self, value):
        return [str(item) for item in value]

    def validate_geographic_area_ids(self, value):
        return [str(item) for item in value]


class DecisionNoteSerializer(serializers.Serializer):
    note = serializers.CharField(required=False, allow_blank=True, default="")


class ReasonSerializer(serializers.Serializer):
    reason = serializers.CharField()
