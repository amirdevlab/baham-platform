from django.db import transaction
from django.utils import timezone

from apps.donations.models import Donation, PaymentTransaction
from common.models import OutboxEvent
from .allocation import run_fifo_allocation


@transaction.atomic
def create_online_donation(
    *,
    donor=None,
    amount_rial: int,
    is_anonymous: bool = False,
    description: str = "",
) -> Donation:
    if amount_rial <= 0:
        raise ValueError("Amount must be greater than zero.")

    return Donation.objects.create(
        donor=donor,
        source=Donation.Source.ONLINE,
        status=Donation.Status.PENDING,
        amount_rial=amount_rial,
        is_anonymous=is_anonymous,
        description=description,
    )


@transaction.atomic
def mark_donation_paid(
    *,
    donation: Donation,
    gateway: str,
    authority: str,
    reference_id: str = "",
    raw_response: dict | None = None,
) -> Donation:
    if donation.status == Donation.Status.PAID:
        return donation

    now = timezone.now()
    PaymentTransaction.objects.create(
        donation=donation,
        gateway=gateway,
        authority=authority,
        reference_id=reference_id,
        amount_rial=donation.amount_rial,
        status=PaymentTransaction.Status.SUCCEEDED,
        raw_response=raw_response or {},
        verified_at=now,
    )

    donation.status = Donation.Status.PAID
    donation.paid_at = now
    donation.save(update_fields=["status", "paid_at", "updated_at"])

    OutboxEvent.objects.create(
        event_type="donations.donation_paid",
        source_module="donations",
        aggregate_id=donation.id,
        payload={
            "donation_id": str(donation.id),
            "donor_id": str(donation.donor_id) if donation.donor_id else None,
            "source": donation.source,
            "amount_rial": donation.amount_rial,
            "is_anonymous": donation.is_anonymous,
        },
    )

    run_fifo_allocation()
    donation.refresh_from_db()
    return donation


@transaction.atomic
def record_off_platform_donation(
    *,
    recorded_by,
    amount_rial: int,
    paid_at=None,
    donor=None,
    is_anonymous: bool = False,
    description: str = "",
) -> Donation:
    if amount_rial <= 0:
        raise ValueError("Amount must be greater than zero.")

    donation = Donation.objects.create(
        donor=donor,
        source=Donation.Source.OFF_PLATFORM,
        status=Donation.Status.PAID,
        amount_rial=amount_rial,
        is_anonymous=is_anonymous,
        description=description,
        paid_at=paid_at or timezone.now(),
        recorded_by=recorded_by,
    )

    OutboxEvent.objects.create(
        event_type="donations.donation_paid",
        source_module="donations",
        aggregate_id=donation.id,
        payload={
            "donation_id": str(donation.id),
            "donor_id": str(donation.donor_id) if donation.donor_id else None,
            "source": donation.source,
            "amount_rial": donation.amount_rial,
            "is_anonymous": donation.is_anonymous,
        },
    )

    run_fifo_allocation()
    donation.refresh_from_db()
    return donation
