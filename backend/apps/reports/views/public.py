from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.reports.constants import AudienceContentType, ContentStatus, Visibility
from apps.reports.models import Announcement, Report
from apps.reports.selectors import (
    get_public_announcements,
    get_public_reports,
    get_public_statistics,
    get_user_announcements,
    get_user_reports,
)
from apps.reports.serializers import AnnouncementSerializer, ReportSerializer
from apps.reports.services import mark_announcement_read, user_matches_audience


class PublicAnnouncementListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_public_announcements()
        return Response(AnnouncementSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class PublicAnnouncementDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, announcement_id):
        ann = get_object_or_404(
            Announcement,
            id=announcement_id,
            status=ContentStatus.PUBLISHED,
            deleted_at__isnull=True,
            visibility=Visibility.PUBLIC,
        )
        return Response(AnnouncementSerializer(ann).data, status=status.HTTP_200_OK)


class PublicReportListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_public_reports(report_type=request.query_params.get("report_type"))
        return Response(ReportSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class PublicReportDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, report_id):
        rep = get_object_or_404(
            Report.objects.select_related("category", "current_version"),
            id=report_id,
            status=ContentStatus.PUBLISHED,
            deleted_at__isnull=True,
            visibility=Visibility.PUBLIC,
            current_version__isnull=False,
        )
        return Response(ReportSerializer(rep).data, status=status.HTTP_200_OK)


class PublicStatisticsView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response(get_public_statistics(), status=status.HTTP_200_OK)


class MyAnnouncementsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        items = get_user_announcements(user=request.user)
        return Response(AnnouncementSerializer(items, many=True).data, status=status.HTTP_200_OK)


class AnnouncementMarkReadView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, announcement_id):
        ann = get_object_or_404(
            Announcement,
            id=announcement_id,
            status=ContentStatus.PUBLISHED,
            deleted_at__isnull=True,
        )
        if ann.visibility == Visibility.RESTRICTED and not user_matches_audience(
            user=request.user,
            content_type=AudienceContentType.ANNOUNCEMENT,
            content_id=ann.id,
        ):
            return Response({"detail": "Forbidden."}, status=status.HTTP_403_FORBIDDEN)
        read_obj = mark_announcement_read(announcement_id=ann.id, user=request.user)
        return Response({"read_at": read_obj.read_at}, status=status.HTTP_200_OK)


class MyReportsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        items = get_user_reports(user=request.user)
        return Response(ReportSerializer(items, many=True).data, status=status.HTTP_200_OK)
