from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.cooperative.models import ActivityReport, PublicationStatus
from apps.cooperative.selectors import (
    get_public_activity_reports,
    get_public_introduction,
    get_public_monthly_statistics,
)
from apps.cooperative.serializers import (
    PublicActivityReportSerializer,
    PublicCooperativeIntroductionSerializer,
    PublicMonthlyStatisticSerializer,
)


class PublicIntroductionView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        intro = get_public_introduction()
        if intro is None:
            return Response(
                {"mission": "", "goals": [], "activity_areas": [], "version": 0},
                status=status.HTTP_200_OK,
            )
        serializer = PublicCooperativeIntroductionSerializer(intro)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PublicStatisticsView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        stats_qs = get_public_monthly_statistics()
        serializer = PublicMonthlyStatisticSerializer(stats_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PublicActivityReportListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        year_param = request.query_params.get("year")
        month_param = request.query_params.get("month")

        year = int(year_param) if year_param and year_param.isdigit() else None
        month = int(month_param) if month_param and month_param.isdigit() else None

        reports_qs = get_public_activity_reports(year=year, month=month)
        serializer = PublicActivityReportSerializer(reports_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class PublicActivityReportDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, report_id):
        report = get_object_or_404(
            ActivityReport.objects.prefetch_related("images"),
            id=report_id,
            status=PublicationStatus.PUBLISHED,
        )
        serializer = PublicActivityReportSerializer(report)
        return Response(serializer.data, status=status.HTTP_200_OK)
