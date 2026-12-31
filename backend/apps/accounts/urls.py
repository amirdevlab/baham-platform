from django.urls import path

from .views.auth import (
    LoginView,
    LogoutView,
    PasswordResetConfirmView,
    PasswordResetRequestView,
    RefreshTokenView,
    RegisterView,
    RequestVerificationView,
    ResendCodeView,
    VerifyPhoneView,
)
from .views.me import MeDeletionRequestView, MePasswordChangeView, MeRolesView, MeView
from .views.staff import (
    StaffBlockUserView,
    StaffDeactivateUserView,
    StaffReactivateUserView,
    StaffUserDetailView,
    StaffUserHistoryView,
    StaffUserListView,
)

app_name = "accounts"

urlpatterns = [
    # Authentication and Registration
    path("auth/register/", RegisterView.as_view(), name="auth-register"),
    path("auth/request-verification/", RequestVerificationView.as_view(), name="auth-request-verification"),
    path("auth/verify-phone/", VerifyPhoneView.as_view(), name="auth-verify-phone"),
    path("auth/resend-code/", ResendCodeView.as_view(), name="auth-resend-code"),
    path("auth/login/", LoginView.as_view(), name="auth-login"),
    path("auth/refresh/", RefreshTokenView.as_view(), name="auth-refresh"),
    path("auth/logout/", LogoutView.as_view(), name="auth-logout"),
    path("auth/password/reset/request/", PasswordResetRequestView.as_view(), name="password-reset-request"),
    path("auth/password/reset/confirm/", PasswordResetConfirmView.as_view(), name="password-reset-confirm"),
    # Account Management (Me)
    path("me/", MeView.as_view(), name="me"),
    path("me/password/change/", MePasswordChangeView.as_view(), name="me-password-change"),
    path("me/roles/", MeRolesView.as_view(), name="me-roles"),
    path("me/deletion-requests/", MeDeletionRequestView.as_view(), name="me-deletion-requests"),
    # Staff Account Management
    path("staff/users/", StaffUserListView.as_view(), name="staff-users-list"),
    path("staff/users/<uuid:user_id>/", StaffUserDetailView.as_view(), name="staff-users-detail"),
    path("staff/users/<uuid:user_id>/history/", StaffUserHistoryView.as_view(), name="staff-users-history"),
    path("staff/users/<uuid:user_id>/block/", StaffBlockUserView.as_view(), name="staff-users-block"),
    path("staff/users/<uuid:user_id>/deactivate/", StaffDeactivateUserView.as_view(), name="staff-users-deactivate"),
    path("staff/users/<uuid:user_id>/reactivate/", StaffReactivateUserView.as_view(), name="staff-users-reactivate"),
]
