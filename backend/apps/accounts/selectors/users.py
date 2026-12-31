from django.db.models import Q, QuerySet

from ..models import User


def list_users(*, search: str | None = None, status: str | None = None) -> QuerySet[User]:
    queryset = User.objects.all().order_by("-date_joined")
    if status:
        queryset = queryset.filter(status=status)
    if search:
        queryset = queryset.filter(
            Q(phone_number__icontains=search)
            | Q(first_name__icontains=search)
            | Q(last_name__icontains=search)
        )
    return queryset


def get_user_by_id(user_id) -> User | None:
    return User.objects.filter(id=user_id).first()
