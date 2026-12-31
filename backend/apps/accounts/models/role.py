from django.db import models
from django.utils import timezone

from common.models import TimeStampedUUIDModel
from .user import User


class Role(TimeStampedUUIDModel):
    class Code(models.TextChoices):
        DONOR = "donor", "Donor"
        VOLUNTEER = "volunteer", "Volunteer"
        ORGANIZATION_REPRESENTATIVE = "organization_representative", "Organization Representative"

    code = models.SlugField(max_length=50, unique=True, db_index=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, default="")
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "accounts_roles"
        verbose_name = "Role"
        verbose_name_plural = "Roles"

    def __str__(self) -> str:
        return f"{self.name} ({self.code})"


class UserRole(TimeStampedUUIDModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_roles")
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="assigned_users")
    is_active = models.BooleanField(default=True)
    assigned_at = models.DateTimeField(default=timezone.now)
    activated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "accounts_user_roles"
        constraints = [
            models.UniqueConstraint(fields=["user", "role"], name="unique_user_role"),
        ]

    def __str__(self) -> str:
        return f"{self.user} -> {self.role.code}"
