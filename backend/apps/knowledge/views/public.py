from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.knowledge.constants import ContentStatus
from apps.knowledge.models import KnowledgeContent
from apps.knowledge.selectors import get_active_tags, get_public_content_list
from apps.knowledge.serializers import (
    KnowledgeTagSerializer,
    PublicKnowledgeContentSerializer,
)


class PublicContentListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_public_content_list(
            content_type=request.query_params.get("content_type"),
            tag_slug=request.query_params.get("tag"),
            search=request.query_params.get("search"),
        )
        return Response(
            PublicKnowledgeContentSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )


class PublicContentDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request, content_id):
        content = get_object_or_404(
            KnowledgeContent.objects.select_related("published_version", "author").prefetch_related(
                "published_version__tags"
            ),
            id=content_id,
            deleted_at__isnull=True,
            published_version__isnull=False,
            status__in=[ContentStatus.PUBLISHED, ContentStatus.PENDING_UPDATE_REVIEW],
        )
        return Response(
            PublicKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )


class PublicTagListView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        qs = get_active_tags()
        return Response(KnowledgeTagSerializer(qs, many=True).data, status=status.HTTP_200_OK)
