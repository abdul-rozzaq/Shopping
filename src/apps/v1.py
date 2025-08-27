from django.urls import path, include


urlpatterns = [
    path("orders/", include("apps.orders.urls")),
    path("auth/", include("apps.accounts.urls")),
]
