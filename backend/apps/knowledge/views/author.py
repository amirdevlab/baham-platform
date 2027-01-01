from django.shortcuts import get_object_or_404
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.knowledge.exceptions import KnowledgeError, UnauthorizedContentSubmission
from apps.knowledge.models import KnowledgeContent
from apps.knowledge.selectors import get_author_content_list, get_user_bookmarks
from apps.knowledge.serializers import (
    AuthorKnowledgeContentSerializer,
    ContentCreateSerializer,
    ContentEditSerializer,
    KnowledgeBookmarkSerializer,
    KnowledgeVersionSerializer,
)
from apps.knowledge.services import (
    add_bookmark,
    create_content,
    delete_content,
    edit_content,
    remove_bookmark,
)


class AuthorContentListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        qs = get_author_content_list(author=request.user)
        return Response(
            AuthorKnowledgeContentSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = ContentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            content = create_content(
                author=request.user,
                content_type=serializer.validated_data["content_type"],
                title=serializer.validated_data["title"],
                summary=serializer.validated_data.get("summary", ""),
                body=serializer.validated_data["body"],
                tag_ids=serializer.validated_data.get("tag_ids", []),
                show_author_publicly=serializer.validated_data.get("show_author_publicly", False),
            )
        except UnauthorizedContentSubmission as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_403_FORBIDDEN)
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            AuthorKnowledgeContentSerializer(content).data,
            status=status.HTTP_201_CREATED,
        )


class AuthorContentDetailView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, content_id):
        content = get_object_or_404(
            KnowledgeContent, id=content_id, author=request.user, deleted_at__isnull=True
        )
        return Response(
            AuthorKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )

    def patch(self, request, content_id):
        get_object_or_404(
            KnowledgeContent, id=content_id, author=request.user, deleted_at__isnull=True
        )
        serializer = ContentEditSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            content = edit_content(
                content_id=content_id,
                author=request.user,
                title=serializer.validated_data["title"],
                summary=serializer.validated_data.get("summary", ""),
                body=serializer.validated_data["body"],
                tag_ids=serializer.validated_data.get("tag_ids", []),
                show_author_publicly=serializer.validated_data.get("show_author_publicly"),
            )
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            AuthorKnowledgeContentSerializer(content).data,
            status=status.HTTP_200_OK,
        )

    def delete(self, request, content_id):
        get_object_or_404(
            KnowledgeContent, id=content_id, author=request.user, deleted_at__isnull=True
        )
        try:
            delete_content(content_id=content_id, author=request.user)
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(status=status.HTTP_204_NO_CONTENT)


class AuthorContentVersionsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, content_id):
        content = get_object_or_404(
            KnowledgeContent, id=content_id, author=request.user, deleted_at__isnull=True
        )
        versions = content.versions.prefetch_related("tags").all()
        return Response(
            KnowledgeVersionSerializer(versions, many=True).data,
            status=status.HTTP_200_OK,
        )


class BookmarkListCreateView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        qs = get_user_bookmarks(user=request.user)
        return Response(
            KnowledgeBookmarkSerializer(qs, many=True).data,
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        content_id = request.data.get("content_id")
        if not content_id:
            return Response(
                {"detail": "content_id is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            bookmark = add_bookmark(user=request.user, content_id=content_id)
        except KnowledgeContent.DoesNotExist:
            return Response({"detail": "Content not found."}, status=status.HTTP_404_NOT_FOUND)
        except KnowledgeError as exc:
            return Response({"detail": str(exc)}, status=status.HTTP_409_CONFLICT)
        return Response(
            KnowledgeBookmarkSerializer(bookmark).data,
            status=status.HTTP_201_CREATED,
        )


class BookmarkDeleteView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def delete(self, request, content_id):
        remove_bookmark(user=request.user, content_id=content_id)
        return Response(status=status.HTTP_204_NO_CONTENT)
