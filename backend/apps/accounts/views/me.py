from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from ..selectors.roles import list_user_roles
from ..serializers import (
    AssignRoleSerializer,
    PasswordChangeSerializer,
    UserRoleSerializer,
    UserSerializer,
)
from ..services.account_deletion import request_account_deletion
from ..services.password_management import change_password
from ..services.role_management import assign_public_role
from .cookies import clear_auth_cookies


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=UserSerializer, tags=["Accounts - Me"])
    def get(self, request):
        return Response(UserSerializer(request.user).data, status=status.HTTP_200_OK)

    @extend_schema(request=UserSerializer, responses=UserSerializer, tags=["Accounts - Me"])
    def patch(self, request):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)


class MePasswordChangeView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(request=PasswordChangeSerializer, tags=["Accounts - Me"])
    def post(self, request):
        serializer = PasswordChangeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        change_password(
            user=request.user,
            old_password=serializer.validated_data["old_password"],
            new_password=serializer.validated_data["new_password"],
        )
        return Response({"detail": "رمز عبور با موفقیت تغییر کرد."}, status=status.HTTP_200_OK)


class MeRolesView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=UserRoleSerializer(many=True), tags=["Accounts - Me"])
    def get(self, request):
        roles = list_user_roles(request.user)
        return Response(UserRoleSerializer(roles, many=True).data, status=status.HTTP_200_OK)

    @extend_schema(request=AssignRoleSerializer, responses=UserRoleSerializer, tags=["Accounts - Me"])
    def post(self, request):
        serializer = AssignRoleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user_role = assign_public_role(
            user=request.user,
            role_code=serializer.validated_data["role_code"],
            volunteer_profile_data=serializer.validated_data.get("volunteer_profile_data"),
        )
        return Response(UserRoleSerializer(user_role).data, status=status.HTTP_201_CREATED)


class MeDeletionRequestView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(tags=["Accounts - Me"])
    def post(self, request):
        deletion_req = request_account_deletion(user=request.user)
        response = Response(
            {"id": str(deletion_req.id), "status": deletion_req.status},
            status=status.HTTP_200_OK,
        )
        clear_auth_cookies(response)
        return response
