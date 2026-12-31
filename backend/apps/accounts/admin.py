from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import (
    AccountDeletionRequest,
    AccountStatusHistory,
    PhoneVerification,
    Role,
    User,
    UserRole,
    VolunteerProfile,
)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("id", "phone_number", "first_name", "last_name", "status", "is_staff", "date_joined")
    list_filter = ("status", "is_staff", "is_superuser")
    search_fields = ("phone_number", "first_name", "last_name")
    ordering = ("-date_joined",)
    readonly_fields = ("id", "date_joined", "last_login", "created_at", "updated_at")
    fieldsets = (
        (None, {"fields": ("id", "phone_number", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name")}),
        ("Status & Permissions", {"fields": ("status", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined", "created_at", "updated_at")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("phone_number", "first_name", "last_name", "password1", "password2", "status", "is_staff"),
            },
        ),
    )


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("code", "name")


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "is_active", "assigned_at", "activated_at")
    list_filter = ("is_active", "role")


@admin.register(PhoneVerification)
class PhoneVerificationAdmin(admin.ModelAdmin):
    list_display = ("phone_number", "purpose", "attempt_count", "expires_at", "consumed_at", "created_at")
    list_filter = ("purpose",)
    search_fields = ("phone_number",)


@admin.register(AccountStatusHistory)
class AccountStatusHistoryAdmin(admin.ModelAdmin):
    list_display = ("user", "old_status", "new_status", "changed_by", "created_at")
    list_filter = ("new_status",)


@admin.register(AccountDeletionRequest)
class AccountDeletionRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "status", "requested_at", "completed_at")
    list_filter = ("status",)


@admin.register(VolunteerProfile)
class VolunteerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "created_at", "updated_at")
