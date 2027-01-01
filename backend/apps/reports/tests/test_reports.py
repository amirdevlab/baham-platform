from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.charity_ecosystem.constants import OrganizationStatus, OrganizationType
from apps.charity_ecosystem.models import (
    Organization,
    OrganizationRepresentativeAssignment,
)
from apps.reports.constants import AudienceType, ReportType, Visibility
from apps.reports.models import (
    AnnouncementRead,
    AutomaticStatisticDefinition,
    ReportsAuditEvent,
)


class ReportsModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            phone_number="09120000051",
            password="StrongPassword123!",
            first_name="Reza",
            last_name="Ahmadi",
        )
        self.rep = User.objects.create_user(
            phone_number="09120000052",
            password="StrongPassword123!",
            first_name="Neda",
            last_name="Moradi",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000053",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="Reports",
        )
        self.org = Organization.objects.create(
            name="Hope Foundation",
            organization_type=OrganizationType.CHARITY,
            description="Charity org",
            registered_address="Addr 1",
            internal_phone="07130000010",
            status=OrganizationStatus.ACTIVE,
        )
        OrganizationRepresentativeAssignment.objects.create(
            organization=self.org,
            user=self.rep,
            started_at=timezone.now(),
            assigned_by=self.staff,
        )

    def test_announcements_audience_and_read_tracking(self):
        staff_ann_url = reverse("reports:staff-announcements")
        public_ann_url = reverse("reports:public-announcements")
        my_ann_url = reverse("reports:my-announcements")

        # Staff creates public and org-restricted announcements
        self.client.force_authenticate(user=self.staff)
        pub_resp = self.client.post(
            staff_ann_url,
            {
                "title": "Public News",
                "content": "Visible to everyone.",
                "visibility": Visibility.PUBLIC,
            },
            format="json",
        )
        self.assertEqual(pub_resp.status_code, status.HTTP_201_CREATED)

        res_resp = self.client.post(
            staff_ann_url,
            {
                "title": "Org Notice",
                "content": "Only for Hope Foundation rep.",
                "visibility": Visibility.RESTRICTED,
                "audience_rules": [
                    {
                        "audience_type": AudienceType.SPECIFIC_ORGANIZATION,
                        "organization_id": str(self.org.id),
                    }
                ],
            },
            format="json",
        )
        self.assertEqual(res_resp.status_code, status.HTTP_201_CREATED)
        restricted_id = res_resp.data["id"]

        # Anonymous sees only public announcement
        self.client.force_authenticate(user=None)
        pub_list = self.client.get(public_ann_url)
        self.assertEqual(len(pub_list.data), 1)
        self.assertEqual(pub_list.data[0]["title"], "Public News")

        # Regular user sees no restricted announcement and cannot mark it read
        self.client.force_authenticate(user=self.user)
        self.assertEqual(len(self.client.get(my_ann_url).data), 0)
        read_url = reverse("reports:announcement-mark-read", args=[restricted_id])
        self.assertEqual(self.client.post(read_url).status_code, status.HTTP_403_FORBIDDEN)

        # Active org rep sees restricted announcement and marks it read
        self.client.force_authenticate(user=self.rep)
        rep_list = self.client.get(my_ann_url)
        self.assertEqual(len(rep_list.data), 1)
        self.assertEqual(rep_list.data[0]["title"], "Org Notice")
        self.assertEqual(self.client.post(read_url).status_code, status.HTTP_200_OK)
        self.assertTrue(
            AnnouncementRead.objects.filter(
                announcement_id=restricted_id, user=self.rep
            ).exists()
        )

    def test_report_versioning_statistics_and_soft_delete(self):
        # Create report v1
        self.client.force_authenticate(user=self.staff)
        rep_resp = self.client.post(
            reverse("reports:staff-reports"),
            {
                "report_type": ReportType.FINANCIAL,
                "title": "Q1 Financial Report",
                "data": {"total_donations": "1000000", "total_expenses": "400000"},
                "description": "Initial Q1 figures",
                "visibility": Visibility.PUBLIC,
            },
            format="json",
        )
        self.assertEqual(rep_resp.status_code, status.HTTP_201_CREATED)
        report_id = rep_resp.data["id"]
        self.assertEqual(rep_resp.data["current_version"]["version_number"], 1)

        # Update report -> creates v2, preserves v1
        detail_url = reverse("reports:staff-report-detail", args=[report_id])
        upd_resp = self.client.patch(
            detail_url,
            {
                "title": "Q1 Financial Report (Revised)",
                "data": {"total_donations": "1200000", "total_expenses": "450000"},
                "description": "Updated figures",
            },
            format="json",
        )
        self.assertEqual(upd_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(upd_resp.data["current_version"]["version_number"], 2)

        versions_resp = self.client.get(reverse("reports:staff-report-versions", args=[report_id]))
        self.assertEqual(len(versions_resp.data), 2)

        # Manual and automatic statistics
        self.client.post(
            reverse("reports:staff-manual-stats"),
            {"title": "Active Volunteers", "value": 350, "display_order": 1},
            format="json",
        )
        AutomaticStatisticDefinition.objects.create(
            key="total_registered_users",
            title="Total Registered Users",
            source_module="accounts",
            is_visible=True,
            display_order=1,
        )
        self.client.force_authenticate(user=None)
        stats_resp = self.client.get(reverse("reports:public-statistics"))
        self.assertEqual(stats_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(stats_resp.data["manual"][0]["value"], 350)
        self.assertEqual(stats_resp.data["automatic"][0]["value"], 3)

        # Soft delete report -> hidden from public
        self.client.force_authenticate(user=self.staff)
        self.assertEqual(self.client.delete(detail_url).status_code, status.HTTP_204_NO_CONTENT)
        self.client.force_authenticate(user=None)
        self.assertEqual(len(self.client.get(reverse("reports:public-reports")).data), 0)
        self.assertTrue(ReportsAuditEvent.objects.filter(action="report.deleted").exists())
