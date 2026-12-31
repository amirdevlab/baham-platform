from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import Role, User, UserRole


class UserRoleInline(admin.TabularInline):
    model = UserRole
    extra = 1
    autocomplete_fields = ("role",)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        "phone_number",
        "full_name",
        "status",
        "is_phone_verified",
        "is_staff",
        "is_active",
        "created_at",
    )
    list_filter = ("status", "is_phone_verified", "is_staff", "is_active")
    search_fields = ("phone_number", "email", "full_name")
    ordering = ("-created_at",)
    readonly_fields = ("id", "created_at", "updated_at", "last_login", "deleted_at")
    inlines = (UserRoleInline,)

    fieldsets = (
        (None, {"fields": ("id", "phone_number", "password")}),
        ("Personal Info", {"fields": ("full_name", "email")}),
        ("Status & Verification", {"fields": ("status", "is_phone_verified", "deleted_at")}),
        (
            "Permissions",
            {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")},
        ),
        ("Important Dates", {"fields": ("last_login", "created_at", "updated_at")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("phone_number", "full_name", "password1", "password2", "is_staff", "is_active"),
            },
        ),
    )


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("code", "title")
    readonly_fields = ("id", "created_at", "updated_at")


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "is_active", "created_at")
    list_filter = ("is_active", "role")
    search_fields = ("user__phone_number", "role__code", "role__title")
    autocomplete_fields = ("user", "role")
    readonly_fields = ("id", "created_at", "updated_at")
