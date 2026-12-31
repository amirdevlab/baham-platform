from datetime import timedelta

from django.test import override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from common.models import OutboxEvent
from .models import OTPCode, User
from .services import OTP_MAX_ATTEMPTS


@override_settings(DEBUG=True)
class AccountsOTPAuthTests(APITestCase):
    def setUp(self):
        self.otp_request_url = reverse("accounts:otp-request")
        self.otp_verify_url = reverse("accounts:otp-verify")
        self.me_url = reverse("accounts:me")
        self.phone_number = "09123456789"

    def _request_otp_and_get_code(self, phone: str | None = None) -> str:
        response = self.client.post(
            self.otp_request_url,
            {"phone_number": phone or self.phone_number},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("debug_code", response.data)
        return response.data["debug_code"]

    def test_otp_request_normalizes_iran_phone_number(self):
        response = self.client.post(
            self.otp_request_url,
            {"phone_number": "+98 912-345-6789"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["phone_number"], self.phone_number)
        self.assertEqual(OTPCode.objects.filter(phone_number=self.phone_number, is_used=False).count(), 1)

    def test_otp_request_rejects_invalid_phone_number(self):
        response = self.client.post(
            self.otp_request_url,
            {"phone_number": "12345"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("phone_number", response.data)

    def test_otp_request_invalidates_previous_active_code(self):
        self._request_otp_and_get_code()
        self._request_otp_and_get_code()

        self.assertEqual(OTPCode.objects.filter(phone_number=self.phone_number, is_used=False).count(), 1)
        self.assertEqual(OTPCode.objects.filter(phone_number=self.phone_number, is_used=True).count(), 1)

    def test_otp_verify_creates_user_outbox_event_and_returns_tokens(self):
        code = self._request_otp_and_get_code()

        response = self.client.post(
            self.otp_verify_url,
            {"phone_number": self.phone_number, "code": code},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data["is_new_user"])
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertEqual(response.data["user"]["phone_number"], self.phone_number)

        user = User.objects.get(phone_number=self.phone_number)
        self.assertTrue(user.is_phone_verified)
        self.assertTrue(
            OutboxEvent.objects.filter(
                event_type="accounts.user_registered",
                source_module="accounts",
                aggregate_id=user.id,
            ).exists()
        )

    def test_otp_verify_wrong_code_increments_attempts_and_locks(self):
        valid_code = self._request_otp_and_get_code()
        wrong_code = "000000" if valid_code != "000000" else "111111"

        for _ in range(OTP_MAX_ATTEMPTS):
            response = self.client.post(
                self.otp_verify_url,
                {"phone_number": self.phone_number, "code": wrong_code},
                format="json",
            )
            self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        # Next attempt should fail and mark OTP as used even with the valid code
        locked_response = self.client.post(
            self.otp_verify_url,
            {"phone_number": self.phone_number, "code": valid_code},
            format="json",
        )
        self.assertEqual(locked_response.status_code, status.HTTP_400_BAD_REQUEST)

        otp = OTPCode.objects.filter(phone_number=self.phone_number).first()
        self.assertTrue(otp.is_used)
        self.assertEqual(otp.attempts, OTP_MAX_ATTEMPTS)

    def test_otp_verify_rejects_expired_code(self):
        code = self._request_otp_and_get_code()
        OTPCode.objects.filter(phone_number=self.phone_number).update(
            expires_at=timezone.now() - timedelta(seconds=1)
        )

        response = self.client.post(
            self.otp_verify_url,
            {"phone_number": self.phone_number, "code": code},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_me_endpoint_requires_authentication(self):
        response = self.client.get(self.me_url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_me_endpoint_returns_authenticated_user(self):
        code = self._request_otp_and_get_code()
        verify_response = self.client.post(
            self.otp_verify_url,
            {"phone_number": self.phone_number, "code": code},
            format="json",
        )
        access_token = verify_response.data["access"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")
        response = self.client.get(self.me_url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["phone_number"], self.phone_number)
        self.assertTrue(response.data["is_phone_verified"])
