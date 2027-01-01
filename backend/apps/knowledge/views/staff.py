from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.knowledge.exceptions import KnowledgeError
from apps.knowledge.models import KnowledgeContent, KnowledgeTag
from apps.knowledge.selectors import get_all_tags, get_staff_review_queue
from apps.knowledge.serializers import (
    KnowledgeTagSerializer,
    RejectContentSerializer,
    StaffKnowledgeContentSerializer,
    TagCreateSerializer,
    TagUpdateSerializer,
)
from apps.knowledge.services import (
    approve_pending_version,
    create_tag,
    reject_pending_version,
    update_tag,
)


class StaffReviewQueueView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = get_staff_review_queue()
        return Response(
            StaffKnowledgeContentSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class StaffContentDetailView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request, content_id):
        content = get_object_or_404(KnowledgeContent, id=content_id)
        return Response(
            StaffKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )


class StaffContentApproveView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, content_id):
        get_object_or_404(KnowledgeContent, id=content_id)
        try:
            content = approve_pending_version(content_id=content_id, reviewer=request.user)
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            StaffKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )


class StaffContentRejectView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request, content_id):
        get_object_or_404(KnowledgeContent, id=content_id)
        serializer = RejectContentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            content = reject_pending_version(
                content_id=content_id,
                reviewer=request.user,
                rejection_reason=serializer.validated_data.get("rejection_reason", ""),
            )
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            StaffKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )


class StaffTagListCreateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def get(self, request):
        qs = get_all_tags()
        return Response(KnowledgeTagSerializer(qs, many=True).data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = TagCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tag = create_tag(
            name=serializer.validated_data["name"],
            slug=serializer.validated_data.get("slug", ""),
            description=serializer.validated_data.get("description", ""),
            actor=request.user,
        )
        return Response(KnowledgeTagSerializer(tag).data, status=status.HTTP_201_CREATED)


class StaffTagUpdateView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, tag_id):
        get_object_or_404(KnowledgeTag, id=tag_id)
        serializer = TagUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        tag = update_tag(
            tag_id=tag_id,
            name=serializer.validated_data.get("name"),
            description=serializer.validated_data.get("description"),
            is_active=serializer.validated_data.get("is_active"),
            actor=request.user,
        )
        return Response(KnowledgeTagSerializer(tag).data, status=status.HTTP_200_OK)
