import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.hashers import check_password, make_password
from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from common.models import OutboxEvent
from ..models import PhoneVerification

VERIFICATION_CODE_LENGTH = 6
VERIFICATION_EXPIRY_MINUTES = 2
VERIFICATION_MAX_ATTEMPTS = 5


def _generate_numeric_code(length: int = VERIFICATION_CODE_LENGTH) -> str:
    return "".join(str(secrets.randbelow(10)) for _ in range(length))


def normalize_phone_number(phone_number: str) -> str:
    cleaned = phone_number.strip().replace(" ", "").replace("-", "")
    if cleaned.startswith("0098"):
        cleaned = "+98" + cleaned[4:]
    elif cleaned.startswith("09") and len(cleaned) == 11:
        cleaned = "+98" + cleaned[1:]
    elif cleaned.startswith("9") and len(cleaned) == 10:
        cleaned = "+98" + cleaned
    return cleaned


def request_verification_code(phone_number: str, purpose: str) -> dict:
    """
    Create a hashed single-use verification challenge bound to a specific purpose.
    Enqueues an outbox event for SMS delivery outside the database transaction.
    """
    normalized_phone = normalize_phone_number(phone_number)
    now = timezone.now()
    raw_code = _generate_numeric_code()

    with transaction.atomic():
        PhoneVerification.objects.filter(
            phone_number=normalized_phone,
            purpose=purpose,
            consumed_at__isnull=True,
        ).update(consumed_at=now)

        verification = PhoneVerification.objects.create(
            phone_number=normalized_phone,
            purpose=purpose,
            code_hash=make_password(raw_code),
            expires_at=now + timedelta(minutes=VERIFICATION_EXPIRY_MINUTES),
        )

        OutboxEvent.objects.create(
            event_type="accounts.phone_verification_requested",
            source_module="accounts",
            aggregate_id=verification.id,
            payload={
                "phone_number": normalized_phone,
                "purpose": purpose,
                "verification_id": str(verification.id),
            },
        )

    result = {
        "phone_number": normalized_phone,
        "purpose": purpose,
        "expires_in_seconds": VERIFICATION_EXPIRY_MINUTES * 60,
    }
    if settings.DEBUG:
        result["debug_code"] = raw_code
    return result


def verify_and_consume_code(phone_number: str, code: str, purpose: str) -> PhoneVerification:
    """
    Verify an active code for the exact phone_number and purpose, then consume it.
    """
    normalized_phone = normalize_phone_number(phone_number)
    now = timezone.now()

    with transaction.atomic():
        verification = (
            PhoneVerification.objects.select_for_update()
            .filter(
                phone_number=normalized_phone,
                purpose=purpose,
                consumed_at__isnull=True,
            )
            .order_by("-created_at")
            .first()
        )
        if not verification or verification.is_expired:
            raise ValidationError({"code": "کد تأیید نامعتبر یا منقضی شده است."})

        if verification.attempt_count >= VERIFICATION_MAX_ATTEMPTS:
            verification.consumed_at = now
            verification.save(update_fields=["consumed_at", "updated_at"])
            raise ValidationError({"code": "تعداد تلاش‌های مجاز تمام شده است."})

        if not check_password(code, verification.code_hash):
            verification.attempt_count += 1
            verification.save(update_fields=["attempt_count", "updated_at"])
            raise ValidationError({"code": "کد تأیید اشتباه است."})

        verification.consumed_at = now
        verification.save(update_fields=["consumed_at", "updated_at"])

    return verification
