from django.contrib.auth.models import Permission
from django.test import override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.accounts.models import (
    AccountDeletionRequest,
    AccountStatusHistory,
    PhoneVerification,
    Role,
    User,
)
from apps.accounts.services.phone_verification import request_verification_code


class AccountsAPITests(APITestCase):
    def setUp(self):
        self.phone = "09123456789"
        self.normalized_phone = "+989123456789"
        self.password = "StrongPass123!"

    def test_initial_roles_seeded(self):
        codes = set(Role.objects.values_list("code", flat=True))
        self.assertTrue({"donor", "volunteer", "organization_representative"}.issubset(codes))

    @override_settings(DEBUG=True)
    def test_register_and_login_flow_with_cookies(self):
        verification = request_verification_code(
            phone_number=self.phone,
            purpose=PhoneVerification.Purpose.REGISTRATION,
        )
        code = verification["debug_code"]

        register_url = reverse("accounts:auth-register")
        response = self.client.post(
            register_url,
            {
                "phone_number": self.phone,
                "code": code,
                "first_name": "Amir",
                "last_name": "Mohammadi",
                "password": self.password,
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["phone_number"], self.normalized_phone)

        login_url = reverse("accounts:auth-login")
        login_res = self.client.post(
            login_url,
            {"phone_number": self.phone, "password": self.password},
            format="json",
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        self.assertIn("access_token", login_res.cookies)
        self.assertIn("refresh_token", login_res.cookies)

    def test_assign_donor_and_volunteer_roles(self):
        user = User.objects.create_user(
            phone_number=self.normalized_phone,
            password=self.password,
            first_name="Amir",
            last_name="Mohammadi",
        )
        self.client.force_authenticate(user=user)

        roles_url = reverse("accounts:me-roles")
        donor_res = self.client.post(roles_url, {"role_code": "donor"}, format="json")
        self.assertEqual(donor_res.status_code, status.HTTP_201_CREATED)

        volunteer_fail = self.client.post(roles_url, {"role_code": "volunteer"}, format="json")
        self.assertEqual(volunteer_fail.status_code, status.HTTP_400_BAD_REQUEST)

        volunteer_ok = self.client.post(
            roles_url,
            {"role_code": "volunteer", "volunteer_profile_data": {"skills": ["python"]}},
            format="json",
        )
        self.assertEqual(volunteer_ok.status_code, status.HTTP_201_CREATED)

    def test_staff_block_and_history(self):
        staff = User.objects.create_user(
            phone_number="+989111111111",
            password=self.password,
            first_name="Staff",
            last_name="User",
            is_staff=True,
        )
        perm_block = Permission.objects.get(codename="block_user")
        perm_hist = Permission.objects.get(codename="view_account_history")
        staff.user_permissions.add(perm_block, perm_hist)

        target = User.objects.create_user(
            phone_number=self.normalized_phone,
            password=self.password,
            first_name="Target",
            last_name="User",
        )

        self.client.force_authenticate(user=staff)
        block_url = reverse("accounts:staff-users-block", kwargs={"user_id": target.id})
        res = self.client.post(block_url, {"reason": "Policy violation"}, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        target.refresh_from_db()
        self.assertEqual(target.status, User.Status.BLOCKED)
        self.assertFalse(target.is_active)
        self.assertEqual(AccountStatusHistory.objects.filter(user=target).count(), 1)

    def test_account_deletion_anonymizes_user(self):
        user = User.objects.create_user(
            phone_number=self.normalized_phone,
            password=self.password,
            first_name="Amir",
            last_name="Mohammadi",
        )
        self.client.force_authenticate(user=user)

        del_url = reverse("accounts:me-deletion-requests")
        res = self.client.post(del_url, format="json")
        self.assertEqual(res.status_code, status.HTTP_200_OK)

        user.refresh_from_db()
        self.assertIsNone(user.phone_number)
        self.assertEqual(user.status, User.Status.DEACTIVATED)
        self.assertEqual(
            AccountDeletionRequest.objects.filter(
                user=user, status=AccountDeletionRequest.Status.COMPLETED
            ).count(),
            1,
        )
