from django.db import transaction
from django.utils import timezone
from rest_framework.exceptions import ValidationError

from ..models import Role, User, UserRole, VolunteerProfile


def assign_public_role(
    *,
    user: User,
    role_code: str,
    volunteer_profile_data: dict | None = None,
) -> UserRole:
    role = Role.objects.filter(code=role_code, is_active=True).first()
    if not role:
        raise ValidationError({"role_code": "نقش انتخاب‌شده نامعتبر یا غیرفعال است."})

    if UserRole.objects.filter(user=user, role=role).exists():
        raise ValidationError({"role_code": "این نقش قبلاً به حساب شما اضافه شده است."})

    if role.code == Role.Code.VOLUNTEER and not volunteer_profile_data:
        raise ValidationError({"volunteer_profile_data": "تکمیل اطلاعات داوطلبی الزامی است."})

    now = timezone.now()
    with transaction.atomic():
        if role.code == Role.Code.VOLUNTEER and volunteer_profile_data is not None:
            VolunteerProfile.objects.update_or_create(
                user=user,
                defaults={"profile_data": volunteer_profile_data},
            )

        user_role = UserRole.objects.create(
            user=user,
            role=role,
            is_active=True,
            assigned_at=now,
            activated_at=now,
        )

    return user_role
