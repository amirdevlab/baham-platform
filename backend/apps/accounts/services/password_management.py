from django.db import transaction
from rest_framework.exceptions import ValidationError

from ..models import PhoneVerification, User
from .phone_verification import normalize_phone_number, verify_and_consume_code


def change_password(*, user: User, old_password: str, new_password: str) -> None:
    if not user.check_password(old_password):
        raise ValidationError({"old_password": "رمز عبور فعلی اشتباه است."})

    user.set_password(new_password)
    user.save(update_fields=["password", "updated_at"])


def reset_password_confirm(*, phone_number: str, code: str, new_password: str) -> None:
    normalized_phone = normalize_phone_number(phone_number)

    with transaction.atomic():
        verify_and_consume_code(
            phone_number=normalized_phone,
            code=code,
            purpose=PhoneVerification.Purpose.PASSWORD_RESET,
        )

        user = User.objects.filter(phone_number=normalized_phone).first()
        if not user:
            raise ValidationError({"phone_number": "حساب کاربری یافت نشد."})

        user.set_password(new_password)
        user.save(update_fields=["password", "updated_at"])
