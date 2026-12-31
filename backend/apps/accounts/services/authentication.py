from django.contrib.auth import authenticate
from django.utils import timezone
from rest_framework.exceptions import AuthenticationFailed, PermissionDenied
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from ..models import User
from .phone_verification import normalize_phone_number


def authenticate_user(*, phone_number: str, password: str) -> dict:
    normalized_phone = normalize_phone_number(phone_number)

    user = User.objects.filter(phone_number=normalized_phone).first()
    if user and user.status != User.Status.ACTIVE:
        raise PermissionDenied("حساب کاربری غیرفعال یا مسدود است.")

    authenticated_user = authenticate(username=normalized_phone, password=password)
    if not authenticated_user:
        raise AuthenticationFailed("شماره موبایل یا رمز عبور اشتباه است.")

    authenticated_user.last_login = timezone.now()
    authenticated_user.save(update_fields=["last_login", "updated_at"])

    refresh = RefreshToken.for_user(authenticated_user)
    return {
        "user": authenticated_user,
        "access": str(refresh.access_token),
        "refresh": str(refresh),
    }


def logout_user(refresh_token: str | None) -> None:
    if not refresh_token:
        return
    try:
        token = RefreshToken(refresh_token)
        token.blacklist()
    except TokenError:
        pass
