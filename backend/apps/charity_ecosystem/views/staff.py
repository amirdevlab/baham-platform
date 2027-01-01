from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.charity_ecosystem.exceptions import CharityEcosystemError
from apps.charity_ecosystem.models import (
    ActivityCategory,
    GeographicArea,
    Organization,
    OrganizationCorrectionRequest,
    OrganizationRegistrationRequest,
    OrganizationStatusHistory,
    RepresentativeChangeRequest,
)
from apps.charity_ecosystem.selectors import (
    get_staff_corrections,
    get_staff_registrations,
    get_staff_representative_changes,
)
from apps.charity_ecosystem.serializers import (
    ActivityCategorySerializer,
    CorrectionRequestSerializer,
    DecisionNoteSerializer,
    GeographicAreaSerializer,
    OrganizationStatusHistorySerializer,
    ReasonSerializer,
    RegistrationRequestSerializer,
    RepresentativeChangeRequestSerializer,
    StaffOrganizationSerializer,
)
from apps.charity_ecosystem.services import (
    approve_correction_request,
    approve_registration_request,
    approve_representative_change,
    archive_organization,
    create_activity_category,
    create_geographic_area,
    deactivate_activity_category,
    deactivate_geographic_area,
    deactivate_organization,
    reactivate_organization,
    reject_correction_request,
    reject_registration_request,
    reject_representative_change,
    request_registration_information,
)


class StaffRegistrationListView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = get_staff_registrations(status=request.query_params.get("status"))
        return Response(RegistrationRequestSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class StaffRegistrationApproveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(OrganizationRegistrationRequest, id=request_id)
        try:
            org = approve_registration_request(
                request_id=request_id,
                reviewer=request.user,
                decision_note=request.data.get("note", ""),
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class StaffRegistrationRejectView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(OrganizationRegistrationRequest, id=request_id)
        serializer = DecisionNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = reject_registration_request(
                request_id=request_id,
                reviewer=request.user,
                decision_note=serializer.validated_data["note"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(RegistrationRequestSerializer(req).data, status=status.HTTP_200_OK)


class StaffRegistrationRequestInfoView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(OrganizationRegistrationRequest, id=request_id)
        serializer = DecisionNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = request_registration_information(
                request_id=request_id,
                reviewer=request.user,
                note=serializer.validated_data["note"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(RegistrationRequestSerializer(req).data, status=status.HTTP_200_OK)


class StaffCorrectionListView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = get_staff_corrections(status=request.query_params.get("status"))
        return Response(CorrectionRequestSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class StaffCorrectionApproveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(OrganizationCorrectionRequest, id=request_id)
        try:
            org = approve_correction_request(
                request_id=request_id,
                reviewer=request.user,
                decision_note=request.data.get("note", ""),
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class StaffCorrectionRejectView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(OrganizationCorrectionRequest, id=request_id)
        serializer = DecisionNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = reject_correction_request(
                request_id=request_id,
                reviewer=request.user,
                decision_note=serializer.validated_data["note"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(CorrectionRequestSerializer(req).data, status=status.HTTP_200_OK)


class StaffRepChangeListView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = get_staff_representative_changes(status=request.query_params.get("status"))
        return Response(
            RepresentativeChangeRequestSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class StaffRepChangeApproveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(RepresentativeChangeRequest, id=request_id)
        try:
            assignment = approve_representative_change(
                request_id=request_id,
                reviewer=request.user,
                decision_note=request.data.get("note", ""),
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response({"assignment_id": str(assignment.id)}, status=status.HTTP_200_OK)


class StaffRepChangeRejectView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        get_object_or_404(RepresentativeChangeRequest, id=request_id)
        serializer = DecisionNoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = reject_representative_change(
                request_id=request_id,
                reviewer=request.user,
                decision_note=serializer.validated_data["note"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            RepresentativeChangeRequestSerializer(req).data,
            status=status.HTTP_200_OK,
        )


class StaffOrganizationListView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = Organization.objects.all()
        status_param = request.query_params.get("status")
        if status_param:
            qs = qs.filter(status=status_param)
        return Response(StaffOrganizationSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class StaffOrganizationDeactivateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, organization_id):
        get_object_or_404(Organization, id=organization_id)
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            org = deactivate_organization(
                organization_id=organization_id,
                actor=request.user,
                reason=serializer.validated_data["reason"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class StaffOrganizationReactivateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, organization_id):
        get_object_or_404(Organization, id=organization_id)
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            org = reactivate_organization(
                organization_id=organization_id,
                actor=request.user,
                reason=serializer.validated_data["reason"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class StaffOrganizationArchiveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, organization_id):
        get_object_or_404(Organization, id=organization_id)
        serializer = ReasonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            org = archive_organization(
                organization_id=organization_id,
                actor=request.user,
                reason=serializer.validated_data["reason"],
            )
        except (CharityEcosystemError, ValueError) as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class StaffOrganizationHistoryView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, organization_id):
        get_object_or_404(Organization, id=organization_id)
        qs = OrganizationStatusHistory.objects.filter(organization_id=organization_id)
        return Response(
            OrganizationStatusHistorySerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class StaffActivityCategoryListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response(
            ActivityCategorySerializer(ActivityCategory.objects.all(), many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = ActivityCategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        cat = create_activity_category(**serializer.validated_data)
        return Response(ActivityCategorySerializer(cat).data, status=status.HTTP_201_CREATED)


class StaffActivityCategoryDeactivateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, category_id):
        get_object_or_404(ActivityCategory, id=category_id)
        cat = deactivate_activity_category(category_id=category_id)
        return Response(ActivityCategorySerializer(cat).data, status=status.HTTP_200_OK)


class StaffGeographicAreaListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        return Response(
            GeographicAreaSerializer(GeographicArea.objects.all(), many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = GeographicAreaSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        parent = serializer.validated_data.get("parent")
        area = create_geographic_area(
            name=serializer.validated_data["name"],
            area_type=serializer.validated_data["area_type"],
            parent_id=parent.id if parent else None,
            sort_order=serializer.validated_data.get("sort_order", 0),
            is_active=serializer.validated_data.get("is_active", True),
        )
        return Response(GeographicAreaSerializer(area).data, status=status.HTTP_201_CREATED)


class StaffGeographicAreaDeactivateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, area_id):
        get_object_or_404(GeographicArea, id=area_id)
        area = deactivate_geographic_area(area_id=area_id)
        return Response(GeographicAreaSerializer(area).data, status=status.HTTP_200_OK)
