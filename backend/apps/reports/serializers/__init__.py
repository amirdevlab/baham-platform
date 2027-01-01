from rest_framework import serializers

from apps.reports.constants import AudienceType, Visibility
from apps.reports.models import (
    Announcement,
    AutomaticStatisticDefinition,
    ContentCategory,
    ManualStatisticBox,
    Report,
    ReportVersion,
)


class ContentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentCategory
        fields = ["id", "name", "slug", "content_type", "is_active"]
        read_only_fields = ["id"]


class AudienceRuleSerializer(serializers.Serializer):
    audience_type = serializers.ChoiceField(choices=AudienceType.choices)
    role_name = serializers.CharField(max_length=100, required=False, allow_blank=True, default="")
    organization_id = serializers.UUIDField(required=False, allow_null=True, default=None)


class AnnouncementSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True, default=None)

    class Meta:
        model = Announcement
        fields = [
            "id",
            "title",
            "content",
            "category",
            "category_name",
            "visibility",
            "status",
            "published_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class AnnouncementCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    content = serializers.CharField()
    visibility = serializers.ChoiceField(choices=Visibility.choices, default=Visibility.PUBLIC)
    category_id = serializers.UUIDField(required=False, allow_null=True, default=None)
    audience_rules = AudienceRuleSerializer(many=True, required=False, default=list)


class AnnouncementUpdateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255, required=False)
    content = serializers.CharField(required=False)
    visibility = serializers.ChoiceField(choices=Visibility.choices, required=False)
    category_id = serializers.UUIDField(required=False, allow_null=True)


class ReportVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportVersion
        fields = ["id", "version_number", "title", "data", "description", "created_at"]
        read_only_fields = fields


class ReportSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True, default=None)
    current_version = ReportVersionSerializer(read_only=True)

    class Meta:
        model = Report
        fields = [
            "id",
            "report_type",
            "title",
            "category",
            "category_name",
            "visibility",
            "status",
            "current_version",
            "published_at",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class ReportCreateSerializer(serializers.Serializer):
    report_type = serializers.CharField(max_length=20)
    title = serializers.CharField(max_length=255)
    data = serializers.JSONField(default=dict)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    visibility = serializers.ChoiceField(choices=Visibility.choices, default=Visibility.PUBLIC)
    category_id = serializers.UUIDField(required=False, allow_null=True, default=None)
    audience_rules = AudienceRuleSerializer(many=True, required=False, default=list)


class ReportUpdateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    data = serializers.JSONField(default=dict)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    visibility = serializers.ChoiceField(choices=Visibility.choices, required=False)
    category_id = serializers.UUIDField(required=False, allow_null=True)


class ManualStatisticBoxSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManualStatisticBox
        fields = ["id", "title", "value", "display_order", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class AutomaticStatisticDefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AutomaticStatisticDefinition
        fields = ["id", "key", "title", "source_module", "is_visible", "display_order"]
        read_only_fields = ["id", "key", "title", "source_module"]
