from rest_framework.permissions import BasePermission


class CanViewUsers(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.has_perm("accounts.view_user")
        )


class CanBlockUser(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.has_perm("accounts.block_user")
        )


class CanDeactivateUser(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.has_perm("accounts.deactivate_user")
        )


class CanReactivateUser(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.has_perm("accounts.reactivate_user")
        )


class CanViewAccountHistory(BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.has_perm("accounts.view_account_history")
        )
