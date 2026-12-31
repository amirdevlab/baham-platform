from datetime import date

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.cooperative.models import (
    ActivityReportImage,
    CooperativeAuditEvent,
    CooperativeIntroductionRevision,
    MonthlyStatisticRevision,
    PublicationStatus,
)


class CooperativeModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            phone_number="09120000021",
            password="StrongPassword123!",
            first_name="Reza",
            last_name="Ahmadi",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000022",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="Coop",
        )

    def test_introduction_versioning_and_stale_conflict(self):
        staff_url = reverse("cooperative:staff-introduction")
        public_url = reverse("cooperative:public-introduction")

        # Unauthorized for normal user
        self.client.force_authenticate(user=self.user)
        self.assertEqual(self.client.get(staff_url).status_code, status.HTTP_403_FORBIDDEN)

        # Admin gets/creates initial intro
        self.client.force_authenticate(user=self.staff)
        get_resp = self.client.get(staff_url)
        self.assertEqual(get_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(get_resp.data["version"], 1)

        # First update succeeds and creates revision
        put_resp = self.client.put(
            staff_url,
            {
                "mission": "Support families transparently.",
                "goals": ["Goal A", "Goal B"],
                "activity_areas": ["Food", "Education"],
                "version": 1,
            },
            format="json",
        )
        self.assertEqual(put_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(put_resp.data["version"], 2)
        self.assertEqual(CooperativeIntroductionRevision.objects.count(), 1)
        self.assertTrue(
            CooperativeAuditEvent.objects.filter(action="introduction.updated").exists()
        )

        # Stale version returns 409 Conflict
        stale_resp = self.client.put(
            staff_url,
            {
                "mission": "Overwrite attempt",
                "goals": [],
                "activity_areas": [],
                "version": 1,
            },
            format="json",
        )
        self.assertEqual(stale_resp.status_code, status.HTTP_409_CONFLICT)

        # Public endpoint returns updated content
        self.client.force_authenticate(user=None)
        pub_resp = self.client.get(public_url)
        self.assertEqual(pub_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(pub_resp.data["mission"], "Support families transparently.")

    def test_monthly_statistics_lifecycle_and_public_visibility(self):
        list_url = reverse("cooperative:staff-statistics-list")
        public_url = reverse("cooperative:public-statistics")

        self.client.force_authenticate(user=self.staff)
        create_resp = self.client.post(
            list_url,
            {
                "year": 1405,
                "month": 7,
                "total_covered_people": 1100,
                "newly_covered_people": 100,
            },
            format="json",
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        stat_id = create_resp.data["id"]

        # Duplicate year/month rejected
        dup_resp = self.client.post(
            list_url,
            {
                "year": 1405,
                "month": 7,
                "total_covered_people": 1200,
                "newly_covered_people": 50,
            },
            format="json",
        )
        self.assertEqual(dup_resp.status_code, status.HTTP_400_BAD_REQUEST)

        # Draft not visible publicly
        pub_draft = self.client.get(public_url)
        self.assertEqual(len(pub_draft.data), 0)

        # Update statistic -> version 2 + revision
        detail_url = reverse("cooperative:staff-statistics-detail", args=[stat_id])
        patch_resp = self.client.patch(
            detail_url,
            {
                "total_covered_people": 1120,
                "version": 1,
                "change_reason": "Audit correction",
            },
            format="json",
        )
        self.assertEqual(patch_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_resp.data["version"], 2)
        self.assertEqual(MonthlyStatisticRevision.objects.count(), 1)

        # Publish -> visible publicly
        publish_url = reverse("cooperative:staff-statistics-publish", args=[stat_id])
        pub_action = self.client.post(publish_url, format="json")
        self.assertEqual(pub_action.status_code, status.HTTP_200_OK)
        self.assertEqual(pub_action.data["status"], PublicationStatus.PUBLISHED)

        pub_after = self.client.get(public_url)
        self.assertEqual(len(pub_after.data), 1)
        self.assertEqual(pub_after.data[0]["total_covered_people"], 1120)

        # Archive -> hidden publicly again
        archive_url = reverse("cooperative:staff-statistics-archive", args=[stat_id])
        arch_action = self.client.post(archive_url, format="json")
        self.assertEqual(arch_action.status_code, status.HTTP_200_OK)
        self.assertEqual(arch_action.data["status"], PublicationStatus.ARCHIVED)

        pub_archived = self.client.get(public_url)
        self.assertEqual(len(pub_archived.data), 0)

        # History endpoint returns revisions (update + publish + archive = 3)
        history_url = reverse("cooperative:staff-statistics-history", args=[stat_id])
        hist_resp = self.client.get(history_url)
        self.assertEqual(hist_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(hist_resp.data), 3)

    def test_activity_reports_images_and_date_filtering(self):
        staff_list = reverse("cooperative:staff-activity-reports-list")
        public_list = reverse("cooperative:public-activity-reports")

        self.client.force_authenticate(user=self.staff)
        create_resp = self.client.post(
            staff_list,
            {
                "title": "Winter food package distribution",
                "description": "Distributed 200 packages.",
                "activity_date": "2026-01-15",
            },
            format="json",
        )
        self.assertEqual(create_resp.status_code, status.HTTP_201_CREATED)
        report_id = create_resp.data["id"]

        # Upload image
        upload_url = reverse("cooperative:staff-activity-report-images-upload", args=[report_id])
        fake_img = SimpleUploadedFile("report.jpg", b"fake-image-bytes", content_type="image/jpeg")
        img_resp = self.client.post(
            upload_url,
            {"file": fake_img, "display_order": 1, "alt_text": "Distribution photo"},
            format="multipart",
        )
        self.assertEqual(img_resp.status_code, status.HTTP_201_CREATED)
        image_id = img_resp.data["id"]
        self.assertEqual(ActivityReportImage.objects.count(), 1)

        # Publish report
        publish_url = reverse("cooperative:staff-activity-reports-publish", args=[report_id])
        self.assertEqual(self.client.post(publish_url).status_code, status.HTTP_200_OK)

        # Filter by activity_date year/month
        self.client.force_authenticate(user=None)
        match_resp = self.client.get(f"{public_list}?year=2026&month=1")
        self.assertEqual(match_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(len(match_resp.data), 1)
        self.assertEqual(len(match_resp.data[0]["images"]), 1)

        nomatch_resp = self.client.get(f"{public_list}?year=2026&month=5")
        self.assertEqual(len(nomatch_resp.data), 0)

        # Delete image as staff
        self.client.force_authenticate(user=self.staff)
        del_url = reverse(
            "cooperative:staff-activity-report-images-delete",
            args=[report_id, image_id],
        )
        self.assertEqual(self.client.delete(del_url).status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(ActivityReportImage.objects.count(), 0)
