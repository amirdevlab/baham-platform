from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.accounts.models import User
from apps.knowledge.constants import ContentStatus, ContentType
from apps.knowledge.models import KnowledgeAuditEvent, KnowledgeTag


class KnowledgeModuleTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            phone_number="09120000041",
            password="StrongPassword123!",
            first_name="Mina",
            last_name="Sadeghi",
        )
        self.staff = User.objects.create_superuser(
            phone_number="09120000042",
            password="StrongPassword123!",
            first_name="Admin",
            last_name="Knowledge",
        )
        self.tag = KnowledgeTag.objects.create(
            name="Education",
            slug="education",
            is_active=True,
        )

    def test_article_permission_experience_workflow_and_versioning(self):
        author_list = reverse("knowledge:author-list-create")
        public_list = reverse("knowledge:public-list")

        # Regular user cannot submit an ARTICLE
        self.client.force_authenticate(user=self.user)
        art_resp = self.client.post(
            author_list,
            {
                "content_type": ContentType.ARTICLE,
                "title": "Formal Article",
                "body": "Body text",
                "tag_ids": [str(self.tag.id)],
            },
            format="json",
        )
        self.assertEqual(art_resp.status_code, status.HTTP_403_FORBIDDEN)

        # Regular user submits an EXPERIENCE
        exp_resp = self.client.post(
            author_list,
            {
                "content_type": ContentType.EXPERIENCE,
                "title": "First Title",
                "summary": "Initial summary",
                "body": "Initial body",
                "tag_ids": [str(self.tag.id)],
                "show_author_publicly": False,
            },
            format="json",
        )
        self.assertEqual(exp_resp.status_code, status.HTTP_201_CREATED)
        content_id = exp_resp.data["id"]

        # Not visible publicly before approval
        self.client.force_authenticate(user=None)
        self.assertEqual(len(self.client.get(public_list).data), 0)

        # Staff approves version 1
        self.client.force_authenticate(user=self.staff)
        approve_url = reverse("knowledge:staff-approve", args=[content_id])
        app_resp = self.client.post(approve_url, format="json")
        self.assertEqual(app_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(app_resp.data["status"], ContentStatus.PUBLISHED)

        # Public endpoint shows v1 and hides author_name when show_author_publicly=False
        self.client.force_authenticate(user=None)
        pub_resp = self.client.get(public_list)
        self.assertEqual(len(pub_resp.data), 1)
        self.assertEqual(pub_resp.data[0]["title"], "First Title")
        self.assertIsNone(pub_resp.data[0]["author_name"])

        # Author edits published content -> creates v2, status PENDING_UPDATE_REVIEW
        self.client.force_authenticate(user=self.user)
        detail_url = reverse("knowledge:author-detail", args=[content_id])
        edit_resp = self.client.patch(
            detail_url,
            {
                "title": "Updated Title V2",
                "body": "Updated body v2",
                "tag_ids": [str(self.tag.id)],
            },
            format="json",
        )
        self.assertEqual(edit_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(edit_resp.data["status"], ContentStatus.PENDING_UPDATE_REVIEW)

        # Public STILL sees v1 while v2 is pending review
        self.client.force_authenticate(user=None)
        pub_during_review = self.client.get(public_list)
        self.assertEqual(pub_during_review.data[0]["title"], "First Title")

        # Staff rejects v2 -> status returns to PUBLISHED with v1 intact
        self.client.force_authenticate(user=self.staff)
        reject_url = reverse("knowledge:staff-reject", args=[content_id])
        rej_resp = self.client.post(
            reject_url, {"rejection_reason": "Needs clarity"}, format="json"
        )
        self.assertEqual(rej_resp.status_code, status.HTTP_200_OK)
        self.assertEqual(rej_resp.data["status"], ContentStatus.PUBLISHED)

        self.client.force_authenticate(user=None)
        self.assertEqual(self.client.get(public_list).data[0]["title"], "First Title")

    def test_bookmark_and_soft_delete(self):
        # Create and publish an experience
        self.client.force_authenticate(user=self.user)
        create_resp = self.client.post(
            reverse("knowledge:author-list-create"),
            {
                "content_type": ContentType.EXPERIENCE,
                "title": "Bookmarkable Experience",
                "body": "Content body",
                "tag_ids": [str(self.tag.id)],
            },
            format="json",
        )
        content_id = create_resp.data["id"]

        self.client.force_authenticate(user=self.staff)
        self.client.post(reverse("knowledge:staff-approve", args=[content_id]), format="json")

        # Bookmark content
        self.client.force_authenticate(user=self.user)
        bm_url = reverse("knowledge:bookmarks-list-create")
        bm_resp = self.client.post(bm_url, {"content_id": content_id}, format="json")
        self.assertEqual(bm_resp.status_code, status.HTTP_201_CREATED)

        # Duplicate bookmark rejected
        dup_bm = self.client.post(bm_url, {"content_id": content_id}, format="json")
        self.assertEqual(dup_bm.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(len(self.client.get(bm_url).data), 1)

        # Soft delete by author -> hidden from public and bookmarks
        del_url = reverse("knowledge:author-detail", args=[content_id])
        self.assertEqual(self.client.delete(del_url).status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(len(self.client.get(bm_url).data), 0)

        self.client.force_authenticate(user=None)
        self.assertEqual(len(self.client.get(reverse("knowledge:public-list")).data), 0)
        self.assertTrue(KnowledgeAuditEvent.objects.filter(action="content.deleted").exists())
