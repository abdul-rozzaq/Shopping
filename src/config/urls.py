from django.contrib import admin
from django.urls import include, path
from django.conf import settings

from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from apps.payment.views import ClickWebhookAPIView

schema_view = get_schema_view(
    openapi.Info(
        title="Shopping API",
        default_version="v1",
        description="Description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="rayyan.dev@mail.ru"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    # Swagger
    path("", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("swagger<format>/", schema_view.without_ui(cache_timeout=0), name="schema-json"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
    # DRF Login
    path("auth/", include("rest_framework.urls", namespace="rest_framework")),
    # Api
    path("api/v1/", include("apps.v1")),
    path("api/v1/payment/click/update/", ClickWebhookAPIView.as_view()),
    # Admin panel
    path("admin/", admin.site.urls),
]


if settings.TESTING:
    urlpatterns += [path("silk/", include("silk.urls", namespace="silk"))]
