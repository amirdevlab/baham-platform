from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.charity_ecosystem.constants import OrganizationStatus
from apps.charity_ecosystem.models import Organization
from apps.charity_ecosystem.selectors import (
    get_active_activity_categories,
    get_active_geographic_areas,
    get_public_organization_list,
)
from apps.charity_ecosystem.serializers import (
    ActivityCategorySerializer,
    GeographicAreaSerializer,
    PublicOrganizationSerializer,
)


class PublicOrganizationListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_public_organization_list(
            search=request.query_params.get("search"),
            organization_type=request.query_params.get("organization_type"),
            category_id=request.query_params.get("category"),
            area_id=request.query_params.get("area"),
        )
        return Response(
            PublicOrganizationSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class PublicOrganizationDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, organization_id):
        org = get_object_or_404(
            Organization.objects.prefetch_related("activities__category", "coverages__geographic_area"),
            id=organization_id,
            status=OrganizationStatus.ACTIVE,
        )
        return Response(
            PublicOrganizationSerializer(org).data,
            status=status.HTTP_200_OK,
        )


class PublicActivityCategoryListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_active_activity_categories()
        return Response(ActivityCategorySerializer(qs, many=True).data, status=status.HTTP_200_OK)


class PublicGeographicAreaListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_active_geographic_areas()
        return Response(GeographicAreaSerializer(qs, many=True).data, status=status.HTTP_200_OK)
