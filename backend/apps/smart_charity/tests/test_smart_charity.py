from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.smart_charity.models import AssistanceRequest, SmartMatchingRule
from apps.smart_charity.services import (
    calculate_priority_score,
    create_assistance_request,
    review_assistance_request,
)
from common.models import OutboxEvent


class SmartCharityModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            phone_number="09120000011",
            password="StrongPassword123!",
            first_name="Sara",
            last_name="Karimi",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000012",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="User",
        )

    def test_priority_score_and_outbox_event(self):
        SmartMatchingRule.objects.create(
            code="urgency_weight",
            name="Urgency Weight",
            weight=Decimal("1.50"),
            is_active=True,
        )
        score = calculate_priority_score(
            urgency=AssistanceRequest.Urgency.HIGH,
            category=AssistanceRequest.Category.MEDICAL,
        )
        # (50 * 1.50) + (18 * 1.00) = 93.00
        self.assertEqual(score, Decimal("93.00"))

        req_obj = create_assistance_request(
            requester=self.user,
            title="Medical surgery support",
            description="Urgent need for surgery costs.",
            category=AssistanceRequest.Category.MEDICAL,
            urgency=AssistanceRequest.Urgency.HIGH,
            requested_amount_rial=50_000_000,
        )
        self.assertEqual(req_obj.priority_score, Decimal("93.00"))
        self.assertEqual(req_obj.status, AssistanceRequest.Status.PENDING)
        self.assertTrue(
            OutboxEvent.objects.filter(
                event_type="smart_charity.request_created",
                source_module="smart_charity",
                aggregate_id=req_obj.id,
            ).exists()
        )

    def test_review_request_and_public_visibility(self):
        req_obj = create_assistance_request(
            requester=self.user,
            title="School books",
            description="Need textbooks for students.",
            category=AssistanceRequest.Category.EDUCATION,
            urgency=AssistanceRequest.Urgency.MEDIUM,
            requested_amount_rial=2_000_000,
        )

        # Before approval -> not visible on public endpoint
        public_url = reverse("smart_charity:public-requests")
        resp_before = self.client.get(public_url)
        self.assertEqual(resp_before.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resp_before.data), 0)

        # Staff approves
        updated = review_assistance_request(
            request_obj=req_obj,
            reviewed_by=self.staff,
            new_status=AssistanceRequest.Status.APPROVED,
            review_note="Verified by committee.",
        )
        self.assertEqual(updated.status, AssistanceRequest.Status.APPROVED)
        self.assertIsNotNone(updated.reviewed_at)
        self.assertTrue(
            OutboxEvent.objects.filter(
                event_type="smart_charity.request_approved",
                source_module="smart_charity",
                aggregate_id=req_obj.id,
            ).exists()
        )

        # After approval -> visible on public endpoint
        resp_after = self.client.get(public_url)
        self.assertEqual(resp_after.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resp_after.data), 1)
        self.assertEqual(resp_after.data[0]["remaining_amount_rial"], 2_000_000)

    def test_my_requests_and_staff_review_api(self):
        my_url = reverse("smart_charity:my-requests")
        self.assertEqual(self.client.get(my_url).status_code, status.HTTP_401_UNAUTHORIZED)

        self.client.force_authenticate(user=self.user)
        post_resp = self.client.post(
            my_url,
            {
                "title": "Emergency rent help",
                "description": "Short-term housing support.",
                "category": AssistanceRequest.Category.HOUSING,
                "urgency": AssistanceRequest.Urgency.CRITICAL,
                "requested_amount_rial": 15_000_000,
            },
            format="json",
        )
        self.assertEqual(post_resp.status_code, status.HTTP_201_CREATED)
        req_id = post_resp.data["id"]

        # Normal user cannot access staff endpoints
        staff_url = reverse("smart_charity:staff-requests")
        self.assertEqual(self.client.get(staff_url).status_code, status.HTTP_403_FORBIDDEN)

        # Admin can list and review
        self.client.force_authenticate(user=self.staff)
        list_resp = self.client.get(staff_url)
        self.assertEqual(list_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(list_resp.data), 1)

        review_url = reverse("smart_charity:staff-review-request", args=[req_id])
        review_resp = self.client.post(
            review_url,
            {"status": AssistanceRequest.Status.APPROVED, "review_note": "Approved"},
            format="json",
        )
        self.assertEqual(review_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(review_resp.data["status"], AssistanceRequest.Status.APPROVED)
