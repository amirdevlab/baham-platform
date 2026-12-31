import re
from rest_framework import serializers

from .models import User

IRAN_PHONE_REGEX = re.compile(r"^09\d{9}$")


def normalize_phone_number(value: str) -> str:
    cleaned = re.sub(r"\s+|-", "", value.strip())
    if cleaned.startswith("+98"):
        cleaned = "0" + cleaned[3:]
    elif cleaned.startswith("98") and len(cleaned) == 12:
        cleaned = "0" + cleaned[2:]
    if not IRAN_PHONE_REGEX.match(cleaned):
        raise serializers.ValidationError("شماره موبایل باید با فرمت معتبر 09XXXXXXXXX وارد شود.")
    return cleaned


class OTPRequestSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)

    def validate_phone_number(self, value: str) -> str:
        return normalize_phone_number(value)


class OTPVerifySerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)
    code = serializers.CharField(min_length=6, max_length=6)

    def validate_phone_number(self, value: str) -> str:
        return normalize_phone_number(value)

    def validate_code(self, value: str) -> str:
        if not value.isdigit():
            raise serializers.ValidationError("کد تأیید فقط باید شامل عدد باشد.")
        return value


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "phone_number",
            "email",
            "full_name",
            "status",
            "is_phone_verified",
            "created_at",
        )
        read_only_fields = ("id", "phone_number", "status", "is_phone_verified", "created_at")
