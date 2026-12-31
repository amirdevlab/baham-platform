from rest_framework import serializers

from ..models import AccountStatusHistory, Role, User, UserRole


class UserSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "phone_number",
            "first_name",
            "last_name",
            "full_name",
            "status",
            "date_joined",
            "last_login",
        ]
        read_only_fields = ["id", "phone_number", "status", "date_joined", "last_login"]


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "code", "name", "description"]


class UserRoleSerializer(serializers.ModelSerializer):
    role = RoleSerializer(read_only=True)

    class Meta:
        model = UserRole
        fields = ["id", "role", "is_active", "assigned_at", "activated_at"]


class AssignRoleSerializer(serializers.Serializer):
    role_code = serializers.SlugField(max_length=50)
    volunteer_profile_data = serializers.JSONField(required=False)


class AccountStatusActionSerializer(serializers.Serializer):
    reason = serializers.CharField(required=False, allow_blank=True, default="")


class AccountStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_id = serializers.UUIDField(source="changed_by.id", read_only=True, allow_null=True)

    class Meta:
        model = AccountStatusHistory
        fields = [
            "id",
            "old_status",
            "new_status",
            "changed_by_id",
            "reason",
            "created_at",
        ]
