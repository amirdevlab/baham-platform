from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView

from ..models import User
from ..permissions import (
    CanBlockUser,
    CanDeactivateUser,
    CanReactivateUser,
    CanViewAccountHistory,
    CanViewUsers,
)
from ..selectors.account_history import list_user_status_history
from ..selectors.users import get_user_by_id, list_users
from ..serializers import (
    AccountStatusActionSerializer,
    AccountStatusHistorySerializer,
    UserSerializer,
)
from ..services.account_status import change_account_status


class StaffUserListView(APIView):
    permission_classes = [CanViewUsers]

    @extend_schema(responses=UserSerializer(many=True), tags=["Accounts - Staff"])
    def get(self, request):
        users = list_users(
            search=request.query_params.get("search"),
            status=request.query_params.get("status"),
        )
        return Response(UserSerializer(users, many=True).data, status=status.HTTP_200_OK)


class StaffUserDetailView(APIView):
    permission_classes = [CanViewUsers]

    @extend_schema(responses=UserSerializer, tags=["Accounts - Staff"])
    def get(self, request, user_id):
        user = get_user_by_id(user_id)
        if not user:
            raise NotFound("کاربر یافت نشد.")
        return Response(UserSerializer(user).data, status=status.HTTP_200_OK)


class StaffUserHistoryView(APIView):
    permission_classes = [CanViewAccountHistory]

    @extend_schema(responses=AccountStatusHistorySerializer(many=True), tags=["Accounts - Staff"])
    def get(self, request, user_id):
        user = get_user_by_id(user_id)
        if not user:
            raise NotFound("کاربر یافت نشد.")
        history = list_user_status_history(user)
        return Response(AccountStatusHistorySerializer(history, many=True).data, status=status.HTTP_200_OK)


class _StaffStatusActionView(APIView):
    target_status: str = ""

    @extend_schema(request=AccountStatusActionSerializer, responses=UserSerializer, tags=["Accounts - Staff"])
    def post(self, request, user_id):
        target_user = get_user_by_id(user_id)
        if not target_user:
            raise NotFound("کاربر یافت نشد.")
        serializer = AccountStatusActionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        updated_user = change_account_status(
            target_user=target_user,
            new_status=self.target_status,
            changed_by=request.user,
            reason=serializer.validated_data.get("reason", ""),
        )
        return Response(UserSerializer(updated_user).data, status=status.HTTP_200_OK)


class StaffBlockUserView(_StaffStatusActionView):
    permission_classes = [CanBlockUser]
    target_status = User.Status.BLOCKED


class StaffDeactivateUserView(_StaffStatusActionView):
    permission_classes = [CanDeactivateUser]
    target_status = User.Status.DEACTIVATED


class StaffReactivateUserView(_StaffStatusActionView):
    permission_classes = [CanReactivateUser]
    target_status = User.Status.ACTIVE
