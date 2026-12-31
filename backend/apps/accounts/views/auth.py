from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework_simplejwt.tokens import RefreshToken

from ..models import PhoneVerification
from ..serializers import (
    LoginSerializer,
    PasswordResetConfirmSerializer,
    PasswordResetRequestSerializer,
    RegisterSerializer,
    RequestVerificationSerializer,
    UserSerializer,
    VerifyPhoneSerializer,
)
from ..services.authentication import authenticate_user, logout_user
from ..services.password_management import reset_password_confirm
from ..services.phone_verification import request_verification_code, verify_and_consume_code
from ..services.registration import register_user
from .cookies import REFRESH_COOKIE_NAME, clear_auth_cookies, set_auth_cookies


class RequestVerificationView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=RequestVerificationSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = RequestVerificationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = request_verification_code(
            phone_number=serializer.validated_data["phone_number"],
            purpose=serializer.validated_data["purpose"],
        )
        return Response(result, status=status.HTTP_200_OK)


class ResendCodeView(RequestVerificationView):
    pass


class VerifyPhoneView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=VerifyPhoneSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = VerifyPhoneSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        verify_and_consume_code(
            phone_number=serializer.validated_data["phone_number"],
            code=serializer.validated_data["code"],
            purpose=serializer.validated_data["purpose"],
        )
        return Response({"verified": True}, status=status.HTTP_200_OK)


class RegisterView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=RegisterSerializer, responses=UserSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = register_user(**serializer.validated_data)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=LoginSerializer, responses=UserSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = authenticate_user(**serializer.validated_data)
        response = Response(UserSerializer(result["user"]).data, status=status.HTTP_200_OK)
        set_auth_cookies(response, result["access"], result["refresh"])
        return response


class RefreshTokenView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(tags=["Accounts - Auth"])
    def post(self, request):
        raw_refresh = request.COOKIES.get(REFRESH_COOKIE_NAME) or request.data.get("refresh")
        if not raw_refresh:
            return Response({"detail": "Refresh token required."}, status=status.HTTP_401_UNAUTHORIZED)
        try:
            refresh = RefreshToken(raw_refresh)
            access = str(refresh.access_token)
            response = Response({"detail": "Token refreshed."}, status=status.HTTP_200_OK)
            set_auth_cookies(response, access)
            return response
        except TokenError:
            response = Response({"detail": "Invalid or expired refresh token."}, status=status.HTTP_401_UNAUTHORIZED)
            clear_auth_cookies(response)
            return response


class LogoutView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(tags=["Accounts - Auth"])
    def post(self, request):
        raw_refresh = request.COOKIES.get(REFRESH_COOKIE_NAME) or request.data.get("refresh")
        logout_user(raw_refresh)
        response = Response({"detail": "Logged out."}, status=status.HTTP_200_OK)
        clear_auth_cookies(response)
        return response


class PasswordResetRequestView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=PasswordResetRequestSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = PasswordResetRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = request_verification_code(
            phone_number=serializer.validated_data["phone_number"],
            purpose=PhoneVerification.Purpose.PASSWORD_RESET,
        )
        return Response(result, status=status.HTTP_200_OK)


class PasswordResetConfirmView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=PasswordResetConfirmSerializer, tags=["Accounts - Auth"])
    def post(self, request):
        serializer = PasswordResetConfirmSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        reset_password_confirm(**serializer.validated_data)
        return Response({"detail": "رمز عبور با موفقیت تغییر کرد."}, status=status.HTTP_200_OK)
