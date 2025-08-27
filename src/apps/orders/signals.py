from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer


@receiver(post_save, sender=Order)
def send_order_notification(sender, instance, created, **kwargs):
    if created:
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            "orders",
            {
                "type": "send_order_notification",
                "data": {
                    "id": instance.id,
                    "service_name": instance.service_name,
                    "price": str(instance.price),
                    "client_id": instance.client.id,
                    "status": instance.status,
                },
            },
        )
