from django.urls import path

from apps.knowledge.views import (
    AuthorContentDetailView,
    AuthorContentListCreateView,
    AuthorContentVersionsView,
    BookmarkDeleteView,
    BookmarkListCreateView,
    PublicContentDetailView,
    PublicContentListView,
    PublicTagListView,
    StaffContentApproveView,
    StaffContentDetailView,
    StaffContentRejectView,
    StaffReviewQueueView,
    StaffTagListCreateView,
    StaffTagUpdateView,
)

app_name = "knowledge"

urlpatterns = [
    # Public
    path("", PublicContentListView.as_view(), name="public-list"),
    path("tags/", PublicTagListView.as_view(), name="public-tags"),
    path("<uuid:content_id>/", PublicContentDetailView.as_view(), name="public-detail"),
    # Author
    path("my-content/", AuthorContentListCreateView.as_view(), name="author-list-create"),
    path(
        "my-content/<uuid:content_id>/",
        AuthorContentDetailView.as_view(),
        name="author-detail",
    ),
    path(
        "my-content/<uuid:content_id>/versions/",
        AuthorContentVersionsView.as_view(),
        name="author-versions",
    ),
    # Bookmarks
    path("bookmarks/", BookmarkListCreateView.as_view(), name="bookmarks-list-create"),
    path(
        "bookmarks/<uuid:content_id>/",
        BookmarkDeleteView.as_view(),
        name="bookmark-delete",
    ),
    # Staff
    path("staff/review-queue/", StaffReviewQueueView.as_view(), name="staff-review-queue"),
    path("staff/tags/", StaffTagListCreateView.as_view(), name="staff-tags"),
    path("staff/tags/<uuid:tag_id>/", StaffTagUpdateView.as_view(), name="staff-tag-update"),
    path(
        "staff/<uuid:content_id>/",
        StaffContentDetailView.as_view(),
        name="staff-detail",
    ),
    path(
        "staff/<uuid:content_id>/approve/",
        StaffContentApproveView.as_view(),
        name="staff-approve",
    ),
    path(
        "staff/<uuid:content_id>/reject/",
        StaffContentRejectView.as_view(),
        name="staff-reject",
    ),
]
