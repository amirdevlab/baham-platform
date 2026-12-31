from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.cooperative.models import ActivityReport, MonthlyStatistic
from apps.cooperative.selectors import (
    get_activity_report_detail,
    get_monthly_statistic_detail,
    get_staff_activity_reports,
    get_staff_monthly_statistics,
    get_statistics_history,
)
from apps.cooperative.serializers import (
    ActivityReportCreateSerializer,
    ActivityReportImageSerializer,
    ActivityReportImageUploadSerializer,
    ActivityReportUpdateSerializer,
    CooperativeIntroductionUpdateSerializer,
    MonthlyStatisticCreateSerializer,
    MonthlyStatisticRevisionSerializer,
    MonthlyStatisticUpdateSerializer,
    StaffActivityReportSerializer,
    StaffCooperativeIntroductionSerializer,
    StaffMonthlyStatisticSerializer,
)
from apps.cooperative.services import (
    InvalidStatusTransitionError,
    StaleVersionError,
    add_report_image,
    archive_activity_report,
    archive_monthly_statistic,
    create_activity_report,
    create_monthly_statistic,
    get_or_create_introduction,
    publish_activity_report,
    publish_monthly_statistic,
    remove_report_image,
    update_activity_report,
    update_introduction,
    update_monthly_statistic,
)


class StaffIntroductionView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        intro = get_or_create_introduction(actor=request.user)
        return Response(
            StaffCooperativeIntroductionSerializer(intro).data,
            status=status.HTTP_200_OK,
        )

    def put(self, request):
        serializer = CooperativeIntroductionUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            intro = update_introduction(
                mission=serializer.validated_data["mission"],
                goals=serializer.validated_data["goals"],
                activity_areas=serializer.validated_data["activity_areas"],
                expected_version=serializer.validated_data["version"],
                updated_by=request.user,
            )
        except StaleVersionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            StaffCooperativeIntroductionSerializer(intro).data,
            status=status.HTTP_200_OK,
        )


class StaffStatisticsListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        status_filter = request.query_params.get("status")
        qs = get_staff_monthly_statistics(status=status_filter)
        return Response(
            StaffMonthlyStatisticSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = MonthlyStatisticCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            stat = create_monthly_statistic(
                year=serializer.validated_data["year"],
                month=serializer.validated_data["month"],
                total_covered_people=serializer.validated_data["total_covered_people"],
                newly_covered_people=serializer.validated_data["newly_covered_people"],
                created_by=request.user,
            )
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffMonthlyStatisticSerializer(stat).data,
            status=status.HTTP_201_CREATED,
        )


class StaffStatisticDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, statistic_id):
        get_object_or_404(MonthlyStatistic, id=statistic_id)
        stat = get_monthly_statistic_detail(statistic_id=statistic_id)
        return Response(
            StaffMonthlyStatisticSerializer(stat).data,
            status=status.HTTP_200_OK,
        )

    def patch(self, request, statistic_id):
        get_object_or_404(MonthlyStatistic, id=statistic_id)
        serializer = MonthlyStatisticUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            stat = update_monthly_statistic(
                statistic_id=statistic_id,
                total_covered_people=serializer.validated_data.get("total_covered_people"),
                newly_covered_people=serializer.validated_data.get("newly_covered_people"),
                expected_version=serializer.validated_data["version"],
                updated_by=request.user,
                change_reason=serializer.validated_data.get("change_reason", ""),
            )
        except StaleVersionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        except ValueError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffMonthlyStatisticSerializer(stat).data,
            status=status.HTTP_200_OK,
        )


class StaffStatisticPublishView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, statistic_id):
        get_object_or_404(MonthlyStatistic, id=statistic_id)
        try:
            stat = publish_monthly_statistic(
                statistic_id=statistic_id,
                published_by=request.user,
                change_reason=request.data.get("change_reason", ""),
            )
        except InvalidStatusTransitionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffMonthlyStatisticSerializer(stat).data,
            status=status.HTTP_200_OK,
        )


class StaffStatisticArchiveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, statistic_id):
        get_object_or_404(MonthlyStatistic, id=statistic_id)
        try:
            stat = archive_monthly_statistic(
                statistic_id=statistic_id,
                archived_by=request.user,
                change_reason=request.data.get("change_reason", ""),
            )
        except InvalidStatusTransitionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffMonthlyStatisticSerializer(stat).data,
            status=status.HTTP_200_OK,
        )


class StaffStatisticHistoryView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, statistic_id):
        get_object_or_404(MonthlyStatistic, id=statistic_id)
        history_qs = get_statistics_history(statistic_id=statistic_id)
        return Response(
            MonthlyStatisticRevisionSerializer(history_qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class StaffActivityReportListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        status_filter = request.query_params.get("status")
        qs = get_staff_activity_reports(status=status_filter)
        return Response(
            StaffActivityReportSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = ActivityReportCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report = create_activity_report(
            title=serializer.validated_data["title"],
            description=serializer.validated_data["description"],
            activity_date=serializer.validated_data["activity_date"],
            created_by=request.user,
        )
        return Response(
            StaffActivityReportSerializer(report).data,
            status=status.HTTP_201_CREATED,
        )


class StaffActivityReportDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, report_id):
        get_object_or_404(ActivityReport, id=report_id)
        report = get_activity_report_detail(report_id=report_id)
        return Response(
            StaffActivityReportSerializer(report).data,
            status=status.HTTP_200_OK,
        )

    def patch(self, request, report_id):
        get_object_or_404(ActivityReport, id=report_id)
        serializer = ActivityReportUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            report = update_activity_report(
                report_id=report_id,
                title=serializer.validated_data.get("title"),
                description=serializer.validated_data.get("description"),
                activity_date=serializer.validated_data.get("activity_date"),
                expected_version=serializer.validated_data["version"],
                updated_by=request.user,
            )
        except StaleVersionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            StaffActivityReportSerializer(report).data,
            status=status.HTTP_200_OK,
        )


class StaffActivityReportPublishView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, report_id):
        get_object_or_404(ActivityReport, id=report_id)
        try:
            report = publish_activity_report(report_id=report_id, published_by=request.user)
        except InvalidStatusTransitionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffActivityReportSerializer(report).data,
            status=status.HTTP_200_OK,
        )


class StaffActivityReportArchiveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, report_id):
        get_object_or_404(ActivityReport, id=report_id)
        try:
            report = archive_activity_report(report_id=report_id, archived_by=request.user)
        except InvalidStatusTransitionError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            StaffActivityReportSerializer(report).data,
            status=status.HTTP_200_OK,
        )


class StaffActivityReportImageUploadView(APIView):
    permission_classes = [permissions.IsAdminUser]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, report_id):
        get_object_or_404(ActivityReport, id=report_id)
        serializer = ActivityReportImageUploadSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        image = add_report_image(
            report_id=report_id,
            file=serializer.validated_data["file"],
            uploaded_by=request.user,
            display_order=serializer.validated_data.get("display_order", 0),
            alt_text=serializer.validated_data.get("alt_text", ""),
        )
        return Response(
            ActivityReportImageSerializer(image).data,
            status=status.HTTP_201_CREATED,
        )


class StaffActivityReportImageDeleteView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def delete(self, request, report_id, image_id):
        remove_report_image(report_id=report_id, image_id=image_id, removed_by=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
