from rest_framework import serializers

from apps.cooperative.models import ActivityReport, ActivityReportImage


class ActivityReportImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivityReportImage
        fields = [
            "id",
            "file",
            "display_order",
            "alt_text",
            "created_at",
        ]
        read_only_fields = fields


class PublicActivityReportSerializer(serializers.ModelSerializer):
    images = ActivityReportImageSerializer(many=True, read_only=True)

    class Meta:
        model = ActivityReport
        fields = [
            "id",
            "title",
            "description",
            "activity_date",
            "published_at",
            "images",
        ]
        read_only_fields = fields


class StaffActivityReportSerializer(serializers.ModelSerializer):
    images = ActivityReportImageSerializer(many=True, read_only=True)

    class Meta:
        model = ActivityReport
        fields = [
            "id",
            "title",
            "description",
            "activity_date",
            "status",
            "version",
            "created_by",
            "updated_by",
            "published_at",
            "archived_at",
            "created_at",
            "updated_at",
            "images",
        ]
        read_only_fields = fields


class ActivityReportCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    description = serializers.CharField()
    activity_date = serializers.DateField()


class ActivityReportUpdateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255, required=False)
    description = serializers.CharField(required=False)
    activity_date = serializers.DateField(required=False)
    version = serializers.IntegerField(min_value=1)


class ActivityReportImageUploadSerializer(serializers.Serializer):
    file = serializers.FileField()
    display_order = serializers.IntegerField(min_value=0, required=False, default=0)
    alt_text = serializers.CharField(max_length=255, required=False, allow_blank=True, default="")
