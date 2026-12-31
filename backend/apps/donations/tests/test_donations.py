from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.donations.models import Allocation, Donation, Expense
from apps.donations.services.donations import (
    create_online_donation,
    mark_donation_paid,
    record_off_platform_donation,
)
from apps.donations.services.expenses import record_expense
from common.models import OutboxEvent


class DonationsModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            phone_number="09120000001",
            password="StrongPassword123!",
            first_name="Ali",
            last_name="Ahmadi",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000002",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="User",
        )

    def test_fifo_allocation_and_outbox_events(self):
        now = timezone.now()

        # Two paid donations: d1 (older, 100k), d2 (newer, 200k)
        d1 = record_off_platform_donation(
            recorded_by=self.staff,
            donor=self.user,
            amount_rial=100_000,
            paid_at=now - timedelta(days=2),
        )
        d2 = record_off_platform_donation(
            recorded_by=self.staff,
            donor=self.user,
            amount_rial=200_000,
            paid_at=now - timedelta(days=1),
        )

        # Expense of 150k -> should fully consume d1 (100k) and take 50k from d2
        expense = record_expense(
            recorded_by=self.staff,
            title="Food packages",
            amount_rial=150_000,
            purchased_at=now,
        )

        d1.refresh_from_db()
        d2.refresh_from_db()
        expense.refresh_from_db()

        self.assertEqual(d1.allocated_amount_rial, 100_000)
        self.assertEqual(d2.allocated_amount_rial, 50_000)
        self.assertEqual(expense.allocated_amount_rial, 150_000)
        self.assertEqual(Allocation.objects.count(), 2)

        # Check outbox events created
        self.assertEqual(OutboxEvent.objects.filter(event_type="donations.donation_paid").count(), 2)
        self.assertEqual(OutboxEvent.objects.filter(event_type="donations.expense_recorded").count(), 1)
        self.assertEqual(OutboxEvent.objects.filter(event_type="donations.allocation_created").count(), 2)

    def test_mark_online_donation_paid(self):
        donation = create_online_donation(donor=self.user, amount_rial=75_000)
        self.assertEqual(donation.status, Donation.Status.PENDING)

        paid = mark_donation_paid(
            donation=donation,
            gateway="zarinpal",
            authority="AUTH-12345",
            reference_id="REF-999",
        )
        self.assertEqual(paid.status, Donation.Status.PAID)
        self.assertIsNotNone(paid.paid_at)
        self.assertTrue(
            OutboxEvent.objects.filter(
                event_type="donations.donation_paid",
                aggregate_id=str(donation.id),
            ).exists()
        )

    def test_public_summary_endpoint(self):
        record_off_platform_donation(
            recorded_by=self.staff,
            donor=self.user,
            amount_rial=300_000,
        )
        record_expense(
            recorded_by=self.staff,
            title="School supplies",
            amount_rial=120_000,
            purchased_at=timezone.now(),
        )

        url = reverse("donations:summary")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["total_donations_rial"], 300_000)
        self.assertEqual(response.data["total_expenses_rial"], 120_000)
        self.assertEqual(response.data["total_allocated_rial"], 120_000)
        self.assertEqual(response.data["unallocated_donations_rial"], 180_000)
        self.assertEqual(response.data["unfunded_expenses_rial"], 0)

    def test_my_donations_requires_auth(self):
        url = reverse("donations:my-donations")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.user)
        post_resp = self.client.post(url, {"amount_rial": 50_000, "is_anonymous": True}, format="json")
        self.assertEqual(post_resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(post_resp.data["status"], Donation.Status.PENDING)

        get_resp = self.client.get(url)
        self.assertEqual(get_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(get_resp.data), 1)
