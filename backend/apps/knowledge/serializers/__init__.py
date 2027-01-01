from rest_framework import serializers

from apps.knowledge.models import (
    KnowledgeBookmark,
    KnowledgeContent,
    KnowledgeContentVersion,
    KnowledgeTag,
)


class KnowledgeTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = KnowledgeTag
        fields = ["id", "name", "slug", "description", "is_active"]
        read_only_fields = ["id"]


class KnowledgeVersionSerializer(serializers.ModelSerializer):
    tags = KnowledgeTagSerializer(many=True, read_only=True)

    class Meta:
        model = KnowledgeContentVersion
        fields = [
            "id",
            "version_number",
            "title",
            "summary",
            "body",
            "featured_image",
            "tags",
            "review_status",
            "reviewed_at",
            "rejection_reason",
            "created_at",
        ]
        read_only_fields = fields


class PublicKnowledgeContentSerializer(serializers.ModelSerializer):
    title = serializers.CharField(source="published_version.title", read_only=True)
    summary = serializers.CharField(source="published_version.summary", read_only=True)
    body = serializers.CharField(source="published_version.body", read_only=True)
    featured_image = serializers.FileField(
        source="published_version.featured_image", read_only=True
    )
    tags = KnowledgeTagSerializer(source="published_version.tags", many=True, read_only=True)
    published_at = serializers.DateTimeField(
        source="published_version.reviewed_at", read_only=True
    )
    author_name = serializers.SerializerMethodField()

    class Meta:
        model = KnowledgeContent
        fields = [
            "id",
            "content_type",
            "title",
            "summary",
            "body",
            "featured_image",
            "tags",
            "author_name",
            "published_at",
        ]
        read_only_fields = fields

    def get_author_name(self, obj):
        if not obj.show_author_publicly:
            return None
        full_name = f"{obj.author.first_name} {obj.author.last_name}".strip()
        return full_name or None


class AuthorKnowledgeContentSerializer(serializers.ModelSerializer):
    published_version = KnowledgeVersionSerializer(read_only=True)
    pending_version = KnowledgeVersionSerializer(read_only=True)

    class Meta:
        model = KnowledgeContent
        fields = [
            "id",
            "content_type",
            "status",
            "show_author_publicly",
            "published_version",
            "pending_version",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class StaffKnowledgeContentSerializer(serializers.ModelSerializer):
    published_version = KnowledgeVersionSerializer(read_only=True)
    pending_version = KnowledgeVersionSerializer(read_only=True)

    class Meta:
        model = KnowledgeContent
        fields = [
            "id",
            "content_type",
            "author",
            "status",
            "show_author_publicly",
            "published_version",
            "pending_version",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields


class KnowledgeBookmarkSerializer(serializers.ModelSerializer):
    content = PublicKnowledgeContentSerializer(read_only=True)

    class Meta:
        model = KnowledgeBookmark
        fields = ["id", "content", "created_at"]
        read_only_fields = fields


class ContentCreateSerializer(serializers.Serializer):
    content_type = serializers.CharField(max_length=20)
    title = serializers.CharField(max_length=255)
    summary = serializers.CharField(required=False, allow_blank=True, default="")
    body = serializers.CharField()
    tag_ids = serializers.ListField(
        child=serializers.UUIDField(), required=False, default=list
    )
    show_author_publicly = serializers.BooleanField(required=False, default=False)


class ContentEditSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    summary = serializers.CharField(required=False, allow_blank=True, default="")
    body = serializers.CharField()
    tag_ids = serializers.ListField(
        child=serializers.UUIDField(), required=False, default=list
    )
    show_author_publicly = serializers.BooleanField(required=False)


class RejectContentSerializer(serializers.Serializer):
    rejection_reason = serializers.CharField(required=False, allow_blank=True, default="")


class TagCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    slug = serializers.CharField(max_length=120, required=False, allow_blank=True, default="")
    description = serializers.CharField(required=False, allow_blank=True, default="")


class TagUpdateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100, required=False)
    description = serializers.CharField(required=False, allow_blank=True)
    is_active = serializers.BooleanField(required=False)
