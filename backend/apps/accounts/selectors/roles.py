from django.db.models import QuerySet

from ..models import Role, User, UserRole


def list_active_roles() -> QuerySet[Role]:
    return Role.objects.filter(is_active=True).order_by("code")


def list_user_roles(user: User) -> QuerySet[UserRole]:
    return UserRole.objects.select_related("role").filter(user=user, is_active=True)
