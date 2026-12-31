from django.db import transaction
from rest_framework.exceptions import ValidationError

from ..models import AccountStatusHistory, User


def change_account_status(
    *,
    target_user: User,
    new_status: str,
    changed_by: User,
    reason: str = "",
) -> User:
    if new_status not in User.Status.values:
        raise ValidationError({"status": "وضعیت نامعتبر است."})

    if target_user.status == new_status:
        raise ValidationError({"status": "حساب کاربری هم‌اکنون در این وضعیت است."})

    with transaction.atomic():
        old_status = target_user.status
        target_user.status = new_status
        target_user.save(update_fields=["status", "updated_at"])

        AccountStatusHistory.objects.create(
            user=target_user,
            old_status=old_status,
            new_status=new_status,
            changed_by=changed_by,
            reason=reason.strip(),
        )

    return target_user
