from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import OTPRequestSerializer, OTPVerifySerializer, UserSerializer
from .services import request_otp, verify_otp_and_authenticate


class OTPRequestView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=OTPRequestSerializer, tags=["Accounts"])
    def post(self, request):
        serializer = OTPRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = request_otp(serializer.validated_data["phone_number"])
        return Response(result, status=status.HTTP_200_OK)


class OTPVerifyView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(request=OTPVerifySerializer, tags=["Accounts"])
    def post(self, request):
        serializer = OTPVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = verify_otp_and_authenticate(
            phone_number=serializer.validated_data["phone_number"],
            code=serializer.validated_data["code"],
        )
        return Response(
            {
                "access": result["access"],
                "refresh": result["refresh"],
                "is_new_user": result["is_new_user"],
                "user": UserSerializer(result["user"]).data,
            },
            status=status.HTTP_200_OK,
        )


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=UserSerializer, tags=["Accounts"])
    def get(self, request):
        return Response(UserSerializer(request.user).data, status=status.HTTP_200_OK)

    @extend_schema(request=UserSerializer, responses=UserSerializer, tags=["Accounts"])
    def patch(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)
