from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.smart_charity.models import AssistanceRequest
from apps.smart_charity.selectors import (
    get_prioritized_requests,
    get_public_approved_requests,
    get_user_assistance_requests,
)
from apps.smart_charity.serializers import (
    AssistanceRequestCreateSerializer,
    AssistanceRequestReviewSerializer,
    AssistanceRequestSerializer,
    PublicAssistanceRequestSerializer,
)
from apps.smart_charity.services import (
    create_assistance_request,
    review_assistance_request,
)


class PublicApprovedRequestsView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        requests_qs = get_public_approved_requests()
        serializer = PublicAssistanceRequestSerializer(requests_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class MyAssistanceRequestsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        requests_qs = get_user_assistance_requests(user=request.user)
        serializer = AssistanceRequestSerializer(requests_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = AssistanceRequestCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        req_obj = create_assistance_request(
            requester=request.user,
            title=serializer.validated_data["title"],
            description=serializer.validated_data["description"],
            category=serializer.validated_data["category"],
            urgency=serializer.validated_data["urgency"],
            requested_amount_rial=serializer.validated_data["requested_amount_rial"],
        )
        output = AssistanceRequestSerializer(req_obj)
        return Response(output.data, status=status.HTTP_201_CREATED)


class StaffAssistanceRequestsView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        status_filter = request.query_params.get("status")
        requests_qs = get_prioritized_requests(status=status_filter)
        serializer = AssistanceRequestSerializer(requests_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class StaffReviewAssistanceRequestView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, request_id):
        req_obj = get_object_or_404(AssistanceRequest, id=request_id)
        serializer = AssistanceRequestReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        updated = review_assistance_request(
            request_obj=req_obj,
            reviewed_by=request.user,
            new_status=serializer.validated_data["status"],
            review_note=serializer.validated_data["review_note"],
        )
        output = AssistanceRequestSerializer(updated)
        return Response(output.data, status=status.HTTP_200_OK)
