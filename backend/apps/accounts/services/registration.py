from django.db import transaction
from rest_framework.exceptions import ValidationError

from common.models import OutboxEvent
from ..models import PhoneVerification, User
from .phone_verification import normalize_phone_number, verify_and_consume_code


def register_user(
    *,
    phone_number: str,
    code: str,
    first_name: str,
    last_name: str,
    password: str,
) -> User:
    normalized_phone = normalize_phone_number(phone_number)

    if User.objects.filter(phone_number=normalized_phone).exists():
        raise ValidationError({"phone_number": "این شماره موبایل قبلاً ثبت شده است."})

    with transaction.atomic():
        verify_and_consume_code(
            phone_number=normalized_phone,
            code=code,
            purpose=PhoneVerification.Purpose.REGISTRATION,
        )

        user = User.objects.create_user(
            phone_number=normalized_phone,
            password=password,
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            status=User.Status.ACTIVE,
        )

        OutboxEvent.objects.create(
            event_type="accounts.user_registered",
            source_module="accounts",
            aggregate_id=user.id,
            payload={"user_id": str(user.id)},
        )

    return user
