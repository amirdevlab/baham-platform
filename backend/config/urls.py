from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path("api/v1/accounts/", include("apps.accounts.urls")),
    path("api/v1/donations/", include("apps.donations.urls")),
    path("api/v1/smart-charity/", include("apps.smart_charity.urls")),
    path("api/v1/cooperative/", include("apps.cooperative.urls")),
    path("api/v1/charity-ecosystem/", include("apps.charity_ecosystem.urls")),
    path("api/v1/knowledge/", include("apps.knowledge.urls")),
    path("api/v1/reports/", include("apps.reports.urls")),
]
