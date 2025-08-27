from asgiref.sync import async_to_sync

from channels.layers import get_channel_layer

from django.core.exceptions import PermissionDenied

from rest_framework import status
from rest_framework.response import Response

from apps.accounts.models.user import UserRoles
from apps.orders.models import Order, OrderStatus
from apps.orders.serializers import GetOrderSerializer


class OrderService:

    @staticmethod
    def accept_order(order: Order, worker, request=None):
        """Worker buyurtmani qabul qiladi"""
        if worker.role != UserRoles.WORKER:
            raise PermissionDenied("Only workers can accept orders.")

        if order.worker is not None:
            return Response({"detail": "Order already assigned."}, status=status.HTTP_400_BAD_REQUEST)

        #! specialization tekshiruvi (agar kerak bo'lsa qayta yoqiladi)
        # if order.specializations.exists() and not worker.specializations.filter(
        #     pk__in=order.specializations.values_list("pk", flat=True)
        # ).exists():
        #     return Response({"detail": "No matching specializations."}, status=status.HTTP_400_BAD_REQUEST)

        order.worker = worker
        order.status = OrderStatus.ASSIGNED
        order.save(update_fields=["worker", "status", "updated_at"])

        OrderService._notify_client(
            order.client.id,
            {
                "message": f"Sizning {order.id}-raqamli buyurtmangiz {worker.get_full_name()} tomonidan qabul qilindi.",
                "order_id": order.id,
                "status": order.status,
            },
        )

        return GetOrderSerializer(order, context={"request": request}).data

    @staticmethod
    def start_order(order: Order, worker, request=None):
        """Worker buyurtmani boshlaydi"""
        if order.worker != worker:
            raise PermissionDenied("Only assigned worker can start this order.")

        order.status = OrderStatus.IN_PROGRESS
        order.save(update_fields=["status", "updated_at"])

        return GetOrderSerializer(order, context={"request": request}).data

    @staticmethod
    def complete_order(order: Order, worker, request=None):
        """Worker buyurtmani yakunlaydi"""
        if order.worker != worker:
            raise PermissionDenied("Only assigned worker can complete this order.")

        order.status = OrderStatus.COMPLETED
        order.save(update_fields=["status", "updated_at"])

        return GetOrderSerializer(order, context={"request": request}).data

    @staticmethod
    def reject_order(order: Order, worker, request=None):
        """Worker buyurtmani rad etadi"""
        if order.worker != worker:
            raise PermissionDenied("Only assigned worker can reject this order.")

        order.status = OrderStatus.REJECTED
        order.save(update_fields=["status", "updated_at"])

        return GetOrderSerializer(order, context={"request": request}).data

    @staticmethod
    def assign_order(order: Order, admin, worker, request=None):
        """Admin worker’ga buyurtma biriktiradi"""

        is_site_admin = admin.is_superuser or admin.is_staff

        if admin.role != UserRoles.ADMIN or not is_site_admin:
            raise PermissionDenied("Only admins can assign orders.")

        order.worker = worker
        order.status = OrderStatus.ASSIGNED
        order.save(update_fields=["worker", "status", "updated_at"])

        OrderService._notify_client(
            order.client.id,
            {
                "message": f"Sizning {order.id}-raqamli buyurtmangiz admin tomonidan {worker.get_full_name()} ga biriktirildi.",
                "order_id": order.id,
                "status": order.status,
            },
        )

        return GetOrderSerializer(order, context={"request": request}).data

    @staticmethod
    def _notify_client(client_id, data: dict):
        """Client’ga real-time xabar yuborish"""
        
        channel_layer = get_channel_layer()
        
        async_to_sync(channel_layer.group_send)(
            f"user_{client_id}",
            {
                "type": "send_order_notification",
                "data": data,
            },
        )
