from django.db import transaction
from django.utils import timezone

from common.models import OutboxEvent
from ..models import AccountDeletionRequest, AccountStatusHistory, User


def request_account_deletion(*, user: User) -> AccountDeletionRequest:
    now = timezone.now()

    with transaction.atomic():
        deletion_request = AccountDeletionRequest.objects.create(
            user=user,
            status=AccountDeletionRequest.Status.PROCESSING,
            requested_at=now,
            processed_at=now,
        )

        old_status = user.status
        user.status = User.Status.DEACTIVATED
        user.phone_number = None
        user.first_name = "کاربر"
        user.last_name = "حذف‌شده"
        user.set_unusable_password()
        user.save(
            update_fields=[
                "status",
                "phone_number",
                "first_name",
                "last_name",
                "password",
                "updated_at",
            ]
        )

        AccountStatusHistory.objects.create(
            user=user,
            old_status=old_status,
            new_status=User.Status.DEACTIVATED,
            changed_by=None,
            reason="User-initiated account deletion and anonymization",
        )

        deletion_request.status = AccountDeletionRequest.Status.COMPLETED
        deletion_request.completed_at = timezone.now()
        deletion_request.save(update_fields=["status", "completed_at", "updated_at"])

        OutboxEvent.objects.create(
            event_type="accounts.user_deleted",
            source_module="accounts",
            aggregate_id=user.id,
            payload={"user_id": str(user.id), "deletion_request_id": str(deletion_request.id)},
        )

    return deletion_request
