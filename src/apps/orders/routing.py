from django.urls import path
from .consumers import WorkerNotificationConsumer, ClientNotificationConsumer

websocket_urlpatterns = [
    path("ws/workers/", WorkerNotificationConsumer.as_asgi()),
    path("ws/clients/", ClientNotificationConsumer.as_asgi()),
]
