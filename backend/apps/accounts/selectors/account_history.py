from django.db.models import QuerySet

from ..models import AccountStatusHistory, User


def list_user_status_history(user: User) -> QuerySet[AccountStatusHistory]:
    return AccountStatusHistory.objects.select_related("changed_by").filter(user=user)
