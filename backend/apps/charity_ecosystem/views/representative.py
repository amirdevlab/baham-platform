from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.charity_ecosystem.exceptions import CharityEcosystemError
from apps.charity_ecosystem.models import (
    OrganizationCorrectionRequest,
    OrganizationRegistrationRequest,
    RepresentativeChangeRequest,
)
from apps.charity_ecosystem.selectors import get_representative_organization
from apps.charity_ecosystem.serializers import (
    CorrectionRequestSerializer,
    PublicOrganizationSerializer,
    RegistrationRequestSerializer,
    RegistrationSubmitSerializer,
    RepresentativeChangeRequestSerializer,
    StaffOrganizationSerializer,
)
from apps.charity_ecosystem.services import (
    submit_correction_request,
    submit_registration_request,
    submit_registration_response,
    submit_representative_change_request,
)

User = get_user_model()


class RepRegistrationSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = RegistrationSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = submit_registration_request(
                submitted_by=request.user,
                submitted_data=serializer.validated_data,
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            RegistrationRequestSerializer(req).data,
            status=status.HTTP_201_CREATED,
        )


class RepRegistrationHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        qs = OrganizationRegistrationRequest.objects.filter(submitted_by=request.user)
        return Response(RegistrationRequestSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class RepRegistrationResponseView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, request_id):
        serializer = RegistrationSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = submit_registration_response(
                request_id=request_id,
                submitted_by=request.user,
                submitted_data=serializer.validated_data,
                note=request.data.get("note", ""),
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(RegistrationRequestSerializer(req).data, status=status.HTTP_200_OK)


class RepOrganizationView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        org = get_representative_organization(user=request.user)
        if org is None:
            return Response({"detail": "No active organization assigned."}, status=status.HTTP_404_NOT_FOUND)
        return Response(StaffOrganizationSerializer(org).data, status=status.HTTP_200_OK)


class RepCorrectionSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        org = get_representative_organization(user=request.user)
        if org is None:
            return Response({"detail": "No active organization assigned."}, status=status.HTTP_404_NOT_FOUND)
        serializer = RegistrationSubmitSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            req = submit_correction_request(
                organization_id=org.id,
                submitted_by=request.user,
                proposed_data=serializer.validated_data,
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(CorrectionRequestSerializer(req).data, status=status.HTTP_201_CREATED)


class RepCorrectionHistoryView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        qs = OrganizationCorrectionRequest.objects.filter(submitted_by=request.user)
        return Response(CorrectionRequestSerializer(qs, many=True).data, status=status.HTTP_200_OK)


class RepChangeRequestListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        qs = RepresentativeChangeRequest.objects.filter(submitted_by=request.user)
        return Response(
            RepresentativeChangeRequestSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        org = get_representative_organization(user=request.user)
        if org is None:
            return Response({"detail": "No active organization assigned."}, status=status.HTTP_404_NOT_FOUND)
        proposed_user_id = request.data.get("proposed_user_id")
        proposed_user = get_object_or_404(User, id=proposed_user_id)
        try:
            req = submit_representative_change_request(
                organization_id=org.id,
                submitted_by=request.user,
                proposed_user=proposed_user,
            )
        except CharityEcosystemError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            RepresentativeChangeRequestSerializer(req).data,
            status=status.HTTP_201_CREATED,
        )
