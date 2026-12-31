import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.tokens import RefreshToken

from common.models import OutboxEvent
from .models import OTPCode, User

OTP_LENGTH = 6
OTP_EXPIRY_MINUTES = 2
OTP_MAX_ATTEMPTS = 5


def _generate_numeric_otp(length: int = OTP_LENGTH) -> str:
    return "".join(str(secrets.randbelow(10)) for _ in range(length))


def request_otp(phone_number: str) -> dict:
    """
    Invalidate previous active OTPs for this phone and issue a new one.
    In DEBUG mode, the plain code is returned to simplify local development.
    """
    now = timezone.now()
    with transaction.atomic():
        OTPCode.objects.filter(
            phone_number=phone_number,
            is_used=False,
        ).update(is_used=True)

        raw_code = _generate_numeric_otp()
        otp = OTPCode.objects.create(
            phone_number=phone_number,
            code_hash=make_password(raw_code),
            expires_at=now + timedelta(minutes=OTP_EXPIRY_MINUTES),
        )

    response = {
        "phone_number": phone_number,
        "expires_in_seconds": OTP_EXPIRY_MINUTES * 60,
    }
    if settings.DEBUG:
        response["debug_code"] = raw_code
    return response


def verify_otp_and_authenticate(phone_number: str, code: str) -> dict:
    """
    Verify the latest active OTP for phone_number, create/fetch the User,
    publish an outbox event for newly registered users, and return JWT tokens.
    """
    otp = (
        OTPCode.objects.filter(phone_number=phone_number, is_used=False)
        .order_by("-created_at")
        .first()
    )
    if not otp or otp.is_expired:
        raise ValidationError({"code": "کد تأیید نامعتبر یا منقضی شده است."})

    if otp.attempts >= OTP_MAX_ATTEMPTS:
        otp.is_used = True
        otp.save(update_fields=["is_used", "updated_at"])
        raise ValidationError({"code": "تعداد تلاش‌های مجاز تمام شده است. دوباره درخواست دهید."})

    if not check_password(code, otp.code_hash):
        otp.attempts += 1
        otp.save(update_fields=["attempts", "updated_at"])
        raise ValidationError({"code": "کد تأیید اشتباه است."})

    with transaction.atomic():
        otp.is_used = True
        otp.save(update_fields=["is_used", "updated_at"])

        user, created = User.objects.get_or_create(
            phone_number=phone_number,
            defaults={"is_phone_verified": True, "is_active": True},
        )
        if not user.is_phone_verified:
            user.is_phone_verified = True
            user.save(update_fields=["is_phone_verified", "updated_at"])

        if user.status != User.Status.ACTIVE or not user.is_active:
            raise ValidationError({"phone_number": "حساب کاربری غیرفعال یا مسدود است."})

        if created:
            OutboxEvent.objects.create(
                event_type="accounts.user_registered",
                source_module="accounts",
                aggregate_id=user.id,
                payload={"user_id": str(user.id), "phone_number": user.phone_number},
            )

    refresh = RefreshToken.for_user(user)
    return {
        "access": str(refresh.access_token),
        "refresh": str(refresh),
        "is_new_user": created,
        "user": user,
    }
