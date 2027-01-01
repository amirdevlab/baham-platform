from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.charity_ecosystem.constants import (
    GeographicAreaType,
    OrganizationStatus,
    OrganizationType,
    RequestStatus,
)
from apps.charity_ecosystem.models import (
    ActivityCategory,
    GeographicArea,
    Organization,
    OrganizationAuditEvent,
    OrganizationRepresentativeAssignment,
    OrganizationStatusHistory,
)


class CharityEcosystemModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.rep = User.objects.create_user(
            phone_number="09120000031",
            password="StrongPassword123!",
            first_name="Ali",
            last_name="Karimi",
        )
        self.rep2 = User.objects.create_user(
            phone_number="09120000032",
            password="StrongPassword123!",
            first_name="Sara",
            last_name="Nouri",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000033",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="CE",
        )
        self.category = ActivityCategory.objects.create(name="Food Relief", is_active=True)
        self.city = GeographicArea.objects.create(
            name="Shiraz", area_type=GeographicAreaType.CITY, is_active=True
        )
        self.district = GeographicArea.objects.create(
            name="District 1",
            area_type=GeographicAreaType.DISTRICT,
            parent=self.city,
            is_active=True,
        )

    def _valid_payload(self, name="Mehr Charity"):
        return {
            "name": name,
            "organization_type": OrganizationType.CHARITY,
            "description": "Supporting families in Shiraz.",
            "registered_address": "Secret street 123",
            "public_address": "Public boulevard 1",
            "internal_phone": "07130000001",
            "public_phone": "07130000002",
            "activity_category_ids": [str(self.category.id)],
            "geographic_area_ids": [str(self.district.id)],
        }

    def test_registration_approval_and_public_privacy(self):
        submit_url = reverse("charity_ecosystem:rep-registration-submit")
        public_list_url = reverse("charity_ecosystem:public-organizations")

        self.client.force_authenticate(user=self.rep)
        resp = self.client.post(submit_url, self._valid_payload(), format="json")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        req_id = resp.data["id"]

        # Duplicate pending registration rejected
        dup = self.client.post(submit_url, self._valid_payload("Other"), format="json")
        self.assertEqual(dup.status_code, status.HTTP_409_CONFLICT)

        # Organization not created yet
        self.assertEqual(Organization.objects.count(), 0)

        # Staff approves registration
        self.client.force_authenticate(user=self.staff)
        approve_url = reverse("charity_ecosystem:staff-registration-approve", args=[req_id])
        app_resp = self.client.post(approve_url, {"note": "Verified"}, format="json")
        self.assertEqual(app_resp.status_code, status.HTTP_200_OK)
        org_id = app_resp.data["id"]

        self.assertEqual(Organization.objects.count(), 1)
        self.assertEqual(
            OrganizationRepresentativeAssignment.objects.filter(
                organization_id=org_id, user=self.rep, ended_at__isnull=True
            ).count(),
            1,
        )
        self.assertTrue(
            OrganizationAuditEvent.objects.filter(event_type="organization.approved").exists()
        )

        # Public endpoint shows only public fields (no registered_address or internal_phone)
        self.client.force_authenticate(user=None)
        pub_resp = self.client.get(public_list_url)
        self.assertEqual(pub_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(pub_resp.data), 1)
        self.assertNotIn("registered_address", pub_resp.data[0])
        self.assertNotIn("internal_phone", pub_resp.data[0])
        self.assertEqual(pub_resp.data[0]["public_phone"], "07130000002")

    def test_correction_representative_change_and_lifecycle(self):
        # Submit & approve initial org
        self.client.force_authenticate(user=self.rep)
        reg = self.client.post(
            reverse("charity_ecosystem:rep-registration-submit"),
            self._valid_payload("Initial Name"),
            format="json",
        )
        self.client.force_authenticate(user=self.staff)
        app_resp = self.client.post(
            reverse("charity_ecosystem:staff-registration-approve", args=[reg.data["id"]]),
            format="json",
        )
        org_id = app_resp.data["id"]

        # Submit correction request as active rep
        self.client.force_authenticate(user=self.rep)
        corr = self.client.post(
            reverse("charity_ecosystem:rep-correction-submit"),
            self._valid_payload("Updated Name"),
            format="json",
        )
        self.assertEqual(corr.status_code, status.HTTP_201_CREATED)
        corr_id = corr.data["id"]

        # Staff approves correction -> org updated to v2
        self.client.force_authenticate(user=self.staff)
        corr_app = self.client.post(
            reverse("charity_ecosystem:staff-correction-approve", args=[corr_id]),
            format="json",
        )
        self.assertEqual(corr_app.status_code, status.HTTP_200_OK)
        self.assertEqual(corr_app.data["name"], "Updated Name")
        self.assertEqual(corr_app.data["version"], 2)

        # Representative change request
        self.client.force_authenticate(user=self.rep)
        ch_resp = self.client.post(
            reverse("charity_ecosystem:rep-change-requests"),
            {"proposed_user_id": str(self.rep2.id)},
            format="json",
        )
        self.assertEqual(ch_resp.status_code, status.HTTP_201_CREATED)
        ch_id = ch_resp.data["id"]

        # Staff approves representative change
        self.client.force_authenticate(user=self.staff)
        ch_app = self.client.post(
            reverse("charity_ecosystem:staff-rep-change-approve", args=[ch_id]),
            format="json",
        )
        self.assertEqual(ch_app.status_code, status.HTTP_200_OK)
        self.assertTrue(
            OrganizationRepresentativeAssignment.objects.filter(
                organization_id=org_id, user=self.rep, ended_at__isnull=False
            ).exists()
        )
        self.assertTrue(
            OrganizationRepresentativeAssignment.objects.filter(
                organization_id=org_id, user=self.rep2, ended_at__isnull=True
            ).exists()
        )

        # Deactivate -> hidden publicly; Archive -> history preserved
        deact = self.client.post(
            reverse("charity_ecosystem:staff-organization-deactivate", args=[org_id]),
            {"reason": "Annual review"},
            format="json",
        )
        self.assertEqual(deact.status_code, status.HTTP_200_OK)
        self.assertEqual(deact.data["status"], OrganizationStatus.DEACTIVATED)

        self.client.force_authenticate(user=None)
        self.assertEqual(len(self.client.get(reverse("charity_ecosystem:public-organizations")).data), 0)

        self.client.force_authenticate(user=self.staff)
        arch = self.client.post(
            reverse("charity_ecosystem:staff-organization-archive", args=[org_id]),
            {"reason": "Closed operations"},
            format="json",
        )
        self.assertEqual(arch.status_code, status.HTTP_200_OK)
        self.assertEqual(OrganizationStatusHistory.objects.filter(organization_id=org_id).count(), 2)
