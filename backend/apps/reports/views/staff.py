from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.reports.exceptions import ReportsError
from apps.reports.models import (
    Announcement,
    AutomaticStatisticDefinition,
    ContentCategory,
    ManualStatisticBox,
    Report,
)
from apps.reports.serializers import (
    AnnouncementCreateSerializer,
    AnnouncementSerializer,
    AnnouncementUpdateSerializer,
    AutomaticStatisticDefinitionSerializer,
    ContentCategorySerializer,
    ManualStatisticBoxSerializer,
    ReportCreateSerializer,
    ReportSerializer,
    ReportUpdateSerializer,
    ReportVersionSerializer,
)
from apps.reports.services import (
    create_announcement,
    create_manual_statistic,
    create_report,
    delete_announcement,
    delete_report,
    update_announcement,
    update_automatic_statistic_visibility,
    update_manual_statistic,
    update_report,
)


class StaffAnnouncementListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = Announcement.objects.filter(deleted_at__isnull=True).select_related("category")
        return Response(AnnouncementSerializer(qs, many=True).data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = AnnouncementCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            ann = create_announcement(created_by=request.user, **serializer.validated_data)
        except ReportsError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(AnnouncementSerializer(ann).data, status=status.HTTP_201_CREATED)


class StaffAnnouncementDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, announcement_id):
        ann = get_object_or_404(Announcement, id=announcement_id, deleted_at__isnull=True)
        return Response(AnnouncementSerializer(ann).data, status=status.HTTP_200_OK)

    def patch(self, request, announcement_id):
        get_object_or_404(Announcement, id=announcement_id, deleted_at__isnull=True)
        serializer = AnnouncementUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            ann = update_announcement(
                announcement_id=announcement_id,
                actor=request.user,
                **serializer.validated_data,
            )
        except ReportsError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(AnnouncementSerializer(ann).data, status=status.HTTP_200_OK)

    def delete(self, request, announcement_id):
        get_object_or_404(Announcement, id=announcement_id, deleted_at__isnull=True)
        delete_announcement(announcement_id=announcement_id, actor=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)


class StaffReportListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = Report.objects.filter(deleted_at__isnull=True).select_related(
            "category", "current_version"
        )
        return Response(ReportSerializer(qs, many=True).data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ReportCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            rep = create_report(created_by=request.user, **serializer.validated_data)
        except ReportsError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(ReportSerializer(rep).data, status=status.HTTP_201_CREATED)


class StaffReportDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, report_id):
        rep = get_object_or_404(
            Report.objects.select_related("category", "current_version"),
            id=report_id,
            deleted_at__isnull=True,
        )
        return Response(ReportSerializer(rep).data, status=status.HTTP_200_OK)

    def patch(self, request, report_id):
        get_object_or_404(Report, id=report_id, deleted_at__isnull=True)
        serializer = ReportUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            rep = update_report(
                report_id=report_id,
                actor=request.user,
                **serializer.validated_data,
            )
        except ReportsError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(ReportSerializer(rep).data, status=status.HTTP_200_OK)

    def delete(self, request, report_id):
        get_object_or_404(Report, id=report_id, deleted_at__isnull=True)
        delete_report(report_id=report_id, actor=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)


class StaffReportVersionsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, report_id):
        rep = get_object_or_404(Report, id=report_id)
        return Response(
            ReportVersionSerializer(rep.versions.all(), many=True).data,
            status=status.HTTP_200_OK,
        )


class StaffCategoryListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response(
            ContentCategorySerializer(ContentCategory.objects.all(), many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = ContentCategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cat = serializer.save()
        return Response(ContentCategorySerializer(cat).data, status=status.HTTP_201_CREATED)


class StaffManualStatisticListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response(
            ManualStatisticBoxSerializer(ManualStatisticBox.objects.all(), many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = ManualStatisticBoxSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        box = create_manual_statistic(
            created_by=request.user,
            title=serializer.validated_data["title"],
            value=serializer.validated_data["value"],
            display_order=serializer.validated_data.get("display_order", 0),
        )
        return Response(ManualStatisticBoxSerializer(box).data, status=status.HTTP_201_CREATED)


class StaffManualStatisticDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, statistic_id):
        get_object_or_404(ManualStatisticBox, id=statistic_id)
        serializer = ManualStatisticBoxSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        box = update_manual_statistic(
            statistic_id=statistic_id,
            actor=request.user,
            title=serializer.validated_data.get("title"),
            value=serializer.validated_data.get("value"),
            display_order=serializer.validated_data.get("display_order"),
        )
        return Response(ManualStatisticBoxSerializer(box).data, status=status.HTTP_200_OK)

    def delete(self, request, statistic_id):
        box = get_object_or_404(ManualStatisticBox, id=statistic_id)
        box.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class StaffAutomaticStatisticListView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response(
            AutomaticStatisticDefinitionSerializer(
                AutomaticStatisticDefinition.objects.all(), many=True
            ).data,
            status=status.HTTP_200_OK,
        )


class StaffAutomaticStatisticUpdateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, statistic_id):
        get_object_or_404(AutomaticStatisticDefinition, id=statistic_id)
        serializer = AutomaticStatisticDefinitionSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        stat = update_automatic_statistic_visibility(
            statistic_id=statistic_id,
            actor=request.user,
            is_visible=serializer.validated_data.get("is_visible"),
            display_order=serializer.validated_data.get("display_order"),
        )
        return Response(
            AutomaticStatisticDefinitionSerializer(stat).data,
            status=status.HTTP_200_OK,
        )
